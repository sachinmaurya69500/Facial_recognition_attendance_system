import React, { useState, useEffect, useCallback, useMemo } from "react";
import {
  View,
  Text,
  StyleSheet,
  TextInput,
  ScrollView,
  Pressable,
  ActivityIndicator,
  Modal,
} from "react-native";
import { MaterialCommunityIcons } from "@expo/vector-icons";
import { useAppTheme, http } from "../App";

interface FacultyFeedProps {
  go: (s: string) => void;
}

export function AdminFacultyFeedScreen({ go }: FacultyFeedProps) {
  const { theme, isDark } = useAppTheme();
  const [sessions, setSessions] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [filterTab, setFilterTab] = useState<"all" | "marked" | "pending">("all");
  const [search, setSearch] = useState("");
  const [selectedSession, setSelectedSession] = useState<any | null>(null);

  const loadFeed = useCallback(async () => {
    setLoading(true);
    try {
      const res = await http.get("/admin/faculty-monitoring", {
        headers: { "Cache-Control": "no-cache" },
      });
      setSessions(res.data?.sessions || []);
    } catch {
      setSessions([]);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadFeed();
  }, [loadFeed]);

  const markedCount = useMemo(
    () => sessions.filter((s) => s.status === "COMPLETED" || s.present_count > 0).length,
    [sessions]
  );
  const pendingCount = useMemo(
    () => sessions.filter((s) => s.status !== "COMPLETED" && (!s.present_count || s.present_count === 0)).length,
    [sessions]
  );

  const filteredSessions = useMemo(() => {
    let list = sessions;
    if (filterTab === "marked") {
      list = list.filter((s) => s.status === "COMPLETED" || s.present_count > 0);
    } else if (filterTab === "pending") {
      list = list.filter((s) => s.status !== "COMPLETED" && (!s.present_count || s.present_count === 0));
    }

    if (search.trim()) {
      const q = search.toLowerCase();
      list = list.filter(
        (s) =>
          (s.teacher_name || "").toLowerCase().includes(q) ||
          (s.title || "").toLowerCase().includes(q) ||
          (s.course || "").toLowerCase().includes(q) ||
          (s.department || "").toLowerCase().includes(q) ||
          (s.room || "").toLowerCase().includes(q)
      );
    }
    return list;
  }, [sessions, filterTab, search]);

  return (
    <View style={[styles.container, { backgroundColor: isDark ? "#060B13" : "#F8FAFC" }]}>
      {/* ── Back to Dashboard ── */}
      <Pressable style={styles.backRow} onPress={() => go("Dashboard")}>
        <MaterialCommunityIcons name="arrow-left" size={18} color="#0284C7" />
        <Text style={styles.backText}>Back to Admin Dashboard</Text>
      </Pressable>

      {/* ── Screen Header ── */}
      <View style={styles.headerRow}>
        <View style={{ flex: 1 }}>
          <Text style={[styles.headerTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
            Faculty Live Feed
          </Text>
          <Text style={styles.headerSubtitle}>
            Live classroom attendance supervision ({sessions.length} total sessions)
          </Text>
        </View>
        <Pressable style={styles.refreshBtn} onPress={loadFeed}>
          <MaterialCommunityIcons name="refresh" size={18} color="#475569" />
        </Pressable>
      </View>

      {/* ── Search Bar ── */}
      <View style={[styles.searchBar, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}>
        <MaterialCommunityIcons name="magnify" size={20} color="#94A3B8" />
        <TextInput
          style={[styles.searchInput, { color: isDark ? "#F8FAFC" : "#0F172A" }]}
          placeholder="Search faculty name, course, department, or room..."
          placeholderTextColor="#94A3B8"
          value={search}
          onChangeText={setSearch}
        />
        {!!search && (
          <Pressable onPress={() => setSearch("")}>
            <MaterialCommunityIcons name="close-circle" size={16} color="#94A3B8" />
          </Pressable>
        )}
      </View>

      {/* ── Filter Tabs ── */}
      <View style={styles.filterTabsRow}>
        <Pressable
          style={[
            styles.filterTabPill,
            filterTab === "all" && styles.filterTabPillActive,
          ]}
          onPress={() => setFilterTab("all")}
        >
          <Text
            style={[
              styles.filterTabText,
              filterTab === "all" && styles.filterTabTextActive,
            ]}
          >
            All Classes ({sessions.length})
          </Text>
        </Pressable>

        <Pressable
          style={[
            styles.filterTabPill,
            filterTab === "marked" && styles.filterTabPillActive,
          ]}
          onPress={() => setFilterTab("marked")}
        >
          <Text
            style={[
              styles.filterTabText,
              filterTab === "marked" && styles.filterTabTextActive,
            ]}
          >
            Marked Present ({markedCount})
          </Text>
        </Pressable>

        <Pressable
          style={[
            styles.filterTabPill,
            filterTab === "pending" && styles.filterTabPillActive,
          ]}
          onPress={() => setFilterTab("pending")}
        >
          <Text
            style={[
              styles.filterTabText,
              filterTab === "pending" && styles.filterTabTextActive,
            ]}
          >
            Pending / Overdue ({pendingCount})
          </Text>
        </Pressable>
      </View>

      {/* ── Feed List ── */}
      {loading ? (
        <ActivityIndicator size="large" color="#0284C7" style={{ marginTop: 40 }} />
      ) : filteredSessions.length === 0 ? (
        <View style={styles.emptyState}>
          <MaterialCommunityIcons name="clipboard-text-search-outline" size={48} color="#94A3B8" />
          <Text style={[styles.emptyTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
            No Sessions Found
          </Text>
          <Text style={styles.emptyDesc}>
            No faculty attendance sessions match your search or filter criteria.
          </Text>
        </View>
      ) : (
        <ScrollView showsVerticalScrollIndicator={false} contentContainerStyle={styles.listContent}>
          {filteredSessions.map((s, idx) => {
            const isCompleted = s.status === "COMPLETED" || (s.present_count > 0 && s.status !== "ACTIVE");
            const isMarked = s.present_count > 0;
            const pct = s.attendance_pct ?? (s.roster_count ? Math.round((s.present_count / s.roster_count) * 100) : 0);

            const badgeBg = isCompleted ? "#DCFCE7" : isMarked ? "#E0F2FE" : "#FEF3C7";
            const badgeColor = isCompleted ? "#166534" : isMarked ? "#0284C7" : "#B45309";
            const badgeLabel = isCompleted ? "MARKED" : isMarked ? "IN PROGRESS" : "PENDING";

            return (
              <View
                key={s.session_id || idx}
                style={[styles.sessionCard, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}
              >
                {/* Top Row: Avatar + Faculty Name + Dept + Status Badge */}
                <View style={styles.cardHeader}>
                  <View style={[styles.avatarBox, { backgroundColor: isMarked ? "#E0F2FE" : "#F1F5F9" }]}>
                    <MaterialCommunityIcons
                      name={isCompleted ? "account-check" : "account-clock"}
                      size={20}
                      color={isCompleted ? "#16A34A" : "#0284C7"}
                    />
                  </View>

                  <View style={{ flex: 1, paddingHorizontal: 10 }}>
                    <Text style={[styles.teacherName, { color: isDark ? "#F8FAFC" : "#0F172A" }]} numberOfLines={1}>
                      {s.teacher_name || "Faculty Instructor"}
                    </Text>
                    <Text style={styles.deptText} numberOfLines={1}>
                      {s.department || "Academic Dept"} • {s.room || "Campus Hall"}
                    </Text>
                  </View>

                  <View style={[styles.statusBadge, { backgroundColor: badgeBg }]}>
                    <Text style={[styles.statusBadgeText, { color: badgeColor }]}>{badgeLabel}</Text>
                  </View>
                </View>

                {/* Session Title */}
                <Text style={[styles.sessionTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
                  {s.course ? `${s.course}: ` : ""}{s.title}
                </Text>

                {/* Clock / Time Row */}
                <View style={styles.timeRow}>
                  <MaterialCommunityIcons name="clock-outline" size={14} color="#64748B" />
                  <Text style={styles.timeText}>
                    {s.starts_at || "09:00:00"} - {s.ends_at || "11:00:00"}
                  </Text>
                </View>

                {/* Attendance Progress Line */}
                <View style={styles.progressRow}>
                  <Text style={styles.progressLabel}>Attendance Marked:</Text>
                  <Text style={[styles.progressVal, { color: isMarked ? "#0284C7" : "#B45309" }]}>
                    {s.roster_count
                      ? `${s.present_count || 0} / ${s.roster_count} Scholars (${pct}%)`
                      : `${s.present_count || 0} Marked so far`}
                  </Text>
                </View>

                <View style={styles.progressBarTrack}>
                  <View
                    style={[
                      styles.progressBarFill,
                      {
                        width: `${Math.min(pct || (s.present_count ? 40 : 5), 100)}%`,
                        backgroundColor: isCompleted ? "#16A34A" : "#0284C7",
                      },
                    ]}
                  />
                </View>

                {/* Action Buttons */}
                <View style={styles.actionsRow}>
                  <Pressable
                    style={styles.actionBtnSecondary}
                    onPress={() => setSelectedSession(s)}
                  >
                    <MaterialCommunityIcons name="text-box-search-outline" size={15} color="#0284C7" />
                    <Text style={styles.actionBtnSecondaryText}>View Details</Text>
                  </Pressable>

                  <Pressable
                    style={styles.actionBtnSecondary}
                    onPress={() => go("Attendance")}
                  >
                    <MaterialCommunityIcons name="history" size={15} color="#475569" />
                    <Text style={[styles.actionBtnSecondaryText, { color: "#475569" }]}>History</Text>
                  </Pressable>
                </View>
              </View>
            );
          })}
        </ScrollView>
      )}

      {/* ── Session Detail Modal ── */}
      <Modal visible={!!selectedSession} animationType="fade" transparent>
        <View style={styles.modalBackdrop}>
          <View style={[styles.modalCard, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}>
            <View style={styles.modalHeader}>
              <Text style={[styles.modalTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
                Class Attendance Details
              </Text>
              <Pressable onPress={() => setSelectedSession(null)}>
                <MaterialCommunityIcons name="close" size={22} color="#64748B" />
              </Pressable>
            </View>

            {selectedSession && (
              <View>
                <Text style={{ fontSize: 16, fontWeight: "800", color: "#0284C7", marginBottom: 6 }}>
                  {selectedSession.title}
                </Text>
                <Text style={{ color: "#64748B", fontSize: 13, marginBottom: 10 }}>
                  Instructor: {selectedSession.teacher_name} ({selectedSession.teacher_email || "No email"})
                </Text>
                <Text style={{ color: "#64748B", fontSize: 13, marginBottom: 10 }}>
                  Room: {selectedSession.room} • {selectedSession.department}
                </Text>
                <Text style={{ color: "#64748B", fontSize: 13, marginBottom: 14 }}>
                  Time: {selectedSession.starts_at} - {selectedSession.ends_at} • Date: {selectedSession.event_date}
                </Text>

                <View
                  style={{
                    backgroundColor: "#F1F5F9",
                    padding: 12,
                    borderRadius: 10,
                    marginBottom: 16,
                  }}
                >
                  <Text style={{ fontWeight: "700", color: "#0F172A", marginBottom: 2 }}>
                    Verified Scholars: {selectedSession.present_count || 0}
                  </Text>
                  <Text style={{ fontSize: 12, color: "#64748B" }}>
                    Total Enrolled Scholars: {selectedSession.roster_count || "All registered"}
                  </Text>
                </View>

                <Pressable
                  style={[styles.actionBtnPrimary, { backgroundColor: "#0284C7" }]}
                  onPress={() => {
                    setSelectedSession(null);
                    go("Attendance");
                  }}
                >
                  <MaterialCommunityIcons name="file-document-outline" size={16} color="#FFFFFF" />
                  <Text style={{ color: "#FFFFFF", fontWeight: "700", marginLeft: 6 }}>
                    Open Full Session Archive
                  </Text>
                </Pressable>
              </View>
            )}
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
  backRow: {
    flexDirection: "row",
    alignItems: "center",
    gap: 6,
    paddingVertical: 8,
  },
  backText: {
    color: "#0284C7",
    fontSize: 13,
    fontWeight: "700",
  },
  headerRow: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
    marginTop: 4,
    marginBottom: 12,
  },
  headerTitle: {
    fontSize: 20,
    fontWeight: "900",
  },
  headerSubtitle: {
    fontSize: 12,
    color: "#64748B",
    marginTop: 2,
  },
  refreshBtn: {
    width: 36,
    height: 36,
    borderRadius: 18,
    backgroundColor: "#F1F5F9",
    alignItems: "center",
    justifyContent: "center",
  },
  searchBar: {
    flexDirection: "row",
    alignItems: "center",
    borderRadius: 12,
    paddingHorizontal: 12,
    paddingVertical: 9,
    borderWidth: 1,
    borderColor: "#E2E8F0",
    marginBottom: 12,
  },
  searchInput: {
    flex: 1,
    fontSize: 13,
    marginLeft: 8,
  },
  filterTabsRow: {
    flexDirection: "row",
    gap: 8,
    marginBottom: 14,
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
  listContent: {
    paddingBottom: 80,
  },
  sessionCard: {
    borderRadius: 16,
    padding: 14,
    borderWidth: 1,
    borderColor: "#E2E8F0",
    marginBottom: 12,
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.04,
    shadowRadius: 6,
    elevation: 2,
  },
  cardHeader: {
    flexDirection: "row",
    alignItems: "center",
  },
  avatarBox: {
    width: 38,
    height: 38,
    borderRadius: 10,
    alignItems: "center",
    justifyContent: "center",
  },
  teacherName: {
    fontSize: 14,
    fontWeight: "800",
  },
  deptText: {
    fontSize: 11,
    color: "#64748B",
    marginTop: 1,
  },
  statusBadge: {
    paddingHorizontal: 8,
    paddingVertical: 3,
    borderRadius: 6,
  },
  statusBadgeText: {
    fontSize: 10,
    fontWeight: "800",
    letterSpacing: 0.5,
  },
  sessionTitle: {
    fontSize: 13.5,
    fontWeight: "700",
    marginTop: 10,
    marginBottom: 6,
    lineHeight: 18,
  },
  timeRow: {
    flexDirection: "row",
    alignItems: "center",
    gap: 5,
    marginBottom: 10,
  },
  timeText: {
    fontSize: 12,
    color: "#64748B",
    fontWeight: "600",
  },
  progressRow: {
    flexDirection: "row",
    justifyContent: "space-between",
    alignItems: "center",
    marginBottom: 6,
  },
  progressLabel: {
    fontSize: 11.5,
    color: "#64748B",
  },
  progressVal: {
    fontSize: 11.5,
    fontWeight: "700",
  },
  progressBarTrack: {
    height: 4,
    borderRadius: 2,
    backgroundColor: "#F1F5F9",
    overflow: "hidden",
    marginBottom: 14,
  },
  progressBarFill: {
    height: "100%",
    borderRadius: 2,
  },
  actionsRow: {
    flexDirection: "row",
    gap: 8,
  },
  actionBtnSecondary: {
    flex: 1,
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "center",
    gap: 6,
    paddingVertical: 8,
    borderRadius: 8,
    backgroundColor: "#F1F5F9",
  },
  actionBtnSecondaryText: {
    fontSize: 12,
    fontWeight: "700",
    color: "#0284C7",
  },
  actionBtnPrimary: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "center",
    paddingVertical: 12,
    borderRadius: 10,
  },
  emptyState: {
    alignItems: "center",
    justifyContent: "center",
    paddingVertical: 60,
  },
  emptyTitle: {
    fontSize: 16,
    fontWeight: "800",
    marginTop: 10,
  },
  emptyDesc: {
    fontSize: 12.5,
    color: "#64748B",
    textAlign: "center",
    maxWidth: 260,
    marginTop: 4,
  },
  modalBackdrop: {
    flex: 1,
    backgroundColor: "rgba(0,0,0,0.5)",
    justifyContent: "center",
    alignItems: "center",
    padding: 16,
  },
  modalCard: {
    width: "100%",
    maxWidth: 400,
    borderRadius: 20,
    padding: 18,
  },
  modalHeader: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
    marginBottom: 14,
  },
  modalTitle: {
    fontSize: 16,
    fontWeight: "800",
  },
});

export default AdminFacultyFeedScreen;
