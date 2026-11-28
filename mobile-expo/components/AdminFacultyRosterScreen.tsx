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

interface FacultyRosterProps {
  go: (s: string) => void;
}

export function AdminFacultyRosterScreen({ go }: FacultyRosterProps) {
  const { theme, isDark } = useAppTheme();
  const [faculties, setFaculties] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState("");

  const loadRoster = useCallback(async () => {
    setLoading(true);
    try {
      const res = await http.get("/admin/faculty-monitoring", {
        headers: { "Cache-Control": "no-cache" },
      });
      setFaculties(res.data?.faculties || []);
    } catch {
      setFaculties([]);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadRoster();
  }, [loadRoster]);

  const filteredFaculties = useMemo(() => {
    if (!search.trim()) return faculties;
    const q = search.toLowerCase();
    return faculties.filter(
      (f) =>
        (f.display_name || f.username || "").toLowerCase().includes(q) ||
        (f.email || "").toLowerCase().includes(q) ||
        (f.designation || "").toLowerCase().includes(q) ||
        (f.department || "").toLowerCase().includes(q)
    );
  }, [faculties, search]);

  return (
    <View style={[styles.container, { backgroundColor: isDark ? "#060B13" : "#F8FAFC" }]}>
      {/* ── Back to Dashboard ── */}
      <Pressable style={styles.backRow} onPress={() => go("Dashboard")}>
        <MaterialCommunityIcons name="arrow-left" size={18} color="#D97706" />
        <Text style={styles.backText}>Back to Admin Dashboard</Text>
      </Pressable>

      {/* ── Screen Header ── */}
      <View style={styles.headerRow}>
        <View style={{ flex: 1 }}>
          <Text style={[styles.headerTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
            University Faculty Roster
          </Text>
          <Text style={styles.headerSubtitle}>
            {faculties.length} Registered instructors across departments
          </Text>
        </View>

        <Pressable
          style={styles.addBtn}
          onPress={() => go("Add Teacher")}
        >
          <MaterialCommunityIcons name="plus" size={16} color="#FFFFFF" />
          <Text style={styles.addBtnText}>+ Add Faculty</Text>
        </Pressable>
      </View>

      {/* ── Search Bar ── */}
      <View style={[styles.searchBar, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}>
        <MaterialCommunityIcons name="magnify" size={20} color="#94A3B8" />
        <TextInput
          style={[styles.searchInput, { color: isDark ? "#F8FAFC" : "#0F172A" }]}
          placeholder="Search faculty by name, department, or ID..."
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

      {/* ── Faculty List ── */}
      {loading ? (
        <ActivityIndicator size="large" color="#D97706" style={{ marginTop: 40 }} />
      ) : filteredFaculties.length === 0 ? (
        <View style={styles.emptyState}>
          <MaterialCommunityIcons name="account-search-outline" size={48} color="#94A3B8" />
          <Text style={[styles.emptyTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
            No Faculty Members Found
          </Text>
          <Text style={styles.emptyDesc}>
            No faculty instructors match your search term.
          </Text>
        </View>
      ) : (
        <ScrollView showsVerticalScrollIndicator={false} contentContainerStyle={styles.listContent}>
          {filteredFaculties.map((f, idx) => (
            <View
              key={f.id || idx}
              style={[styles.facultyCard, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}
            >
              <View style={styles.cardHeader}>
                <View style={styles.avatarBox}>
                  <Text style={styles.avatarText}>
                    {(f.display_name || f.username || "F").charAt(0).toUpperCase()}
                  </Text>
                </View>

                <View style={{ flex: 1, paddingHorizontal: 12 }}>
                  <Text style={[styles.facultyName, { color: isDark ? "#F8FAFC" : "#0F172A" }]} numberOfLines={1}>
                    {f.display_name || f.username}
                  </Text>
                  <Text style={styles.facultyDesignation} numberOfLines={1}>
                    {f.designation || "Faculty Member"}
                  </Text>
                  <Text style={styles.facultyDept} numberOfLines={1}>
                    {f.department || "Dev Sanskriti Vishwavidyalaya"}
                  </Text>
                </View>

                <View style={styles.activePill}>
                  <Text style={styles.activePillText}>ACTIVE</Text>
                </View>
              </View>

              <View style={styles.cardMetaRow}>
                <View style={styles.metaCol}>
                  <Text style={styles.metaLabel}>Sessions Marked</Text>
                  <Text style={[styles.metaVal, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
                    {f.completed_sessions || 0} / {f.total_sessions || 0}
                  </Text>
                </View>
                <View style={styles.metaCol}>
                  <Text style={styles.metaLabel}>University Email</Text>
                  <Text style={[styles.metaVal, { color: isDark ? "#F8FAFC" : "#0F172A" }]} numberOfLines={1}>
                    {f.email || `${f.username}@dsvv.ac.in`}
                  </Text>
                </View>
              </View>
            </View>
          ))}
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
    color: "#D97706",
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
  addBtn: {
    flexDirection: "row",
    alignItems: "center",
    gap: 4,
    backgroundColor: "#D97706",
    paddingHorizontal: 12,
    paddingVertical: 7,
    borderRadius: 8,
  },
  addBtnText: {
    color: "#FFFFFF",
    fontSize: 12,
    fontWeight: "800",
  },
  searchBar: {
    flexDirection: "row",
    alignItems: "center",
    borderRadius: 12,
    paddingHorizontal: 12,
    paddingVertical: 9,
    borderWidth: 1,
    borderColor: "#E2E8F0",
    marginBottom: 14,
  },
  searchInput: {
    flex: 1,
    fontSize: 13,
    marginLeft: 8,
  },
  listContent: {
    paddingBottom: 80,
  },
  facultyCard: {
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
    width: 44,
    height: 44,
    borderRadius: 12,
    backgroundColor: "#FEF3C7",
    alignItems: "center",
    justifyContent: "center",
  },
  avatarText: {
    fontSize: 20,
    fontWeight: "900",
    color: "#B45309",
  },
  facultyName: {
    fontSize: 15,
    fontWeight: "800",
  },
  facultyDesignation: {
    fontSize: 12,
    color: "#D97706",
    fontWeight: "600",
    marginTop: 1,
  },
  facultyDept: {
    fontSize: 11,
    color: "#64748B",
    marginTop: 1,
  },
  activePill: {
    paddingHorizontal: 8,
    paddingVertical: 3,
    borderRadius: 6,
    backgroundColor: "#DCFCE7",
  },
  activePillText: {
    fontSize: 10,
    fontWeight: "800",
    color: "#166534",
  },
  cardMetaRow: {
    flexDirection: "row",
    marginTop: 12,
    paddingTop: 10,
    borderTopWidth: 1,
    borderTopColor: "#F1F5F9",
    gap: 16,
  },
  metaCol: {
    flex: 1,
  },
  metaLabel: {
    fontSize: 11,
    color: "#64748B",
    marginBottom: 2,
  },
  metaVal: {
    fontSize: 12.5,
    fontWeight: "700",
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
});

export default AdminFacultyRosterScreen;
