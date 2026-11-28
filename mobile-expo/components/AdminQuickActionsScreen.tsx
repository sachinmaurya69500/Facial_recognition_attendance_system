import React, { useState } from "react";
import {
  View,
  Text,
  StyleSheet,
  TextInput,
  Pressable,
  ActivityIndicator,
  Alert,
} from "react-native";
import { MaterialCommunityIcons } from "@expo/vector-icons";
import { useAppTheme, http } from "../App";

interface QuickActionsProps {
  go: (s: string) => void;
}

export function AdminQuickActionsScreen({ go }: QuickActionsProps) {
  const { theme, isDark } = useAppTheme();

  // Alert Form State
  const [targetAudience, setTargetAudience] = useState<"all" | "students" | "teachers" | "others">("all");
  const [category, setCategory] = useState<"Alert" | "Academic" | "Campus" | "Security" | "Attendance">("Alert");
  const [title, setTitle] = useState("");
  const [message, setMessage] = useState("");
  const [sending, setSending] = useState(false);

  const audienceLabel =
    targetAudience === "all"
      ? "ALL"
      : targetAudience === "students"
      ? "STUDENTS"
      : targetAudience === "teachers"
      ? "TEACHERS"
      : "GUESTS";

  const handleDispatchAlert = async () => {
    if (!title.trim() || !message.trim()) {
      Alert.alert("Missing Fields", "Please enter both an alert title and message details.");
      return;
    }

    setSending(true);
    try {
      const backendTargetRole =
        targetAudience === "all"
          ? null
          : targetAudience === "students"
          ? "student"
          : targetAudience === "teachers"
          ? "teacher"
          : "others";

      await http.post("/admin/notifications/broadcast", {
        title: title.trim(),
        message: message.trim(),
        level: category === "Security" || category === "Alert" ? "CRITICAL" : "MEDIUM",
        target_role: backendTargetRole,
        category: category.toLowerCase(),
      });

      Alert.alert(
        "Alert Dispatched",
        `Successfully broadcast "${title.trim()}" to ${
          targetAudience === "all" ? "all campus users" : targetAudience
        }.`
      );
      setTitle("");
      setMessage("");
    } catch (e: any) {
      const detail = e?.response?.data?.detail || e?.message || "Failed to dispatch alert.";
      Alert.alert("Dispatch Error", detail);
    } finally {
      setSending(false);
    }
  };

  const hubCommands = [
    {
      id: "add_faculty",
      title: "Add Faculty",
      subtitle: "Register instructor",
      icon: "account-tie",
      color: "#D97706",
      bg: isDark ? "rgba(217, 119, 6, 0.15)" : "#FEF3C7",
      action: () => go("Add Teacher"),
    },
    {
      id: "add_student",
      title: "Add Student",
      subtitle: "Register scholar",
      icon: "account-plus",
      color: "#0284C7",
      bg: isDark ? "rgba(2, 132, 199, 0.15)" : "#E0F2FE",
      action: () => go("Add Student"),
    },
    {
      id: "faculty_feed",
      title: "Faculty Staff",
      subtitle: "Live supervision",
      icon: "account-voice",
      color: "#2563EB",
      bg: isDark ? "rgba(37, 99, 235, 0.15)" : "#DBEAFE",
      action: () => go("FacultyFeed"),
    },
    {
      id: "campus_scholars",
      title: "Campus Scholars",
      subtitle: "Student directory",
      icon: "school-outline",
      color: "#7C3AED",
      bg: isDark ? "rgba(124, 58, 237, 0.15)" : "#EDE9FE",
      action: () => go("Students"),
    },
    {
      id: "academic_tree",
      title: "Academic Tree",
      subtitle: "Hierarchy inspector",
      icon: "layers-outline",
      color: "#059669",
      bg: isDark ? "rgba(5, 150, 105, 0.15)" : "#D1FAE5",
      action: () => go("Academic"),
    },
    {
      id: "session_history",
      title: "Session History",
      subtitle: "Attendance rosters",
      icon: "calendar-clock",
      color: "#10B981",
      bg: isDark ? "rgba(16, 185, 129, 0.15)" : "#DCFCE7",
      action: () => go("Attendance"),
    },
    {
      id: "visitors",
      title: "Visitors Directory",
      subtitle: "Pre-reg & gate passes",
      icon: "badge-account-outline",
      color: "#0D9488",
      bg: isDark ? "rgba(13, 148, 136, 0.15)" : "#CCFBF1",
      action: () => go("Visitors"),
    },
    {
      id: "audit_reports",
      title: "Audit Reports",
      subtitle: "Official signed PDFs",
      icon: "file-chart-outline",
      color: "#3B82F6",
      bg: isDark ? "rgba(59, 130, 246, 0.15)" : "#DBEAFE",
      action: () => go("Reports"),
    },
  ];

  return (
    <View style={[styles.container, { backgroundColor: isDark ? "#060B13" : "#F8FAFC" }]}>
      {/* ── Back to Dashboard ── */}
      <Pressable style={styles.backRow} onPress={() => go("Dashboard")}>
        <MaterialCommunityIcons name="arrow-left" size={18} color="#8B5CF6" />
        <Text style={styles.backText}>Back to Admin Dashboard</Text>
      </Pressable>

      {/* ── Header ── */}
      <View style={styles.headerRow}>
        <Text style={[styles.headerTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
          Quick Actions & Commands
        </Text>
        <Text style={styles.headerSubtitle}>
          Campus commands hub, role notifications & instant administration tools
        </Text>
      </View>

      {/* ── Issue Role Alert & Notification Card ── */}
      <View
        style={[
          styles.alertCard,
          {
            backgroundColor: isDark ? "#111827" : "#FFFFFF",
            borderColor: isDark ? "rgba(255,255,255,0.08)" : "#E2E8F0",
          },
        ]}
      >
        <View style={styles.alertCardHeader}>
          <View style={[styles.megaphoneBox, { backgroundColor: isDark ? "rgba(139, 92, 246, 0.2)" : "#EDE9FE" }]}>
            <MaterialCommunityIcons name="bullhorn-outline" size={20} color="#8B5CF6" />
          </View>
          <View style={{ flex: 1, paddingLeft: 12 }}>
            <Text style={[styles.alertCardTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
              Issue Role Alert & Notification
            </Text>
            <Text style={styles.alertCardSub}>
              Directly sends notification to users of selected roles
            </Text>
          </View>
        </View>

        {/* Target Audience */}
        <Text style={styles.fieldLabel}>TARGET AUDIENCE</Text>
        <View style={styles.pillRow}>
          {[
            { id: "all", label: "All Users" },
            { id: "students", label: "Students" },
            { id: "teachers", label: "Teachers" },
            { id: "others", label: "Visitors / Guests" },
          ].map((item) => {
            const active = targetAudience === item.id;
            return (
              <Pressable
                key={item.id}
                style={[
                  styles.audiencePill,
                  {
                    backgroundColor: active
                      ? "#8B5CF6"
                      : isDark
                      ? "#1F2937"
                      : "#F1F5F9",
                  },
                ]}
                onPress={() => setTargetAudience(item.id as any)}
              >
                <Text
                  style={[
                    styles.audiencePillText,
                    { color: active ? "#FFFFFF" : isDark ? "#94A3B8" : "#475569" },
                  ]}
                >
                  {item.label}
                </Text>
              </Pressable>
            );
          })}
        </View>

        {/* Category */}
        <Text style={styles.fieldLabel}>CATEGORY</Text>
        <View style={styles.pillRow}>
          {["Alert", "Academic", "Campus", "Security", "Attendance"].map((cat) => {
            const active = category === cat;
            return (
              <Pressable
                key={cat}
                style={[
                  styles.categoryPill,
                  {
                    backgroundColor: active
                      ? isDark
                        ? "rgba(14, 165, 233, 0.2)"
                        : "#E0F2FE"
                      : isDark
                      ? "#1F2937"
                      : "#FFFFFF",
                    borderColor: active
                      ? "#0284C7"
                      : isDark
                      ? "rgba(255,255,255,0.1)"
                      : "#E2E8F0",
                  },
                ]}
                onPress={() => setCategory(cat as any)}
              >
                <Text
                  style={[
                    styles.categoryPillText,
                    { color: active ? "#0284C7" : isDark ? "#94A3B8" : "#64748B" },
                  ]}
                >
                  {cat}
                </Text>
              </Pressable>
            );
          })}
        </View>

        {/* Alert Title */}
        <Text style={styles.inputLabel}>Alert Title *</Text>
        <TextInput
          style={[
            styles.textInput,
            {
              backgroundColor: isDark ? "#1F2937" : "#FFFFFF",
              borderColor: isDark ? "rgba(255,255,255,0.12)" : "#E2E8F0",
              color: isDark ? "#F8FAFC" : "#0F172A",
            },
          ]}
          placeholder="e.g. Schedule Change / Campus Safety Notice"
          placeholderTextColor="#94A3B8"
          value={title}
          onChangeText={setTitle}
        />

        {/* Message Details */}
        <Text style={styles.inputLabel}>Message Details *</Text>
        <TextInput
          style={[
            styles.textInputMultiline,
            {
              backgroundColor: isDark ? "#1F2937" : "#FFFFFF",
              borderColor: isDark ? "rgba(255,255,255,0.12)" : "#E2E8F0",
              color: isDark ? "#F8FAFC" : "#0F172A",
            },
          ]}
          placeholder="Enter the detailed announcement or alert to be shown in target users' notification center..."
          placeholderTextColor="#94A3B8"
          multiline
          numberOfLines={3}
          value={message}
          onChangeText={setMessage}
        />

        {/* Dispatch Button */}
        <Pressable
          style={styles.dispatchBtn}
          onPress={handleDispatchAlert}
          disabled={sending}
        >
          {sending ? (
            <ActivityIndicator size="small" color="#FFFFFF" />
          ) : (
            <>
              <MaterialCommunityIcons name="send" size={17} color="#FFFFFF" />
              <Text style={styles.dispatchBtnText}>
                Dispatch Alert to {audienceLabel}
              </Text>
            </>
          )}
        </Pressable>
      </View>

      {/* ── UNIVERSITY COMMANDS HUB ── */}
      <Text style={[styles.hubSectionTitle, { color: isDark ? "#94A3B8" : "#64748B" }]}>
        UNIVERSITY COMMANDS HUB
      </Text>

      {/* 2-Column Grid */}
      <View style={styles.hubGrid}>
        {hubCommands.map((cmd) => (
          <Pressable
            key={cmd.id}
            style={[
              styles.hubCard,
              {
                backgroundColor: isDark ? "#111827" : "#FFFFFF",
                borderColor: isDark ? "rgba(255,255,255,0.08)" : "#E2E8F0",
              },
            ]}
            onPress={cmd.action}
          >
            <View style={[styles.hubIconBox, { backgroundColor: cmd.bg }]}>
              <MaterialCommunityIcons name={cmd.icon as any} size={22} color={cmd.color} />
            </View>
            <Text style={[styles.hubCardTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]} numberOfLines={1}>
              {cmd.title}
            </Text>
            <Text style={styles.hubCardSub} numberOfLines={1}>
              {cmd.subtitle}
            </Text>
          </Pressable>
        ))}
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    paddingHorizontal: 16,
    paddingTop: 8,
    paddingBottom: 40,
  },
  backRow: {
    flexDirection: "row",
    alignItems: "center",
    gap: 6,
    paddingVertical: 8,
    marginBottom: 4,
  },
  backText: {
    fontSize: 13,
    fontWeight: "700",
    color: "#8B5CF6",
  },
  headerRow: {
    marginBottom: 16,
  },
  headerTitle: {
    fontSize: 22,
    fontWeight: "900",
  },
  headerSubtitle: {
    fontSize: 12,
    color: "#64748B",
    marginTop: 3,
  },
  alertCard: {
    borderRadius: 18,
    padding: 16,
    borderWidth: 1,
    marginBottom: 22,
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.04,
    shadowRadius: 6,
    elevation: 2,
  },
  alertCardHeader: {
    flexDirection: "row",
    alignItems: "center",
    marginBottom: 14,
  },
  megaphoneBox: {
    width: 38,
    height: 38,
    borderRadius: 12,
    alignItems: "center",
    justifyContent: "center",
  },
  alertCardTitle: {
    fontSize: 15,
    fontWeight: "900",
  },
  alertCardSub: {
    fontSize: 11.5,
    color: "#64748B",
    marginTop: 2,
  },
  fieldLabel: {
    fontSize: 10.5,
    fontWeight: "800",
    color: "#64748B",
    letterSpacing: 0.6,
    marginTop: 10,
    marginBottom: 6,
  },
  pillRow: {
    flexDirection: "row",
    flexWrap: "wrap",
    gap: 8,
    marginBottom: 8,
  },
  audiencePill: {
    paddingHorizontal: 14,
    paddingVertical: 7,
    borderRadius: 20,
  },
  audiencePillText: {
    fontSize: 12,
    fontWeight: "700",
  },
  categoryPill: {
    paddingHorizontal: 12,
    paddingVertical: 6,
    borderRadius: 8,
    borderWidth: 1,
  },
  categoryPillText: {
    fontSize: 11.5,
    fontWeight: "700",
  },
  inputLabel: {
    fontSize: 12,
    fontWeight: "700",
    color: "#475569",
    marginTop: 10,
    marginBottom: 4,
  },
  textInput: {
    borderWidth: 1,
    borderRadius: 10,
    paddingHorizontal: 12,
    paddingVertical: 9,
    fontSize: 13,
  },
  textInputMultiline: {
    borderWidth: 1,
    borderRadius: 10,
    paddingHorizontal: 12,
    paddingVertical: 9,
    fontSize: 13,
    minHeight: 70,
    textAlignVertical: "top",
  },
  dispatchBtn: {
    backgroundColor: "#8B5CF6",
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "center",
    gap: 8,
    paddingVertical: 12,
    borderRadius: 12,
    marginTop: 16,
    shadowColor: "#8B5CF6",
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.25,
    shadowRadius: 5,
    elevation: 3,
  },
  dispatchBtnText: {
    color: "#FFFFFF",
    fontSize: 13.5,
    fontWeight: "800",
    letterSpacing: 0.3,
  },
  hubSectionTitle: {
    fontSize: 11.5,
    fontWeight: "900",
    letterSpacing: 0.8,
    marginBottom: 12,
  },
  hubGrid: {
    flexDirection: "row",
    flexWrap: "wrap",
    gap: 12,
  },
  hubCard: {
    width: "48%",
    borderRadius: 16,
    padding: 14,
    borderWidth: 1,
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 1 },
    shadowOpacity: 0.03,
    shadowRadius: 4,
    elevation: 1,
  },
  hubIconBox: {
    width: 38,
    height: 38,
    borderRadius: 12,
    alignItems: "center",
    justifyContent: "center",
    marginBottom: 10,
  },
  hubCardTitle: {
    fontSize: 13.5,
    fontWeight: "900",
  },
  hubCardSub: {
    fontSize: 11,
    color: "#64748B",
    marginTop: 2,
  },
});

export default AdminQuickActionsScreen;
