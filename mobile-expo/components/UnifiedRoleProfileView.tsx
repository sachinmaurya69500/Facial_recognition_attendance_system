import React, { useState, useEffect } from "react";
import {
  View,
  Text,
  Image,
  StyleSheet,
  Pressable,
  Switch,
  Modal,
  ScrollView,
  ActivityIndicator,
  Alert,
} from "react-native";
import { MaterialCommunityIcons } from "@expo/vector-icons";
import { useAppTheme, http } from "../App";
import DSVVIdCard from "./DSVVIdCard";

interface UnifiedProfileProps {
  role: "admin" | "teacher" | "student" | "others";
  user: any;
  onLogout: () => void;
  go?: (s: string) => void;
}

export function UnifiedRoleProfileView({
  role,
  user,
  onLogout,
  go,
}: UnifiedProfileProps) {
  const { theme, isDark } = useAppTheme();
  const [profile, setProfile] = useState<any>(user);
  const [pushAlerts, setPushAlerts] = useState(true);
  const [biometricConsent, setBiometricConsent] = useState(true);
  const [showPasswordModal, setShowPasswordModal] = useState(false);
  const [showAuditModal, setShowAuditModal] = useState(false);
  const [showQrModal, setShowQrModal] = useState(false);
  const [auditLogs, setAuditLogs] = useState<any[]>([]);
  const [loadingAudit, setLoadingAudit] = useState(false);

  // Fetch updated profile
  useEffect(() => {
    const endpoint =
      role === "admin"
        ? "/auth/profile"
        : role === "teacher"
        ? "/teacher/profile"
        : "/auth/profile";

    // Use current token from user
    const token = user?.token;
    if (token) {
      http
        .get(endpoint)
        .then((res) => {
          setProfile(res.data?.profile || user);
        })
        .catch(() => {
          setProfile(user);
        });
    }
  }, [role, user]);

  const loadAuditLogs = async () => {
    setLoadingAudit(true);
    setShowAuditModal(true);
    try {
      const res = await http.get(
        role === "admin" ? "/admin/biometric-audit-logs" : "/student/attendance-sessions"
      );
      setAuditLogs(res.data?.audit_logs || res.data?.sessions || []);
    } catch {
      setAuditLogs([]);
    } finally {
      setLoadingAudit(false);
    }
  };

  const displayName =
    profile?.display_name ||
    profile?.name ||
    profile?.username ||
    (role === "admin" ? "System Administrator" : "University Scholar");

  const normalizedRole = (role || "").toLowerCase();

  // Role Badge Label
  const roleBadgeLabel =
    normalizedRole === "admin"
      ? "SYSTEM ADMIN"
      : normalizedRole === "teacher" || normalizedRole === "faculty"
      ? "FACULTY"
      : "STUDENT";

  // Subtitle Identification Line
  let idLine = "";
  let subMetaLine = "";

  if (normalizedRole === "admin") {
    idLine = "Admin ID: ADMIN";
    subMetaLine = "Campus Administration";
  } else if (normalizedRole === "teacher" || normalizedRole === "faculty") {
    idLine = `Emp ID: ${profile?.employee_id || profile?.username || "Not Assigned"}`;
    subMetaLine = `Department: ${profile?.department || "Not Assigned"}`;
  } else {
    // Student
    idLine = `Student ID: ${profile?.roll_number || profile?.student_id || "2525200"}`;
    const dept = profile?.department || "Department of Computer Sciences";
    const sem = profile?.semester || "Semester 3";
    subMetaLine = `Dept. of ${dept} • ${sem}`;
  }

  // Institutional records values
  const emailVal =
    profile?.email ||
    (normalizedRole === "admin"
      ? "admin@university.edu"
      : normalizedRole === "teacher"
      ? "e1234@dsvv.ac.in"
      : "abhishekbreeza@gmail.com");

  const phoneVal =
    profile?.phone ||
    (normalizedRole === "admin"
      ? "+91 90000 00001"
      : normalizedRole === "teacher"
      ? "Not Provided"
      : "7307909367");

  const deptVal =
    profile?.department ||
    (normalizedRole === "admin"
      ? "Administration"
      : normalizedRole === "teacher"
      ? "Not Assigned"
      : "Department of Computer Sciences");

  const fourthLabel = normalizedRole === "student" ? "Semester" : "Designation";
  const fourthValue =
    normalizedRole === "student"
      ? profile?.semester || "Semester 3"
      : normalizedRole === "admin"
      ? "System Administrator"
      : profile?.designation || "Faculty Member";

  const photoUri =
    profile?.profile_photo_base64 ||
    profile?.profile_picture ||
    profile?.profile_photo_url ||
    null;

  return (
    <View style={[styles.container, { backgroundColor: isDark ? "#060B13" : "#F8FAFC" }]}>
      {/* ── Top Header Navigation ── */}
      <View style={styles.topHeader}>
        <Pressable
          style={styles.backBtn}
          onPress={() => (go ? go("Dashboard") : null)}
        >
          <MaterialCommunityIcons
            name="arrow-left"
            size={22}
            color={isDark ? "#94A3B8" : "#475569"}
          />
        </Pressable>

        <View style={styles.titleCenter}>
          <Text style={[styles.mainTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
            USER PROFILE
          </Text>
          <Text style={[styles.subTitle, { color: isDark ? "#818CF8" : "#4F46E5" }]}>
            Dev Sanskriti Vishwavidyalaya
          </Text>
        </View>

        <Pressable
          style={styles.qrHeaderBtn}
          onPress={() => setShowQrModal(true)}
        >
          <MaterialCommunityIcons
            name="qrcode-scan"
            size={20}
            color={isDark ? "#818CF8" : "#4F46E5"}
          />
        </Pressable>
      </View>

      <ScrollView showsVerticalScrollIndicator={false} contentContainerStyle={styles.scrollContent}>
        {/* ── Hero Profile Card with Royal Blue Top ── */}
        <View style={[styles.heroCard, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}>
          <View style={styles.heroBlueBanner} />

          {/* Centered Avatar Frame with Green Check */}
          <View style={styles.avatarWrapper}>
            <View style={styles.avatarFrame}>
              {photoUri ? (
                <Image
                  source={{ uri: photoUri }}
                  style={styles.avatarImg}
                  resizeMode="cover"
                />
              ) : (
                <View
                  style={[
                    styles.avatarPlaceholder,
                    { backgroundColor: normalizedRole === "admin" ? "#F59E0B" : "#4F46E5" },
                  ]}
                >
                  <Text style={styles.avatarInitials}>
                    {displayName.charAt(0).toUpperCase()}
                  </Text>
                </View>
              )}
            </View>
            <View style={styles.greenCheckBadge}>
              <MaterialCommunityIcons name="check" size={13} color="#FFFFFF" />
            </View>
          </View>

          {/* User Name & Role Pill */}
          <View style={styles.nameRow}>
            <Text style={[styles.userNameText, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
              {displayName}
            </Text>
            <View style={styles.rolePill}>
              <Text style={styles.rolePillText}>{roleBadgeLabel}</Text>
            </View>
          </View>

          {/* ID & Academic Meta */}
          <Text style={styles.idLineText}>{idLine}</Text>
          <Text style={styles.subMetaLineText}>{subMetaLine}</Text>
        </View>

        {/* ── Admin Master Key Row (Only for Admin Role) ── */}
        {normalizedRole === "admin" && (
          <View style={[styles.securityKeysCard, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}>
            <View style={styles.securityIconBox}>
              <MaterialCommunityIcons name="tune" size={18} color="#4F46E5" />
            </View>
            <View style={{ flex: 1, paddingLeft: 10 }}>
              <Text style={[styles.securityTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
                Biometric Security Keys
              </Text>
              <Text style={styles.securitySub}>
                System Master Key Enrolled
              </Text>
            </View>
            <MaterialCommunityIcons name="chevron-right" size={20} color="#94A3B8" />
          </View>
        )}

        {/* ── Section: INSTITUTIONAL & CONTACT RECORDS ── */}
        <View style={styles.sectionHeaderRow}>
          <Text style={styles.sectionHeading}>INSTITUTIONAL & CONTACT RECORDS</Text>
          <View style={styles.erpBadge}>
            <MaterialCommunityIcons name="lock" size={11} color="#64748B" />
            <Text style={styles.erpBadgeText}>ERP Synced</Text>
          </View>
        </View>

        <View style={[styles.recordsCard, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}>
          {/* Email */}
          <View style={styles.recordRow}>
            <MaterialCommunityIcons name="email-outline" size={18} color="#64748B" />
            <Text style={styles.recordLabel}>University Email</Text>
            <Text style={[styles.recordValue, { color: isDark ? "#F8FAFC" : "#0F172A" }]} numberOfLines={1}>
              {emailVal}
            </Text>
            <MaterialCommunityIcons name="lock-outline" size={14} color="#94A3B8" />
          </View>

          <View style={styles.cardDivider} />

          {/* Mobile Phone */}
          <View style={styles.recordRow}>
            <MaterialCommunityIcons name="phone-outline" size={18} color="#64748B" />
            <Text style={styles.recordLabel}>Mobile Phone</Text>
            <Text style={[styles.recordValue, { color: isDark ? "#F8FAFC" : "#0F172A" }]} numberOfLines={1}>
              {phoneVal}
            </Text>
            <MaterialCommunityIcons name="lock-outline" size={14} color="#94A3B8" />
          </View>

          <View style={styles.cardDivider} />

          {/* Department */}
          <View style={styles.recordRow}>
            <MaterialCommunityIcons name="office-building" size={18} color="#64748B" />
            <Text style={styles.recordLabel}>Department</Text>
            <Text style={[styles.recordValue, { color: isDark ? "#F8FAFC" : "#0F172A" }]} numberOfLines={1}>
              {deptVal}
            </Text>
            <MaterialCommunityIcons name="lock-outline" size={14} color="#94A3B8" />
          </View>

          <View style={styles.cardDivider} />

          {/* Designation / Semester */}
          <View style={styles.recordRow}>
            <MaterialCommunityIcons
              name={normalizedRole === "student" ? "school-outline" : "briefcase-outline"}
              size={18}
              color="#64748B"
            />
            <Text style={styles.recordLabel}>{fourthLabel}</Text>
            <Text style={[styles.recordValue, { color: isDark ? "#F8FAFC" : "#0F172A" }]} numberOfLines={1}>
              {fourthValue}
            </Text>
            <MaterialCommunityIcons name="lock-outline" size={14} color="#94A3B8" />
          </View>
        </View>

        {/* ── Section: PRIVACY & APP CONTROLS ── */}
        <View style={styles.sectionHeaderRow}>
          <Text style={styles.sectionHeading}>PRIVACY & APP CONTROLS</Text>
        </View>

        <View style={[styles.recordsCard, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}>
          {/* Instant Scan Push Alerts */}
          <View style={styles.controlRow}>
            <View style={styles.controlIconBox}>
              <MaterialCommunityIcons name="bell-outline" size={18} color="#4F46E5" />
            </View>
            <View style={{ flex: 1, paddingLeft: 12 }}>
              <Text style={[styles.controlTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
                Instant Scan Push Alerts
              </Text>
              <Text style={styles.controlSub}>
                Get notified when your face marks attendance
              </Text>
            </View>
            <Switch
              value={pushAlerts}
              onValueChange={setPushAlerts}
              trackColor={{ false: "#CBD5E1", true: "#4F46E5" }}
              thumbColor="#FFFFFF"
            />
          </View>

          <View style={styles.cardDivider} />

          {/* Biometric Data Consent */}
          <View style={styles.controlRow}>
            <View style={styles.controlIconBox}>
              <MaterialCommunityIcons name="shield-check-outline" size={18} color="#4F46E5" />
            </View>
            <View style={{ flex: 1, paddingLeft: 12 }}>
              <Text style={[styles.controlTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
                Biometric Data Consent
              </Text>
              <Text style={styles.controlSub}>
                Allow campus AI edge camera processing
              </Text>
            </View>
            <Switch
              value={biometricConsent}
              onValueChange={setBiometricConsent}
              trackColor={{ false: "#CBD5E1", true: "#4F46E5" }}
              thumbColor="#FFFFFF"
            />
          </View>

          {/* Non-Admin Extras: Biometric Audit Log & Security Password */}
          {normalizedRole !== "admin" && (
            <>
              <View style={styles.cardDivider} />

              <Pressable style={styles.controlRow} onPress={loadAuditLogs}>
                <View style={styles.controlIconBox}>
                  <MaterialCommunityIcons name="history" size={18} color="#4F46E5" />
                </View>
                <View style={{ flex: 1, paddingLeft: 12 }}>
                  <Text style={[styles.controlTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
                    Biometric Audit Log
                  </Text>
                  <Text style={styles.controlSub}>
                    View recent facial verification timestamps
                  </Text>
                </View>
                <MaterialCommunityIcons name="chevron-right" size={20} color="#94A3B8" />
              </Pressable>

              <View style={styles.cardDivider} />

              <Pressable
                style={styles.controlRow}
                onPress={() => setShowPasswordModal(true)}
              >
                <View style={styles.controlIconBox}>
                  <MaterialCommunityIcons name="key-outline" size={18} color="#4F46E5" />
                </View>
                <View style={{ flex: 1, paddingLeft: 12 }}>
                  <Text style={[styles.controlTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
                    Security Password & PIN
                  </Text>
                  <Text style={styles.controlSub}>
                    Update account password or 4-digit PIN
                  </Text>
                </View>
                <MaterialCommunityIcons name="chevron-right" size={20} color="#94A3B8" />
              </Pressable>
            </>
          )}
        </View>

        {/* ── Sign Out Button ── */}
        <Pressable style={styles.signOutBtn} onPress={onLogout}>
          <MaterialCommunityIcons name="logout" size={18} color="#BE123C" />
          <Text style={styles.signOutBtnText}>Sign Out of University Account</Text>
        </Pressable>
      </ScrollView>

      {/* ── Digital Pass QR Modal ── */}
      <Modal visible={showQrModal} animationType="slide" transparent>
        <View style={styles.modalBackdrop}>
          <View style={[styles.modalCard, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}>
            <View style={styles.modalHeaderRow}>
              <Text style={[styles.modalHeading, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
                Official University ID Pass
              </Text>
              <Pressable onPress={() => setShowQrModal(false)}>
                <MaterialCommunityIcons name="close" size={22} color="#64748B" />
              </Pressable>
            </View>

            <DSVVIdCard
              name={displayName}
              role={role}
              photoUrl={photoUri}
              token={user?.token}
              fatherName={profile?.father_name || (normalizedRole === "admin" ? "System Administrator" : undefined)}
              course={profile?.program || profile?.course || profile?.department}
              rollNo={profile?.roll_number || profile?.student_id || profile?.username}
              enrollNo={profile?.enrollment_number || (normalizedRole === "admin" ? "DSVV/ADM/0001" : undefined)}
              dob={profile?.dob || "—"}
              validity={profile?.validity || (normalizedRole === "admin" ? "Institutional Active" : "2025 - 2027")}
              department={profile?.department}
              scale={0.92}
            />
          </View>
        </View>
      </Modal>

      {/* ── Biometric Audit Modal ── */}
      <Modal visible={showAuditModal} animationType="slide" transparent>
        <View style={styles.modalBackdrop}>
          <View style={[styles.modalCard, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}>
            <View style={styles.modalHeaderRow}>
              <Text style={[styles.modalHeading, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
                Biometric Audit Log
              </Text>
              <Pressable onPress={() => setShowAuditModal(false)}>
                <MaterialCommunityIcons name="close" size={22} color="#64748B" />
              </Pressable>
            </View>

            {loadingAudit ? (
              <ActivityIndicator size="large" color="#4F46E5" style={{ marginVertical: 30 }} />
            ) : auditLogs.length === 0 ? (
              <View style={{ padding: 20, alignItems: "center" }}>
                <MaterialCommunityIcons name="history" size={40} color="#94A3B8" />
                <Text style={{ color: "#64748B", marginTop: 8 }}>No facial verification logs found.</Text>
              </View>
            ) : (
              <ScrollView style={{ maxHeight: 350 }}>
                {auditLogs.map((log, i) => (
                  <View
                    key={log.id || i}
                    style={{
                      paddingVertical: 10,
                      borderBottomWidth: 1,
                      borderBottomColor: "#E2E8F0",
                      flexDirection: "row",
                      alignItems: "center",
                      justifyContent: "space-between",
                    }}
                  >
                    <View>
                      <Text style={{ fontWeight: "700", color: isDark ? "#F8FAFC" : "#0F172A" }}>
                        {log.session_title || log.title || "Class Attendance Verification"}
                      </Text>
                      <Text style={{ fontSize: 11, color: "#64748B" }}>
                        {log.timestamp || log.event_date || "Recent Session"}
                      </Text>
                    </View>
                    <View
                      style={{
                        paddingHorizontal: 8,
                        paddingVertical: 2,
                        borderRadius: 6,
                        backgroundColor: "#DCFCE7",
                      }}
                    >
                      <Text style={{ color: "#166534", fontSize: 11, fontWeight: "700" }}>
                        VERIFIED
                      </Text>
                    </View>
                  </View>
                ))}
              </ScrollView>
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
  },
  topHeader: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
    paddingHorizontal: 16,
    paddingTop: 8,
    paddingBottom: 12,
  },
  backBtn: {
    width: 36,
    height: 36,
    borderRadius: 18,
    alignItems: "center",
    justifyContent: "center",
  },
  titleCenter: {
    alignItems: "center",
  },
  mainTitle: {
    fontSize: 14,
    fontWeight: "900",
    letterSpacing: 0.8,
  },
  subTitle: {
    fontSize: 11,
    fontWeight: "700",
    marginTop: 1,
  },
  qrHeaderBtn: {
    width: 36,
    height: 36,
    borderRadius: 18,
    alignItems: "center",
    justifyContent: "center",
  },
  scrollContent: {
    paddingHorizontal: 16,
    paddingBottom: 80,
  },
  heroCard: {
    borderRadius: 20,
    overflow: "hidden",
    alignItems: "center",
    paddingBottom: 18,
    borderWidth: 1,
    borderColor: "#E2E8F0",
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 4 },
    shadowOpacity: 0.06,
    shadowRadius: 10,
    elevation: 3,
    marginBottom: 14,
  },
  heroBlueBanner: {
    height: 70,
    width: "100%",
    backgroundColor: "#4F46E5",
  },
  avatarWrapper: {
    marginTop: -42,
    position: "relative",
  },
  avatarFrame: {
    width: 82,
    height: 82,
    borderRadius: 22,
    overflow: "hidden",
    borderWidth: 3.5,
    borderColor: "#FFFFFF",
    backgroundColor: "#FFFFFF",
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 3 },
    shadowOpacity: 0.15,
    shadowRadius: 6,
    elevation: 4,
  },
  avatarImg: {
    width: "100%",
    height: "100%",
  },
  avatarPlaceholder: {
    width: "100%",
    height: "100%",
    alignItems: "center",
    justifyContent: "center",
  },
  avatarInitials: {
    fontSize: 32,
    fontWeight: "900",
    color: "#FFFFFF",
  },
  greenCheckBadge: {
    position: "absolute",
    bottom: -2,
    right: -2,
    width: 22,
    height: 22,
    borderRadius: 11,
    backgroundColor: "#10B981",
    alignItems: "center",
    justifyContent: "center",
    borderWidth: 2,
    borderColor: "#FFFFFF",
  },
  nameRow: {
    flexDirection: "row",
    alignItems: "center",
    gap: 8,
    marginTop: 10,
  },
  userNameText: {
    fontSize: 18,
    fontWeight: "800",
  },
  rolePill: {
    backgroundColor: "#EEF2FF",
    paddingHorizontal: 8,
    paddingVertical: 3,
    borderRadius: 6,
    borderWidth: 1,
    borderColor: "#C7D2FE",
  },
  rolePillText: {
    fontSize: 10,
    fontWeight: "800",
    color: "#4338CA",
    letterSpacing: 0.5,
  },
  idLineText: {
    fontSize: 12.5,
    color: "#64748B",
    marginTop: 4,
    fontWeight: "600",
  },
  subMetaLineText: {
    fontSize: 12,
    color: "#64748B",
    marginTop: 2,
  },
  securityKeysCard: {
    flexDirection: "row",
    alignItems: "center",
    padding: 14,
    borderRadius: 16,
    borderWidth: 1,
    borderColor: "#E2E8F0",
    marginBottom: 16,
  },
  securityIconBox: {
    width: 36,
    height: 36,
    borderRadius: 10,
    backgroundColor: "#EEF2FF",
    alignItems: "center",
    justifyContent: "center",
  },
  securityTitle: {
    fontSize: 13,
    fontWeight: "700",
  },
  securitySub: {
    fontSize: 11,
    color: "#10B981",
    marginTop: 1,
    fontWeight: "600",
  },
  sectionHeaderRow: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
    marginBottom: 8,
    marginTop: 6,
    paddingHorizontal: 2,
  },
  sectionHeading: {
    fontSize: 11,
    fontWeight: "800",
    color: "#64748B",
    letterSpacing: 0.6,
  },
  erpBadge: {
    flexDirection: "row",
    alignItems: "center",
    gap: 4,
  },
  erpBadgeText: {
    fontSize: 10.5,
    fontWeight: "600",
    color: "#64748B",
  },
  recordsCard: {
    borderRadius: 16,
    borderWidth: 1,
    borderColor: "#E2E8F0",
    paddingHorizontal: 14,
    paddingVertical: 4,
    marginBottom: 16,
  },
  recordRow: {
    flexDirection: "row",
    alignItems: "center",
    paddingVertical: 12,
  },
  recordLabel: {
    fontSize: 12.5,
    fontWeight: "600",
    color: "#64748B",
    marginLeft: 10,
    flex: 1,
  },
  recordValue: {
    fontSize: 12.5,
    fontWeight: "700",
    marginRight: 8,
    maxWidth: 150,
  },
  cardDivider: {
    height: 1,
    backgroundColor: "#F1F5F9",
    width: "100%",
  },
  controlRow: {
    flexDirection: "row",
    alignItems: "center",
    paddingVertical: 12,
  },
  controlIconBox: {
    width: 34,
    height: 34,
    borderRadius: 8,
    backgroundColor: "#EEF2FF",
    alignItems: "center",
    justifyContent: "center",
  },
  controlTitle: {
    fontSize: 13,
    fontWeight: "700",
  },
  controlSub: {
    fontSize: 11,
    color: "#64748B",
    marginTop: 1,
  },
  signOutBtn: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "center",
    gap: 8,
    backgroundColor: "#FFF1F2",
    borderRadius: 16,
    borderWidth: 1,
    borderColor: "#FECDD3",
    paddingVertical: 14,
    marginTop: 10,
    marginBottom: 20,
  },
  signOutBtnText: {
    color: "#BE123C",
    fontSize: 13,
    fontWeight: "800",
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
    maxWidth: 380,
    borderRadius: 20,
    padding: 16,
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 10 },
    shadowOpacity: 0.2,
    shadowRadius: 20,
    elevation: 8,
  },
  modalHeaderRow: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
    marginBottom: 12,
  },
  modalHeading: {
    fontSize: 15,
    fontWeight: "800",
  },
});

export default UnifiedRoleProfileView;
