import React, { useState, useEffect, useMemo, useCallback, useRef } from "react";
import {
  View,
  Text,
  Image,
  TextInput,
  Pressable,
  ScrollView,
  ActivityIndicator,
  Modal,
  Alert,
  StyleSheet,
  Platform,
} from "react-native";
import { MaterialCommunityIcons } from "@expo/vector-icons";
import * as FileSystem from "expo-file-system";
import * as Sharing from "expo-sharing";
import { http, API, useAppTheme } from "../App";

function apiErrorMessage(err: any, fallback: string): string {
  return err?.response?.data?.detail || err?.message || fallback;
}

export interface AttendanceArchiveScreenProps {
  role: "admin" | "teacher";
  go?: (screen: string) => void;
}

export function AttendanceArchiveScreen({ role, go }: AttendanceArchiveScreenProps) {
  const { theme, isDark } = useAppTheme();
  const [sessions, setSessions] = useState<any[]>([]);
  const [busy, setBusy] = useState(true);
  const [searchQuery, setSearchQuery] = useState("");
  const [selectedFilter, setSelectedFilter] = useState<"all" | "finalized" | "in_progress" | "high">("all");
  
  // Date and month navigation
  const [selectedMonthDate, setSelectedMonthDate] = useState<Date>(new Date());
  const [filterByMonthOnly, setFilterByMonthOnly] = useState<boolean>(true);

  // Full Roster Modal State
  const [selectedSession, setSelectedSession] = useState<any | null>(null);
  const [rosterBusy, setRosterBusy] = useState(false);
  const [rosterStudents, setRosterStudents] = useState<any[]>([]);
  const [rosterPage, setRosterPage] = useState(1);
  const [rosterTotalPages, setRosterTotalPages] = useState(1);
  const [rosterTotalRecords, setRosterTotalRecords] = useState(0);
  const [pdfDownloadingId, setPdfDownloadingId] = useState<string | null>(null);
  const [rosterSearch, setRosterSearch] = useState("");
  const [rosterFilterTab, setRosterFilterTab] = useState<"ALL" | "PRESENT" | "ABSENT">("ALL");
  const [showEditModal, setShowEditModal] = useState(false);
  const [editTitle, setEditTitle] = useState("");
  const [editRoom, setEditRoom] = useState("");

  // Month formatting helpers
  const monthYearString = useMemo(() => {
    return selectedMonthDate.toLocaleDateString("en-US", {
      month: "long",
      year: "numeric",
    });
  }, [selectedMonthDate]);

  const monthIsoPrefix = useMemo(() => {
    const y = selectedMonthDate.getFullYear();
    const m = String(selectedMonthDate.getMonth() + 1).padStart(2, "0");
    return `${y}-${m}`;
  }, [selectedMonthDate]);

  // Navigate months
  const prevMonth = () => {
    const d = new Date(selectedMonthDate);
    d.setMonth(d.getMonth() - 1);
    setSelectedMonthDate(d);
  };

  const nextMonth = () => {
    const d = new Date(selectedMonthDate);
    d.setMonth(d.getMonth() + 1);
    setSelectedMonthDate(d);
  };

  // Fetch sessions
  const loadSessions = useCallback(async () => {
    setBusy(true);
    try {
      const res = await http.get("/teacher/attendance-sessions", {
        headers: { "Cache-Control": "no-cache" },
      });
      const list = res.data?.sessions || [];
      setSessions(list);
    } catch {
      setSessions([]);
    } finally {
      setBusy(false);
    }
  }, []);

  useEffect(() => {
    loadSessions();
  }, [loadSessions]);

  // Filtered by Month
  const sessionsInMonth = useMemo(() => {
    if (!filterByMonthOnly) return sessions;
    return sessions.filter((s) => String(s.event_date || "").startsWith(monthIsoPrefix));
  }, [sessions, filterByMonthOnly, monthIsoPrefix]);

  // Analytics Computed
  const stats = useMemo(() => {
    const totalSessions = sessionsInMonth.length;
    let totalPresent = 0;
    let totalRoster = 0;
    let finalizedCount = 0;

    sessionsInMonth.forEach((s) => {
      const p = Number(s.present_count || 0);
      const r = Number(s.roster_count || 0);
      totalPresent += p;
      totalRoster += r;
      if (s.status === "COMPLETED" || s.status === "FINALIZED") {
        finalizedCount += 1;
      }
    });

    const avgRate = totalRoster > 0 ? Math.round((totalPresent / totalRoster) * 100) : 0;
    return {
      totalSessions,
      avgRate,
      totalPresent,
      finalizedCount,
    };
  }, [sessionsInMonth]);

  // Counts for filter tabs
  const allCount = sessionsInMonth.length;
  const finalizedCount = useMemo(() => {
    return sessionsInMonth.filter((s) => s.status === "COMPLETED" || s.status === "FINALIZED").length;
  }, [sessionsInMonth]);
  const inProgressCount = useMemo(() => {
    return sessionsInMonth.filter((s) => s.status !== "COMPLETED" && s.status !== "FINALIZED").length;
  }, [sessionsInMonth]);

  // Filtered list based on Search and Selected Filter Tab
  const displayedSessions = useMemo(() => {
    let list = sessionsInMonth;

    // Apply Filter Tab
    if (selectedFilter === "finalized") {
      list = list.filter((s) => s.status === "COMPLETED" || s.status === "FINALIZED");
    } else if (selectedFilter === "in_progress") {
      list = list.filter((s) => s.status !== "COMPLETED" && s.status !== "FINALIZED");
    } else if (selectedFilter === "high") {
      list = list.filter((s) => {
        const p = Number(s.present_count || 0);
        const r = Number(s.roster_count || 0);
        const pct = r > 0 ? (p / r) * 100 : 0;
        return pct >= 70;
      });
    }

    // Apply Search Query
    if (searchQuery.trim()) {
      const q = searchQuery.toLowerCase();
      list = list.filter((s) => {
        const title = (s.title || "").toLowerCase();
        const course = (s.course || "").toLowerCase();
        const room = (s.room || "").toLowerCase();
        const teacher = (s.teacher_name || "").toLowerCase();
        const dept = (s.department || "").toLowerCase();
        return title.includes(q) || course.includes(q) || room.includes(q) || teacher.includes(q) || dept.includes(q);
      });
    }

    return list;
  }, [sessionsInMonth, selectedFilter, searchQuery]);

  // Open Full Roster Modal
  const openRoster = async (session: any) => {
    setSelectedSession(session);
    setRosterBusy(true);
    setRosterStudents([]);
    setRosterPage(1);
    setRosterSearch("");
    setRosterFilterTab("ALL");
    setEditTitle(session.title || "");
    setEditRoom(session.room || "");
    try {
      const res = await http.get(`/api/sessions/${session.session_id}/attendance`, {
        params: { page: 1, limit: 100, include_photos: true },
      });
      const data = res.data || {};
      const recs = data.records || data.items || [];
      setRosterStudents(recs);
      setRosterTotalPages(data.total_pages || 1);
      setRosterTotalRecords(data.total_records || data.total_items || recs.length);
    } catch {
      Alert.alert("Unable to load roster", "Please check network connection and try again.");
    } finally {
      setRosterBusy(false);
    }
  };

  const handleToggleAttendance = async (studentId: string, targetStatus: "PRESENT" | "ABSENT") => {
    if (!selectedSession) return;
    setRosterStudents((prev) =>
      prev.map((s) =>
        s.student_id === studentId
          ? {
              ...s,
              status: targetStatus,
              final_attendance_status: targetStatus,
              attendance_status: targetStatus,
            }
          : s
      )
    );
    try {
      await http.patch(`/attendance/${selectedSession.session_id}/${studentId}`, {
        status: targetStatus,
      });
      loadSessions();
    } catch {
      Alert.alert("Update Error", "Could not save attendance status change.");
    }
  };

  const handleFinalizeSession = async () => {
    if (!selectedSession) return;
    Alert.alert(
      "Finalize Attendance Session",
      "Are you sure you want to mark this class attendance session as COMPLETED?",
      [
        { text: "Cancel", style: "cancel" },
        {
          text: "Finalize",
          onPress: async () => {
            try {
              await http.patch(`/teacher/attendance-sessions/${selectedSession.session_id}/status`, {
                status: "COMPLETED",
              });
              setSelectedSession((prev: any) => ({ ...prev, status: "COMPLETED" }));
              loadSessions();
              Alert.alert("Session Finalized", "Attendance session marked as COMPLETED.");
            } catch {
              Alert.alert("Error", "Could not finalize session.");
            }
          },
        },
      ]
    );
  };

  const handleDeleteSession = () => {
    if (!selectedSession) return;
    Alert.alert(
      "Delete Attendance Session",
      `Are you sure you want to permanently delete session "${selectedSession.title}"?`,
      [
        { text: "Cancel", style: "cancel" },
        {
          text: "Delete",
          style: "destructive",
          onPress: async () => {
            try {
              await http.delete(`/teacher/attendance-sessions/${selectedSession.session_id}`);
              setSelectedSession(null);
              loadSessions();
              Alert.alert("Deleted", "Attendance session removed.");
            } catch {
              Alert.alert("Error", "Could not delete attendance session.");
            }
          },
        },
      ]
    );
  };

  const handleSaveEdit = async () => {
    if (!selectedSession) return;
    try {
      await http.patch(`/teacher/attendance-sessions/${selectedSession.session_id}`, {
        title: editTitle.trim() || selectedSession.title,
        room: editRoom.trim() || selectedSession.room,
      });
      setSelectedSession((prev: any) => ({
        ...prev,
        title: editTitle.trim() || selectedSession.title,
        room: editRoom.trim() || selectedSession.room,
      }));
      setShowEditModal(false);
      loadSessions();
      Alert.alert("Updated", "Session details updated successfully.");
    } catch {
      Alert.alert("Error", "Could not update session.");
    }
  };

  const rosterPresentCount = useMemo(() => {
    return rosterStudents.filter(
      (s) =>
        String(s.status || s.final_attendance_status || s.initial_attendance_status).toUpperCase() ===
        "PRESENT"
    ).length;
  }, [rosterStudents]);

  const rosterTotalCount = rosterStudents.length || rosterTotalRecords || 0;
  const rosterAbsentCount = Math.max(rosterTotalCount - rosterPresentCount, 0);
  const rosterRate = rosterTotalCount > 0 ? Math.round((rosterPresentCount / rosterTotalCount) * 100) : 0;

  const filteredRosterStudents = useMemo(() => {
    let list = rosterStudents;
    if (rosterFilterTab === "PRESENT") {
      list = list.filter(
        (s) =>
          String(s.status || s.final_attendance_status || s.initial_attendance_status).toUpperCase() ===
          "PRESENT"
      );
    } else if (rosterFilterTab === "ABSENT") {
      list = list.filter(
        (s) =>
          String(s.status || s.final_attendance_status || s.initial_attendance_status).toUpperCase() !==
          "PRESENT"
      );
    }
    if (rosterSearch.trim()) {
      const q = rosterSearch.toLowerCase();
      list = list.filter(
        (s) =>
          (s.name || s.student_name || "").toLowerCase().includes(q) ||
          (s.student_id || "").toLowerCase().includes(q) ||
          (s.roll_number || "").toLowerCase().includes(q)
      );
    }
    return list;
  }, [rosterStudents, rosterFilterTab, rosterSearch]);

  // Download / Share PDF
  const downloadPdf = async (session: any) => {
    const sessionId = session.session_id;
    if (!sessionId) return;
    setPdfDownloadingId(sessionId);
    try {
      const endpoint = `/attendance/${sessionId}/pdf`;
      if (Platform.OS === "web") {
        const response = await http.get(endpoint, { responseType: "blob" });
        const url = URL.createObjectURL(response.data);
        const link = document.createElement("a");
        link.href = url;
        link.download = `attendance-${sessionId}.pdf`;
        link.click();
        URL.revokeObjectURL(url);
        return;
      }

      const outputDirectory = FileSystem.documentDirectory || FileSystem.cacheDirectory;
      if (!outputDirectory) throw new Error("Device storage is unavailable.");
      const path = `${outputDirectory}attendance-${sessionId}.pdf`;
      const authorization = http.defaults.headers.common.Authorization;
      const download = await FileSystem.downloadAsync(`${API}${endpoint}`, path, {
        headers: typeof authorization === "string" ? { Authorization: authorization } : {},
      });
      const contentType = String(download.headers?.["Content-Type"] || download.headers?.["content-type"] || "").toLowerCase();
      if (download.status >= 400 || !contentType.includes("application/pdf")) {
        throw new Error("The server did not return a valid PDF. Please try again.");
      }
      if (await Sharing.isAvailableAsync()) {
        await Sharing.shareAsync(path, { mimeType: "application/pdf", dialogTitle: "Attendance PDF" });
      } else {
        Alert.alert("PDF Saved", `Saved attendance PDF to ${path}`);
      }
    } catch (e: any) {
      Alert.alert("PDF Export Failed", apiErrorMessage(e, "Could not generate or download the attendance PDF."));
    } finally {
      setPdfDownloadingId(null);
    }
  };

  const isRoleAdmin = role === "admin";

  return (
    <View style={[styles.container, { backgroundColor: isDark ? "#060B13" : "#F8FAFC" }]}>
      {/* ── Top Header Section ── */}
      <View style={styles.topHeader}>
        {/* Archive Badge Pill */}
        <View
          style={[
            styles.archiveBadge,
            {
              backgroundColor: isRoleAdmin
                ? isDark ? "rgba(2, 132, 199, 0.2)" : "#E0F2FE"
                : isDark ? "rgba(217, 119, 6, 0.2)" : "#FEF3C7",
              borderColor: isRoleAdmin ? "#BAE6FD" : "#FDE68A",
            },
          ]}
        >
          <Text
            style={[
              styles.archiveBadgeText,
              { color: isRoleAdmin ? "#0284C7" : "#D97706" },
            ]}
          >
            {isRoleAdmin ? "ADMIN ATTENDANCE ARCHIVE" : "FACULTY ATTENDANCE ARCHIVE"}
          </Text>
        </View>

        <View style={styles.titleRow}>
          <View style={{ flex: 1 }}>
            <Text style={[styles.mainTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
              Session History
            </Text>
            <Text style={styles.subTitle}>
              Verified class sessions & biometric attendance logs
            </Text>
          </View>
          <Pressable
            style={[styles.refreshBtn, { backgroundColor: isDark ? "#1E293B" : "#F1F5F9" }]}
            onPress={loadSessions}
          >
            <MaterialCommunityIcons name="refresh" size={18} color="#64748B" />
          </Pressable>
        </View>
      </View>

      {/* ── Month Selector Card ── */}
      <View
        style={[
          styles.monthCard,
          {
            backgroundColor: isDark ? "#111827" : "#FFFFFF",
            borderColor: isDark ? "rgba(255,255,255,0.06)" : "#E2E8F0",
          },
        ]}
      >
        <Pressable onPress={prevMonth} style={styles.monthNavBtn}>
          <MaterialCommunityIcons name="chevron-left" size={24} color="#64748B" />
        </Pressable>

        <View style={{ alignItems: "center" }}>
          <View style={{ flexDirection: "row", alignItems: "center", gap: 6 }}>
            <MaterialCommunityIcons name="calendar-month-outline" size={16} color="#0284C7" />
            <Text style={[styles.monthText, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
              {monthYearString}
            </Text>
          </View>
          <Text style={styles.sessionCountSub}>
            {sessionsInMonth.length} session{sessionsInMonth.length === 1 ? "" : "s"} recorded
          </Text>
        </View>

        <Pressable
          style={[
            styles.allSessionsToggle,
            {
              backgroundColor: !filterByMonthOnly ? "#0284C7" : isDark ? "#1E293B" : "#F8FAFC",
              borderColor: !filterByMonthOnly ? "#0284C7" : "#CBD5E1",
            },
          ]}
          onPress={() => setFilterByMonthOnly((prev) => !prev)}
        >
          <Text
            style={[
              styles.allSessionsToggleText,
              { color: !filterByMonthOnly ? "#FFFFFF" : isDark ? "#94A3B8" : "#475569" },
            ]}
          >
            {!filterByMonthOnly ? "All Sessions" : "All Sessions"}
          </Text>
        </Pressable>

        <Pressable onPress={nextMonth} style={styles.monthNavBtn}>
          <MaterialCommunityIcons name="chevron-right" size={24} color="#64748B" />
        </Pressable>
      </View>

      {/* ── 4 Stat Cards Row ── */}
      <View style={styles.statCardsRow}>
        {/* SESSIONS */}
        <View
          style={[
            styles.statCard,
            {
              backgroundColor: isDark ? "#111827" : "#FFFFFF",
              borderColor: isDark ? "rgba(255,255,255,0.06)" : "#E2E8F0",
            },
          ]}
        >
          <Text style={styles.statLabel}>SESSIONS</Text>
          <Text style={[styles.statValue, { color: "#0284C7" }]}>{stats.totalSessions}</Text>
          <Text style={styles.statSub}>Recorded</Text>
        </View>

        {/* AVG RATE */}
        <View
          style={[
            styles.statCard,
            {
              backgroundColor: isDark ? "#111827" : "#FFFFFF",
              borderColor: isDark ? "rgba(255,255,255,0.06)" : "#E2E8F0",
            },
          ]}
        >
          <Text style={styles.statLabel}>AVG RATE</Text>
          <Text style={[styles.statValue, { color: "#10B981" }]}>{stats.avgRate}%</Text>
          <Text style={[styles.statSub, { color: "#10B981" }]}>Compliance</Text>
        </View>

        {/* PRESENT */}
        <View
          style={[
            styles.statCard,
            {
              backgroundColor: isDark ? "#111827" : "#FFFFFF",
              borderColor: isDark ? "rgba(255,255,255,0.06)" : "#E2E8F0",
            },
          ]}
        >
          <Text style={styles.statLabel}>PRESENT</Text>
          <Text style={[styles.statValue, { color: "#0284C7" }]}>{stats.totalPresent}</Text>
          <Text style={styles.statSub}>Scholars</Text>
        </View>

        {/* FINALIZED */}
        <View
          style={[
            styles.statCard,
            {
              backgroundColor: isDark ? "#111827" : "#FFFFFF",
              borderColor: isDark ? "rgba(255,255,255,0.06)" : "#E2E8F0",
            },
          ]}
        >
          <Text style={styles.statLabel}>FINALIZED</Text>
          <Text style={[styles.statValue, { color: "#9333EA" }]}>{stats.finalizedCount}</Text>
          <Text style={styles.statSub}>Completed</Text>
        </View>
      </View>

      {/* ── Search Bar ── */}
      <View
        style={[
          styles.searchBar,
          {
            backgroundColor: isDark ? "#111827" : "#FFFFFF",
            borderColor: isDark ? "rgba(255,255,255,0.06)" : "#E2E8F0",
          },
        ]}
      >
        <MaterialCommunityIcons name="magnify" size={20} color="#94A3B8" />
        <TextInput
          style={[styles.searchInput, { color: isDark ? "#F8FAFC" : "#0F172A" }]}
          placeholder="Filter by course, subject, instructor, or room..."
          placeholderTextColor="#94A3B8"
          value={searchQuery}
          onChangeText={setSearchQuery}
        />
        {!!searchQuery && (
          <Pressable onPress={() => setSearchQuery("")}>
            <MaterialCommunityIcons name="close-circle" size={16} color="#94A3B8" />
          </Pressable>
        )}
      </View>

      {/* ── Filter Tabs Row ── */}
      <View style={styles.filterTabsRow}>
        <Pressable
          style={[
            styles.filterTabPill,
            selectedFilter === "all" && styles.filterTabPillActive,
          ]}
          onPress={() => setSelectedFilter("all")}
        >
          <Text
            style={[
              styles.filterTabText,
              selectedFilter === "all" && styles.filterTabTextActive,
            ]}
          >
            All ({allCount})
          </Text>
        </Pressable>

        <Pressable
          style={[
            styles.filterTabPill,
            selectedFilter === "finalized" && styles.filterTabPillActive,
          ]}
          onPress={() => setSelectedFilter("finalized")}
        >
          <Text
            style={[
              styles.filterTabText,
              selectedFilter === "finalized" && styles.filterTabTextActive,
            ]}
          >
            Finalized ({finalizedCount})
          </Text>
        </Pressable>

        <Pressable
          style={[
            styles.filterTabPill,
            selectedFilter === "in_progress" && styles.filterTabPillActive,
          ]}
          onPress={() => setSelectedFilter("in_progress")}
        >
          <Text
            style={[
              styles.filterTabText,
              selectedFilter === "in_progress" && styles.filterTabTextActive,
            ]}
          >
            In Progress ({inProgressCount})
          </Text>
        </Pressable>

        <Pressable
          style={[
            styles.filterTabPill,
            selectedFilter === "high" && styles.filterTabPillActive,
          ]}
          onPress={() => setSelectedFilter("high")}
        >
          <Text
            style={[
              styles.filterTabText,
              selectedFilter === "high" && styles.filterTabTextActive,
            ]}
          >
            High Attendance (≥70%)
          </Text>
        </Pressable>
      </View>

      {/* ── Sessions List ── */}
      {busy ? (
        <View style={styles.centerBox}>
          <ActivityIndicator size="large" color="#0284C7" />
          <Text style={[styles.loadingText, { color: theme.muted }]}>
            Loading Attendance Sessions...
          </Text>
        </View>
      ) : displayedSessions.length === 0 ? (
        <View style={styles.emptyCard}>
          <MaterialCommunityIcons name="clipboard-text-search-outline" size={48} color="#94A3B8" />
          <Text style={[styles.emptyTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
            No Sessions Found
          </Text>
          <Text style={styles.emptySub}>
            No class sessions match your selected month or search filter.
          </Text>
        </View>
      ) : (
        <ScrollView
          showsVerticalScrollIndicator={false}
          contentContainerStyle={{ paddingBottom: 100 }}
        >
          {displayedSessions.map((s, idx) => {
            const isCompleted = s.status === "COMPLETED" || s.status === "FINALIZED";
            const present = Number(s.present_count || 0);
            const roster = Number(s.roster_count || 0);
            const pct = roster > 0 ? Math.round((present / roster) * 100) : 0;
            const isHigh = pct >= 70;

            // Formatted date string (e.g. "Mon, Nov 16")
            let formattedDate = s.event_date || "";
            try {
              if (s.event_date) {
                const parts = String(s.event_date).split("T")[0].split("-");
                if (parts.length === 3) {
                  const d = new Date(Number(parts[0]), Number(parts[1]) - 1, Number(parts[2]));
                  formattedDate = d.toLocaleDateString("en-US", {
                    weekday: "short",
                    month: "short",
                    day: "numeric",
                  });
                }
              }
            } catch {
              formattedDate = s.event_date;
            }

            return (
              <View
                key={s.session_id || idx}
                style={[
                  styles.sessionCard,
                  {
                    backgroundColor: isDark ? "#111827" : "#FFFFFF",
                    borderColor: isDark ? "rgba(255,255,255,0.06)" : "#E2E8F0",
                  },
                ]}
              >
                {/* Row 1: Session Title + Status Pill */}
                <View style={styles.cardHeaderRow}>
                  <Text
                    style={[styles.sessionTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}
                    numberOfLines={1}
                  >
                    {s.title || s.course}
                  </Text>

                  {isCompleted ? (
                    <View style={styles.statusPillFinalized}>
                      <MaterialCommunityIcons name="check-circle" size={12} color="#059669" />
                      <Text style={styles.statusTextFinalized}>FINALIZED</Text>
                    </View>
                  ) : (
                    <View style={styles.statusPillActive}>
                      <MaterialCommunityIcons name="clock-outline" size={12} color="#0284C7" />
                      <Text style={styles.statusTextActive}>ACTIVE</Text>
                    </View>
                  )}
                </View>

                {/* Row 2: Subtitle / Course Name */}
                {!!s.course && (
                  <Text style={styles.courseSubtitle} numberOfLines={2}>
                    {s.course}
                  </Text>
                )}

                {/* Row 3: Date & Time */}
                <View style={styles.metaRow}>
                  <View style={styles.metaItem}>
                    <MaterialCommunityIcons name="calendar-outline" size={14} color="#64748B" />
                    <Text style={styles.metaText}>{formattedDate}</Text>
                  </View>
                  <View style={styles.metaItem}>
                    <MaterialCommunityIcons name="clock-outline" size={14} color="#64748B" />
                    <Text style={styles.metaText}>
                      {String(s.starts_at || "09:00").slice(0, 5)} - {String(s.ends_at || "10:00").slice(0, 5)}
                    </Text>
                  </View>
                </View>

                {/* Row 4: Room Location */}
                <View style={styles.roomRow}>
                  <MaterialCommunityIcons name="domain" size={14} color="#64748B" />
                  <Text style={styles.roomText} numberOfLines={1}>
                    {s.room || "Campus Hall / Lecture Lab"}
                  </Text>
                </View>

                {/* Row 5: Attendance Progress Bar */}
                <View style={styles.progressHeaderRow}>
                  <Text style={styles.progressLabel}>Attendance Verified:</Text>
                  <Text
                    style={[
                      styles.progressValue,
                      { color: isHigh ? "#0284C7" : "#D97706" },
                    ]}
                  >
                    {present} / {roster} ({pct}%)
                  </Text>
                </View>

                <View style={styles.progressBarTrack}>
                  <View
                    style={[
                      styles.progressBarFill,
                      {
                        width: `${Math.min(pct, 100)}%`,
                        backgroundColor: isHigh ? "#0284C7" : "#F59E0B",
                      },
                    ]}
                  />
                </View>

                {/* Row 6: Action Buttons Row */}
                <View style={styles.actionsRow}>
                  <Pressable
                    style={styles.rosterBtn}
                    onPress={() => openRoster(s)}
                  >
                    <MaterialCommunityIcons name="format-list-bulleted" size={16} color="#0284C7" />
                    <Text style={styles.rosterBtnText}>View Full Roster</Text>
                  </Pressable>

                  <Pressable
                    style={styles.pdfBtn}
                    onPress={() => downloadPdf(s)}
                    disabled={pdfDownloadingId === s.session_id}
                  >
                    {pdfDownloadingId === s.session_id ? (
                      <ActivityIndicator size="small" color="#059669" />
                    ) : (
                      <>
                        <MaterialCommunityIcons name="file-pdf-box" size={16} color="#059669" />
                        <Text style={styles.pdfBtnText}>PDF</Text>
                      </>
                    )}
                  </Pressable>
                </View>
              </View>
            );
          })}
        </ScrollView>
      )}

      {/* ── Full Roster Modal (Class Attendance Session) ── */}
      <Modal
        visible={!!selectedSession}
        animationType="slide"
        onRequestClose={() => setSelectedSession(null)}
      >
        <View style={[styles.modalBackdrop, { backgroundColor: isDark ? "#060B13" : "#F8FAFC" }]}>
          <View
            style={[
              styles.modalSheet,
              {
                backgroundColor: isDark ? "#111827" : "#FFFFFF",
                borderColor: isDark ? "rgba(255,255,255,0.1)" : "#E2E8F0",
              },
            ]}
          >
            {/* Modal Top Bar */}
            <View style={styles.sessionHeaderRow}>
              <View style={{ flexDirection: "row", alignItems: "center", gap: 8 }}>
                <View
                  style={[
                    styles.sessionActiveBadge,
                    {
                      backgroundColor:
                        selectedSession?.status === "COMPLETED"
                          ? "#DCFCE7"
                          : "#E0F2FE",
                      borderColor:
                        selectedSession?.status === "COMPLETED"
                          ? "#86EFAC"
                          : "#BAE6FD",
                    },
                  ]}
                >
                  <Text
                    style={[
                      styles.sessionActiveBadgeText,
                      {
                        color:
                          selectedSession?.status === "COMPLETED"
                            ? "#166534"
                            : "#0284C7",
                      },
                    ]}
                  >
                    {selectedSession?.status === "COMPLETED" ? "FINALIZED" : "ACTIVE SESSION"}
                  </Text>
                </View>
                <Text style={styles.sessionIdText}>{selectedSession?.session_id}</Text>
              </View>

              <Pressable
                onPress={() => setSelectedSession(null)}
                style={styles.modalCloseBtn}
              >
                <MaterialCommunityIcons name="close" size={22} color={isDark ? "#F8FAFC" : "#0F172A"} />
              </Pressable>
            </View>

            {/* Title & Subtitle */}
            <Text style={[styles.sessionModalTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
              {selectedSession?.title || "Class Attendance Session"}
            </Text>
            <Text style={styles.sessionModalSub}>
              {selectedSession?.course || "Course"} • {selectedSession?.event_date || ""} • {selectedSession?.room || "Classroom"}
            </Text>

            {/* 4-Metric Summary Stats Card */}
            <View
              style={[
                styles.metricsCard,
                {
                  backgroundColor: isDark ? "#1F2937" : "#FFFFFF",
                  borderColor: isDark ? "rgba(255,255,255,0.1)" : "#E2E8F0",
                },
              ]}
            >
              <View style={styles.metricCol}>
                <Text style={styles.metricLabel}>ENROLLED</Text>
                <Text style={[styles.metricVal, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
                  {rosterTotalCount}
                </Text>
              </View>
              <View style={styles.metricDivider} />
              <View style={styles.metricCol}>
                <Text style={styles.metricLabel}>PRESENT</Text>
                <Text style={[styles.metricVal, { color: "#10B981" }]}>
                  {rosterPresentCount}
                </Text>
              </View>
              <View style={styles.metricDivider} />
              <View style={styles.metricCol}>
                <Text style={styles.metricLabel}>ABSENT</Text>
                <Text style={[styles.metricVal, { color: "#EF4444" }]}>
                  {rosterAbsentCount}
                </Text>
              </View>
              <View style={styles.metricDivider} />
              <View style={styles.metricCol}>
                <Text style={styles.metricLabel}>RATE</Text>
                <Text style={[styles.metricVal, { color: rosterRate >= 70 ? "#10B981" : "#EF4444" }]}>
                  {rosterRate}%
                </Text>
              </View>
            </View>

            {/* Action Buttons Row (4 Buttons) */}
            <View style={styles.actionBtnsRow}>
              {/* Button 1: Export PDF */}
              <Pressable
                style={[styles.actionBtn, { backgroundColor: "#059669" }]}
                onPress={() => downloadPdf(selectedSession)}
                disabled={pdfDownloadingId === selectedSession?.session_id}
              >
                {pdfDownloadingId === selectedSession?.session_id ? (
                  <ActivityIndicator size="small" color="#FFFFFF" />
                ) : (
                  <>
                    <MaterialCommunityIcons name="file-pdf-box" size={16} color="#FFFFFF" />
                    <Text style={styles.actionBtnText}>Export PDF</Text>
                  </>
                )}
              </Pressable>

              {/* Button 2: Edit Info */}
              <Pressable
                style={[styles.actionBtn, { backgroundColor: "#8B5CF6" }]}
                onPress={() => setShowEditModal(true)}
              >
                <MaterialCommunityIcons name="pencil" size={15} color="#FFFFFF" />
                <Text style={styles.actionBtnText}>Edit Info</Text>
              </Pressable>

              {/* Button 3: Finalize */}
              <Pressable
                style={[styles.actionBtn, { backgroundColor: "#0284C7" }]}
                onPress={handleFinalizeSession}
              >
                <MaterialCommunityIcons name="check-all" size={17} color="#FFFFFF" />
                <Text style={styles.actionBtnText}>Finalize</Text>
              </Pressable>

              {/* Button 4: Delete */}
              <Pressable
                style={styles.deleteIconBtn}
                onPress={handleDeleteSession}
              >
                <MaterialCommunityIcons name="trash-can-outline" size={18} color="#EF4444" />
              </Pressable>
            </View>

            {/* Search & Filter Row */}
            <View style={styles.searchFilterRow}>
              <View
                style={[
                  styles.rosterSearchBar,
                  {
                    backgroundColor: isDark ? "#1F2937" : "#FFFFFF",
                    borderColor: isDark ? "rgba(255,255,255,0.1)" : "#E2E8F0",
                  },
                ]}
              >
                <MaterialCommunityIcons name="magnify" size={18} color="#94A3B8" />
                <TextInput
                  style={[styles.rosterSearchInput, { color: isDark ? "#F8FAFC" : "#0F172A" }]}
                  placeholder="Search students in this session..."
                  placeholderTextColor="#94A3B8"
                  value={rosterSearch}
                  onChangeText={setRosterSearch}
                />
              </View>

              <View style={styles.rosterFilterPills}>
                {(["ALL", "PRESENT", "ABSENT"] as const).map((tab) => {
                  const active = rosterFilterTab === tab;
                  return (
                    <Pressable
                      key={tab}
                      style={[
                        styles.rosterPill,
                        active && styles.rosterPillActive,
                      ]}
                      onPress={() => setRosterFilterTab(tab)}
                    >
                      <Text
                        style={[
                          styles.rosterPillText,
                          active && styles.rosterPillTextActive,
                        ]}
                      >
                        {tab === "ALL" ? "All" : tab === "PRESENT" ? "Present" : "Absent"}
                      </Text>
                    </Pressable>
                  );
                })}
              </View>
            </View>

            {/* Modal Body / Students List */}
            {rosterBusy ? (
              <View style={styles.modalLoading}>
                <ActivityIndicator size="large" color="#0284C7" />
                <Text style={[styles.loadingText, { color: "#64748B" }]}>Loading Scholar Records...</Text>
              </View>
            ) : filteredRosterStudents.length === 0 ? (
              <View style={styles.modalEmpty}>
                <MaterialCommunityIcons name="account-search-outline" size={40} color="#94A3B8" />
                <Text style={styles.emptyTitle}>No Students Found</Text>
                <Text style={styles.emptySub}>No student records match your search or filter.</Text>
              </View>
            ) : (
              <ScrollView contentContainerStyle={{ paddingBottom: 40 }} showsVerticalScrollIndicator={false}>
                {filteredRosterStudents.map((st, i) => {
                  const isPresent =
                    String(st.status || st.final_attendance_status || st.initial_attendance_status).toUpperCase() ===
                    "PRESENT";
                  const photoUri = st.profile_photo_base64 || (st.profile_picture ? `${API}${st.profile_picture}` : null);

                  return (
                    <View
                      key={st.student_id || st.id || i}
                      style={[
                        styles.rosterStudentCard,
                        {
                          backgroundColor: isDark ? "#1E293B" : "#FFFFFF",
                          borderColor: isDark ? "rgba(255,255,255,0.08)" : "#E2E8F0",
                        },
                      ]}
                    >
                      {/* Avatar */}
                      <View style={styles.studentAvatarCircle}>
                        {photoUri ? (
                          <Image source={{ uri: photoUri }} style={styles.studentAvatarImg} resizeMode="cover" />
                        ) : (
                          <View style={styles.studentAvatarInitial}>
                            <Text style={styles.studentAvatarInitialText}>
                              {(st.name || st.student_name || "S").charAt(0).toUpperCase()}
                            </Text>
                          </View>
                        )}
                      </View>

                      {/* Info */}
                      <View style={{ flex: 1, paddingHorizontal: 10 }}>
                        <Text
                          style={[
                            styles.studentRowName,
                            { color: isDark ? "#F8FAFC" : "#0F172A" },
                          ]}
                          numberOfLines={1}
                        >
                          {st.name || st.student_name || "Scholar"}
                        </Text>
                        <Text style={styles.studentRowMeta} numberOfLines={1}>
                          {st.student_id} • Roll: {st.roll_number || st.student_id}
                        </Text>
                      </View>

                      {/* Action Toggle Buttons: [Present] [Absent] */}
                      <View style={styles.toggleBtnGroup}>
                        <Pressable
                          style={[
                            styles.toggleBtn,
                            isPresent
                              ? { backgroundColor: "#10B981" }
                              : { backgroundColor: isDark ? "#334155" : "#F1F5F9" },
                          ]}
                          onPress={() => handleToggleAttendance(st.student_id, "PRESENT")}
                        >
                          <Text
                            style={[
                              styles.toggleBtnText,
                              { color: isPresent ? "#FFFFFF" : isDark ? "#94A3B8" : "#64748B" },
                            ]}
                          >
                            Present
                          </Text>
                        </Pressable>

                        <Pressable
                          style={[
                            styles.toggleBtn,
                            !isPresent
                              ? { backgroundColor: "#EF4444" }
                              : { backgroundColor: isDark ? "#334155" : "#F1F5F9" },
                          ]}
                          onPress={() => handleToggleAttendance(st.student_id, "ABSENT")}
                        >
                          <Text
                            style={[
                              styles.toggleBtnText,
                              { color: !isPresent ? "#FFFFFF" : isDark ? "#94A3B8" : "#64748B" },
                            ]}
                          >
                            Absent
                          </Text>
                        </Pressable>
                      </View>
                    </View>
                  );
                })}
              </ScrollView>
            )}
          </View>
        </View>
      </Modal>

      {/* ── Edit Session Info Modal ── */}
      <Modal visible={showEditModal} animationType="fade" transparent onRequestClose={() => setShowEditModal(false)}>
        <View style={styles.modalBackdrop}>
          <View style={[styles.editInfoModalCard, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}>
            <View style={styles.modalHeader}>
              <Text style={[styles.modalTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
                Edit Session Details
              </Text>
              <Pressable onPress={() => setShowEditModal(false)}>
                <MaterialCommunityIcons name="close" size={22} color="#64748B" />
              </Pressable>
            </View>

            <Text style={styles.editFieldLabel}>Session Title / Subject</Text>
            <TextInput
              style={[
                styles.editFormInput,
                {
                  color: isDark ? "#F8FAFC" : "#0F172A",
                  borderColor: isDark ? "rgba(255,255,255,0.12)" : "#E2E8F0",
                },
              ]}
              value={editTitle}
              onChangeText={setEditTitle}
              placeholder="e.g. Major Project Class Attendance"
              placeholderTextColor="#94A3B8"
            />

            <Text style={styles.editFieldLabel}>Room / Location</Text>
            <TextInput
              style={[
                styles.editFormInput,
                {
                  color: isDark ? "#F8FAFC" : "#0F172A",
                  borderColor: isDark ? "rgba(255,255,255,0.12)" : "#E2E8F0",
                },
              ]}
              value={editRoom}
              onChangeText={setEditRoom}
              placeholder="e.g. Lab 204 or BIT LAB"
              placeholderTextColor="#94A3B8"
            />

            <Pressable style={styles.saveEditBtn} onPress={handleSaveEdit}>
              <MaterialCommunityIcons name="content-save-outline" size={17} color="#FFFFFF" />
              <Text style={styles.saveEditBtnText}>Save Changes</Text>
            </Pressable>
          </View>
        </View>
      </Modal>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    paddingHorizontal: 16,
    paddingTop: 8,
  },
  topHeader: {
    marginBottom: 12,
  },
  archiveBadge: {
    alignSelf: "flex-start",
    paddingHorizontal: 8,
    paddingVertical: 3,
    borderRadius: 6,
    borderWidth: 1,
    marginBottom: 6,
  },
  archiveBadgeText: {
    fontSize: 10,
    fontWeight: "800",
    letterSpacing: 0.5,
  },
  titleRow: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
  },
  mainTitle: {
    fontSize: 22,
    fontWeight: "900",
    letterSpacing: -0.3,
  },
  subTitle: {
    fontSize: 12,
    color: "#64748B",
    marginTop: 2,
  },
  refreshBtn: {
    width: 36,
    height: 36,
    borderRadius: 18,
    alignItems: "center",
    justifyContent: "center",
  },
  monthCard: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
    paddingHorizontal: 12,
    paddingVertical: 10,
    borderRadius: 14,
    borderWidth: 1,
    marginBottom: 12,
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 1 },
    shadowOpacity: 0.03,
    shadowRadius: 4,
    elevation: 1,
  },
  monthNavBtn: {
    padding: 4,
  },
  monthText: {
    fontSize: 14.5,
    fontWeight: "800",
  },
  sessionCountSub: {
    fontSize: 11,
    color: "#64748B",
    marginTop: 1,
  },
  allSessionsToggle: {
    paddingHorizontal: 10,
    paddingVertical: 5,
    borderRadius: 8,
    borderWidth: 1,
  },
  allSessionsToggleText: {
    fontSize: 11,
    fontWeight: "700",
  },
  statCardsRow: {
    flexDirection: "row",
    gap: 8,
    marginBottom: 12,
  },
  statCard: {
    flex: 1,
    paddingVertical: 10,
    paddingHorizontal: 8,
    borderRadius: 12,
    borderWidth: 1,
    alignItems: "center",
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 1 },
    shadowOpacity: 0.02,
    shadowRadius: 3,
    elevation: 1,
  },
  statLabel: {
    fontSize: 9.5,
    fontWeight: "700",
    color: "#64748B",
  },
  statValue: {
    fontSize: 19,
    fontWeight: "900",
    marginVertical: 2,
  },
  statSub: {
    fontSize: 9.5,
    fontWeight: "700",
    color: "#64748B",
  },
  searchBar: {
    flexDirection: "row",
    alignItems: "center",
    borderRadius: 12,
    paddingHorizontal: 12,
    paddingVertical: 9,
    borderWidth: 1,
    marginBottom: 12,
  },
  searchInput: {
    flex: 1,
    fontSize: 13,
    marginLeft: 8,
  },
  filterTabsRow: {
    flexDirection: "row",
    gap: 6,
    marginBottom: 14,
    flexWrap: "wrap",
  },
  filterTabPill: {
    paddingHorizontal: 12,
    paddingVertical: 6,
    borderRadius: 20,
    backgroundColor: "#FFFFFF",
    borderWidth: 1,
    borderColor: "#E2E8F0",
  },
  filterTabPillActive: {
    backgroundColor: "#0284C7",
    borderColor: "#0284C7",
  },
  filterTabText: {
    fontSize: 11.5,
    fontWeight: "700",
    color: "#64748B",
  },
  filterTabTextActive: {
    color: "#FFFFFF",
  },
  sessionCard: {
    borderRadius: 16,
    padding: 14,
    borderWidth: 1,
    marginBottom: 12,
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.04,
    shadowRadius: 6,
    elevation: 2,
  },
  cardHeaderRow: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
  },
  sessionTitle: {
    fontSize: 14.5,
    fontWeight: "800",
    flex: 1,
    marginRight: 8,
  },
  statusPillActive: {
    flexDirection: "row",
    alignItems: "center",
    gap: 4,
    paddingHorizontal: 8,
    paddingVertical: 3,
    borderRadius: 6,
    backgroundColor: "#F0F9FF",
    borderWidth: 1,
    borderColor: "#BAE6FD",
  },
  statusTextActive: {
    fontSize: 10,
    fontWeight: "800",
    color: "#0284C7",
    letterSpacing: 0.5,
  },
  statusPillFinalized: {
    flexDirection: "row",
    alignItems: "center",
    gap: 4,
    paddingHorizontal: 8,
    paddingVertical: 3,
    borderRadius: 6,
    backgroundColor: "#ECFDF5",
    borderWidth: 1,
    borderColor: "#A7F3D0",
  },
  statusTextFinalized: {
    fontSize: 10,
    fontWeight: "800",
    color: "#059669",
    letterSpacing: 0.5,
  },
  courseSubtitle: {
    fontSize: 12.5,
    fontWeight: "700",
    color: "#0284C7",
    marginTop: 4,
    lineHeight: 17,
  },
  metaRow: {
    flexDirection: "row",
    alignItems: "center",
    gap: 16,
    marginTop: 8,
  },
  metaItem: {
    flexDirection: "row",
    alignItems: "center",
    gap: 4,
  },
  metaText: {
    fontSize: 11.5,
    color: "#64748B",
    fontWeight: "600",
  },
  roomRow: {
    flexDirection: "row",
    alignItems: "center",
    gap: 5,
    marginTop: 6,
  },
  roomText: {
    fontSize: 11.5,
    fontWeight: "700",
    color: "#64748B",
  },
  progressHeaderRow: {
    flexDirection: "row",
    justifyContent: "space-between",
    alignItems: "center",
    marginTop: 10,
    marginBottom: 4,
  },
  progressLabel: {
    fontSize: 11.5,
    color: "#64748B",
  },
  progressValue: {
    fontSize: 11.5,
    fontWeight: "800",
  },
  progressBarTrack: {
    height: 4,
    borderRadius: 2,
    backgroundColor: "#F1F5F9",
    overflow: "hidden",
    marginBottom: 12,
  },
  progressBarFill: {
    height: "100%",
    borderRadius: 2,
  },
  actionsRow: {
    flexDirection: "row",
    gap: 8,
  },
  rosterBtn: {
    flex: 1,
    height: 38,
    borderRadius: 10,
    borderWidth: 1,
    borderColor: "#BAE6FD",
    backgroundColor: "#F0F9FF",
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "center",
    gap: 6,
  },
  rosterBtnText: {
    fontSize: 12,
    fontWeight: "700",
    color: "#0284C7",
  },
  pdfBtn: {
    width: 80,
    height: 38,
    borderRadius: 10,
    borderWidth: 1,
    borderColor: "#A7F3D0",
    backgroundColor: "#ECFDF5",
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "center",
    gap: 5,
  },
  pdfBtnText: {
    fontSize: 12,
    fontWeight: "700",
    color: "#059669",
  },
  centerBox: {
    alignItems: "center",
    justifyContent: "center",
    paddingVertical: 50,
  },
  loadingText: {
    fontSize: 13,
    marginTop: 10,
  },
  emptyCard: {
    alignItems: "center",
    justifyContent: "center",
    paddingVertical: 60,
  },
  emptyTitle: {
    fontSize: 16,
    fontWeight: "800",
    marginTop: 10,
  },
  emptySub: {
    fontSize: 12.5,
    color: "#64748B",
    textAlign: "center",
    maxWidth: 260,
    marginTop: 4,
  },
  modalBackdrop: {
    flex: 1,
    paddingTop: 40,
  },
  modalSheet: {
    flex: 1,
    borderTopLeftRadius: 20,
    borderTopRightRadius: 20,
    borderWidth: 1,
    padding: 16,
  },
  modalHeader: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
    marginBottom: 16,
    paddingBottom: 12,
    borderBottomWidth: 1,
    borderBottomColor: "#E2E8F0",
  },
  modalTitle: {
    fontSize: 16,
    fontWeight: "800",
  },
  modalSub: {
    fontSize: 11.5,
    color: "#64748B",
    marginTop: 2,
  },
  modalCloseBtn: {
    padding: 6,
  },
  modalLoading: {
    padding: 40,
    alignItems: "center",
  },
  modalEmpty: {
    padding: 40,
    alignItems: "center",
  },
  rosterStudentRow: {
    flexDirection: "row",
    alignItems: "center",
    padding: 10,
    borderRadius: 10,
    borderWidth: 1,
    marginBottom: 8,
  },
  studentInitialBox: {
    width: 34,
    height: 34,
    borderRadius: 17,
    alignItems: "center",
    justifyContent: "center",
  },
  studentInitialText: {
    fontSize: 14,
    fontWeight: "800",
  },
  studentName: {
    fontSize: 13,
    fontWeight: "700",
  },
  studentMeta: {
    fontSize: 11,
    color: "#64748B",
    marginTop: 1,
  },
  statusBadgeSmall: {
    paddingHorizontal: 8,
    paddingVertical: 3,
    borderRadius: 6,
    borderWidth: 1,
  },
  statusBadgeSmallText: {
    fontSize: 9.5,
    fontWeight: "800",
    letterSpacing: 0.5,
  },
  sessionHeaderRow: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
    marginBottom: 8,
  },
  sessionActiveBadge: {
    paddingHorizontal: 8,
    paddingVertical: 3,
    borderRadius: 6,
    borderWidth: 1,
  },
  sessionActiveBadgeText: {
    fontSize: 10,
    fontWeight: "800",
    letterSpacing: 0.5,
  },
  sessionIdText: {
    fontSize: 11.5,
    fontWeight: "700",
    color: "#64748B",
    fontFamily: Platform.OS === "ios" ? "Menlo" : "monospace",
  },
  sessionModalTitle: {
    fontSize: 18,
    fontWeight: "900",
    marginTop: 2,
  },
  sessionModalSub: {
    fontSize: 12,
    fontWeight: "700",
    color: "#0284C7",
    marginTop: 3,
    marginBottom: 12,
  },
  metricsCard: {
    flexDirection: "row",
    alignItems: "center",
    borderRadius: 14,
    borderWidth: 1,
    paddingVertical: 12,
    marginBottom: 12,
  },
  metricCol: {
    flex: 1,
    alignItems: "center",
  },
  metricLabel: {
    fontSize: 10,
    fontWeight: "800",
    color: "#64748B",
    letterSpacing: 0.5,
    marginBottom: 3,
  },
  metricVal: {
    fontSize: 18,
    fontWeight: "900",
  },
  metricDivider: {
    width: 1,
    height: 28,
    backgroundColor: "#E2E8F0",
  },
  actionBtnsRow: {
    flexDirection: "row",
    alignItems: "center",
    gap: 8,
    marginBottom: 12,
  },
  actionBtn: {
    flex: 1,
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "center",
    gap: 5,
    paddingVertical: 9,
    borderRadius: 10,
  },
  actionBtnText: {
    color: "#FFFFFF",
    fontSize: 12,
    fontWeight: "800",
  },
  deleteIconBtn: {
    width: 38,
    height: 38,
    borderRadius: 10,
    backgroundColor: "#FEE2E2",
    alignItems: "center",
    justifyContent: "center",
    borderWidth: 1,
    borderColor: "#FCA5A5",
  },
  searchFilterRow: {
    flexDirection: "row",
    alignItems: "center",
    gap: 8,
    marginBottom: 12,
  },
  rosterSearchBar: {
    flex: 1,
    flexDirection: "row",
    alignItems: "center",
    borderWidth: 1,
    borderRadius: 10,
    paddingHorizontal: 10,
    paddingVertical: 6,
  },
  rosterSearchInput: {
    flex: 1,
    fontSize: 12,
    marginLeft: 6,
  },
  rosterFilterPills: {
    flexDirection: "row",
    gap: 4,
  },
  rosterPill: {
    paddingHorizontal: 9,
    paddingVertical: 6,
    borderRadius: 8,
    backgroundColor: "#F1F5F9",
    borderWidth: 1,
    borderColor: "#E2E8F0",
  },
  rosterPillActive: {
    backgroundColor: "#0284C7",
    borderColor: "#0284C7",
  },
  rosterPillText: {
    fontSize: 11,
    fontWeight: "700",
    color: "#64748B",
  },
  rosterPillTextActive: {
    color: "#FFFFFF",
  },
  rosterStudentCard: {
    flexDirection: "row",
    alignItems: "center",
    borderRadius: 12,
    borderWidth: 1,
    padding: 10,
    marginBottom: 8,
  },
  studentAvatarCircle: {
    width: 42,
    height: 42,
    borderRadius: 21,
    overflow: "hidden",
    backgroundColor: "#E0F2FE",
    alignItems: "center",
    justifyContent: "center",
  },
  studentAvatarImg: {
    width: "100%",
    height: "100%",
  },
  studentAvatarInitial: {
    width: "100%",
    height: "100%",
    alignItems: "center",
    justifyContent: "center",
    backgroundColor: "#0284C7",
  },
  studentAvatarInitialText: {
    color: "#FFFFFF",
    fontSize: 16,
    fontWeight: "800",
  },
  studentRowName: {
    fontSize: 13.5,
    fontWeight: "800",
  },
  studentRowMeta: {
    fontSize: 11,
    color: "#64748B",
    marginTop: 2,
  },
  toggleBtnGroup: {
    flexDirection: "row",
    gap: 6,
  },
  toggleBtn: {
    paddingHorizontal: 12,
    paddingVertical: 6,
    borderRadius: 8,
    minWidth: 62,
    alignItems: "center",
  },
  toggleBtnText: {
    fontSize: 11.5,
    fontWeight: "800",
  },
  editInfoModalCard: {
    width: "100%",
    maxWidth: 400,
    borderRadius: 18,
    padding: 18,
  },
  editFieldLabel: {
    fontSize: 12,
    fontWeight: "700",
    color: "#64748B",
    marginTop: 10,
    marginBottom: 4,
  },
  editFormInput: {
    borderWidth: 1,
    borderRadius: 10,
    paddingHorizontal: 12,
    paddingVertical: 9,
    fontSize: 13,
  },
  saveEditBtn: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "center",
    gap: 6,
    backgroundColor: "#8B5CF6",
    paddingVertical: 12,
    borderRadius: 10,
    marginTop: 18,
  },
  saveEditBtnText: {
    color: "#FFFFFF",
    fontSize: 13,
    fontWeight: "800",
  },
});

export default AttendanceArchiveScreen;
