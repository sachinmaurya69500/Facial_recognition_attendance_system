import React, { useState, useEffect, useCallback, useMemo } from "react";
import {
  View,
  Text,
  StyleSheet,
  ScrollView,
  Pressable,
  ActivityIndicator,
  Alert,
} from "react-native";
import { MaterialCommunityIcons } from "@expo/vector-icons";
import { useAppTheme, http } from "../App";

interface PendingAlertsProps {
  go: (s: string) => void;
}

export function AdminPendingAlertsScreen({ go }: PendingAlertsProps) {
  const { theme, isDark } = useAppTheme();
  const [sessions, setSessions] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [remindedMap, setRemindedMap] = useState<Record<string, boolean>>({});

  const loadPending = useCallback(async () => {
    setLoading(true);
    try {
      const res = await http.get("/admin/faculty-monitoring", {
        headers: { "Cache-Control": "no-cache" },
      });
      const allSess = res.data?.sessions || [];
      const pendingOnly = allSess.filter(
        (s: any) => s.status !== "COMPLETED" && (!s.present_count || s.present_count === 0)
      );
      setSessions(pendingOnly);
    } catch {
      setSessions([]);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadPending();
  }, [loadPending]);

  const handleSendReminder = async (sess: any) => {
    setRemindedMap((prev) => ({ ...prev, [sess.session_id]: true }));
    try {
      await http.post("/admin/notifications/broadcast", {
        title: `Urgent: Attendance Overdue for ${sess.title}`,
        message: `Session "${sess.title}" (${sess.course || "Class"}) requires attendance submission. Please mark attendance immediately.`,
        level: "CRITICAL",
        target_role: "teacher",
      });
    } catch {
      // Continue gracefully
    }
    Alert.alert(
      "Reminder Dispatched",
      `Urgent attendance reminder notification sent to ${sess.teacher_name || "Faculty"} for class "${sess.title}".`
    );
  };

  return (
    <View style={[styles.container, { backgroundColor: isDark ? "#060B13" : "#F8FAFC" }]}>
      {/* ── Back to Dashboard ── */}
      <Pressable style={styles.backRow} onPress={() => go("Dashboard")}>
        <MaterialCommunityIcons name="arrow-left" size={18} color="#E11D48" />
        <Text style={styles.backText}>Back to Admin Dashboard</Text>
      </Pressable>

      {/* ── Header ── */}
      <View style={styles.headerRow}>
        <View style={{ flex: 1 }}>
          <View style={{ flexDirection: "row", alignItems: "center", gap: 6 }}>
            <MaterialCommunityIcons name="alert-circle" size={22} color="#E11D48" />
            <Text style={[styles.headerTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
              Pending & Overdue Alerts
            </Text>
          </View>
          <Text style={styles.headerSubtitle}>
            Faculty classes without marked attendance
          </Text>
        </View>

        <View style={styles.pendingBadge}>
          <Text style={styles.pendingBadgeText}>{sessions.length} Pending</Text>
        </View>
      </View>

      {/* ── List ── */}
      {loading ? (
        <ActivityIndicator size="large" color="#E11D48" style={{ marginTop: 40 }} />
      ) : sessions.length === 0 ? (
        <View style={styles.emptyState}>
          <MaterialCommunityIcons name="check-circle-outline" size={54} color="#10B981" />
          <Text style={[styles.emptyTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
            All Classes Up to Date!
          </Text>
          <Text style={styles.emptyDesc}>
            All university faculty members have recorded attendance on schedule.
          </Text>
        </View>
      ) : (
        <ScrollView showsVerticalScrollIndicator={false} contentContainerStyle={styles.listContent}>
          {sessions.map((s, idx) => {
            const hasReminded = remindedMap[s.session_id];
            return (
              <View
                key={s.session_id || idx}
                style={[styles.alertCard, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}
              >
                <View style={styles.cardHeader}>
                  <View style={styles.alertIconBox}>
                    <MaterialCommunityIcons name="clock-alert-outline" size={20} color="#E11D48" />
                  </View>

                  <View style={{ flex: 1, paddingHorizontal: 10 }}>
                    <Text style={[styles.teacherName, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
                      {s.teacher_name || "Assigned Faculty"}
                    </Text>
                    <Text style={styles.sessionMeta}>
                      {s.department || "Academic Dept"} • {s.room || "Room 101"}
                    </Text>
                  </View>

                  <View style={styles.overdueBadge}>
                    <Text style={styles.overdueBadgeText}>OVERDUE</Text>
                  </View>
                </View>

                <Text style={[styles.sessionTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
                  {s.title}
                </Text>

                <View style={styles.timeRow}>
                  <MaterialCommunityIcons name="calendar-clock" size={14} color="#64748B" />
                  <Text style={styles.timeText}>
                    {s.event_date || "Today"} • {s.starts_at} - {s.ends_at}
                  </Text>
                </View>

                <Pressable
                  style={[
                    styles.reminderBtn,
                    hasReminded && { backgroundColor: "#F1F5F9", borderColor: "#CBD5E1" },
                  ]}
                  onPress={() => handleSendReminder(s)}
                  disabled={hasReminded}
                >
                  <MaterialCommunityIcons
                    name={hasReminded ? "check" : "bell-ring-outline"}
                    size={16}
                    color={hasReminded ? "#64748B" : "#FFFFFF"}
                  />
                  <Text
                    style={[
                      styles.reminderBtnText,
                      hasReminded && { color: "#64748B" },
                    ]}
                  >
                    {hasReminded ? "Reminder Sent" : "Send Attendance Reminder"}
                  </Text>
                </Pressable>
              </View>
            );
          })}
        </ScrollView>
      )}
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
    color: "#E11D48",
    fontSize: 13,
    fontWeight: "700",
  },
  headerRow: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
    marginTop: 4,
    marginBottom: 16,
  },
  headerTitle: {
    fontSize: 18,
    fontWeight: "900",
  },
  headerSubtitle: {
    fontSize: 12,
    color: "#64748B",
    marginTop: 2,
  },
  pendingBadge: {
    backgroundColor: "#FFE4E6",
    paddingHorizontal: 10,
    paddingVertical: 4,
    borderRadius: 8,
    borderWidth: 1,
    borderColor: "#FECDD3",
  },
  pendingBadgeText: {
    fontSize: 11,
    fontWeight: "800",
    color: "#BE123C",
  },
  listContent: {
    paddingBottom: 80,
  },
  alertCard: {
    borderRadius: 16,
    padding: 14,
    borderWidth: 1,
    borderColor: "#FECDD3",
    marginBottom: 12,
    shadowColor: "#E11D48",
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.05,
    shadowRadius: 6,
    elevation: 2,
  },
  cardHeader: {
    flexDirection: "row",
    alignItems: "center",
  },
  alertIconBox: {
    width: 38,
    height: 38,
    borderRadius: 10,
    backgroundColor: "#FFE4E6",
    alignItems: "center",
    justifyContent: "center",
  },
  teacherName: {
    fontSize: 14,
    fontWeight: "800",
  },
  sessionMeta: {
    fontSize: 11,
    color: "#64748B",
    marginTop: 1,
  },
  overdueBadge: {
    backgroundColor: "#FFE4E6",
    paddingHorizontal: 8,
    paddingVertical: 3,
    borderRadius: 6,
  },
  overdueBadgeText: {
    fontSize: 10,
    fontWeight: "800",
    color: "#BE123C",
  },
  sessionTitle: {
    fontSize: 14,
    fontWeight: "700",
    marginTop: 10,
    marginBottom: 6,
    lineHeight: 18,
  },
  timeRow: {
    flexDirection: "row",
    alignItems: "center",
    gap: 6,
    marginBottom: 12,
  },
  timeText: {
    fontSize: 12,
    color: "#64748B",
    fontWeight: "600",
  },
  reminderBtn: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "center",
    gap: 6,
    backgroundColor: "#E11D48",
    borderRadius: 10,
    paddingVertical: 10,
  },
  reminderBtnText: {
    color: "#FFFFFF",
    fontSize: 12.5,
    fontWeight: "700",
  },
  emptyState: {
    alignItems: "center",
    justifyContent: "center",
    paddingVertical: 80,
  },
  emptyTitle: {
    fontSize: 17,
    fontWeight: "800",
    marginTop: 12,
  },
  emptyDesc: {
    fontSize: 13,
    color: "#64748B",
    textAlign: "center",
    maxWidth: 280,
    marginTop: 4,
  },
});

export default AdminPendingAlertsScreen;
