import React, { useState, useEffect, useCallback, useMemo } from "react";
import {
  View,
  Text,
  StyleSheet,
  TextInput,
  ScrollView,
  Pressable,
  ActivityIndicator,
} from "react-native";
import { MaterialCommunityIcons } from "@expo/vector-icons";
import { useAppTheme, http } from "../App";

interface AllLogsProps {
  go: (s: string) => void;
}

export function AdminAllLogsScreen({ go }: AllLogsProps) {
  const { theme, isDark } = useAppTheme();
  const [logs, setLogs] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState("");
  const [statusFilter, setStatusFilter] = useState<"ALL" | "PRESENT" | "ABSENT">("ALL");

  const loadLogs = useCallback(async () => {
    setLoading(true);
    try {
      const res = await http.get("/admin/attendance", {
        headers: { "Cache-Control": "no-cache" },
      });
      setLogs(res.data?.attendance || []);
    } catch {
      setLogs([]);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadLogs();
  }, [loadLogs]);

  const filteredLogs = useMemo(() => {
    let list = logs;
    if (statusFilter !== "ALL") {
      list = list.filter((l) => (l.status || "").toUpperCase() === statusFilter);
    }
    if (search.trim()) {
      const q = search.toLowerCase();
      list = list.filter(
        (l) =>
          (l.name || "").toLowerCase().includes(q) ||
          (l.student_id || "").toLowerCase().includes(q) ||
          (l.title || "").toLowerCase().includes(q) ||
          (l.course || "").toLowerCase().includes(q)
      );
    }
    return list;
  }, [logs, statusFilter, search]);

  return (
    <View style={[styles.container, { backgroundColor: isDark ? "#060B13" : "#F8FAFC" }]}>
      {/* ── Back to Dashboard ── */}
      <Pressable style={styles.backRow} onPress={() => go("Dashboard")}>
        <MaterialCommunityIcons name="arrow-left" size={18} color="#0284C7" />
        <Text style={styles.backText}>Back to Admin Dashboard</Text>
      </Pressable>

      {/* ── Header ── */}
      <View style={styles.headerRow}>
        <View style={{ flex: 1 }}>
          <Text style={[styles.headerTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
            Attendance Audit Logs
          </Text>
          <Text style={styles.headerSubtitle}>
            Complete attendance audit history ({logs.length} records)
          </Text>
        </View>
        <Pressable style={styles.refreshBtn} onPress={loadLogs}>
          <MaterialCommunityIcons name="refresh" size={18} color="#475569" />
        </Pressable>
      </View>

      {/* ── Search Bar ── */}
      <View style={[styles.searchBar, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}>
        <MaterialCommunityIcons name="magnify" size={20} color="#94A3B8" />
        <TextInput
          style={[styles.searchInput, { color: isDark ? "#F8FAFC" : "#0F172A" }]}
          placeholder="Filter by student name, ID, or session..."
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
        {(["ALL", "PRESENT", "ABSENT"] as const).map((tab) => {
          const isActive = statusFilter === tab;
          return (
            <Pressable
              key={tab}
              style={[
                styles.filterTabPill,
                isActive && styles.filterTabPillActive,
              ]}
              onPress={() => setStatusFilter(tab)}
            >
              <Text
                style={[
                  styles.filterTabText,
                  isActive && styles.filterTabTextActive,
                ]}
              >
                {tab === "ALL" ? `All Logs (${logs.length})` : tab}
              </Text>
            </Pressable>
          );
        })}
      </View>

      {/* ── Logs List ── */}
      {loading ? (
        <ActivityIndicator size="large" color="#0284C7" style={{ marginTop: 40 }} />
      ) : filteredLogs.length === 0 ? (
        <View style={styles.emptyState}>
          <MaterialCommunityIcons name="clipboard-text-off-outline" size={48} color="#94A3B8" />
          <Text style={[styles.emptyTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
            No Log Records Found
          </Text>
          <Text style={styles.emptyDesc}>
            No verified attendance logs match your search or filter.
          </Text>
        </View>
      ) : (
        <ScrollView showsVerticalScrollIndicator={false} contentContainerStyle={styles.listContent}>
          {filteredLogs.slice(0, 100).map((log, idx) => {
            const isPresent = (log.status || "").toUpperCase() === "PRESENT";
            return (
              <View
                key={log.id || idx}
                style={[styles.logCard, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}
              >
                <View style={styles.logHeader}>
                  <View style={{ flex: 1 }}>
                    <Text style={[styles.studentName, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
                      {log.name || "Enrolled Scholar"}
                    </Text>
                    <Text style={styles.studentId}>
                      ID: {log.student_id} • {log.title || log.course}
                    </Text>
                  </View>

                  <View
                    style={[
                      styles.statusPill,
                      { backgroundColor: isPresent ? "#DCFCE7" : "#FEE2E2" },
                    ]}
                  >
                    <Text
                      style={[
                        styles.statusPillText,
                        { color: isPresent ? "#166534" : "#991B1B" },
                      ]}
                    >
                      {isPresent ? "PRESENT" : "ABSENT"}
                    </Text>
                  </View>
                </View>

                <View style={styles.logFooter}>
                  <Text style={styles.logTimestamp}>
                    {log.timestamp ? String(log.timestamp).slice(0, 19).replace("T", " ") : log.event_date || "Today"}
                  </Text>
                  {log.confidence_score && (
                    <Text style={styles.confidenceText}>
                      Match: {Math.round(log.confidence_score * 100)}%
                    </Text>
                  )}
                </View>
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
    paddingHorizontal: 14,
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
  logCard: {
    borderRadius: 14,
    padding: 12,
    borderWidth: 1,
    borderColor: "#E2E8F0",
    marginBottom: 10,
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 1 },
    shadowOpacity: 0.03,
    shadowRadius: 4,
    elevation: 1,
  },
  logHeader: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
  },
  studentName: {
    fontSize: 14,
    fontWeight: "800",
  },
  studentId: {
    fontSize: 11.5,
    color: "#64748B",
    marginTop: 2,
  },
  statusPill: {
    paddingHorizontal: 8,
    paddingVertical: 3,
    borderRadius: 6,
  },
  statusPillText: {
    fontSize: 10,
    fontWeight: "800",
  },
  logFooter: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
    marginTop: 8,
    paddingTop: 8,
    borderTopWidth: 1,
    borderTopColor: "#F1F5F9",
  },
  logTimestamp: {
    fontSize: 11,
    color: "#94A3B8",
  },
  confidenceText: {
    fontSize: 11,
    color: "#10B981",
    fontWeight: "700",
  },
  emptyState: {
    alignItems: "center",
    justifyContent: "center",
    paddingVertical: 80,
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
});

export default AdminAllLogsScreen;
