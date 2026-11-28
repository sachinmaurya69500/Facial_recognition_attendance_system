import React, { useState, useEffect, useCallback, useMemo } from "react";
import {
  View,
  Text,
  StyleSheet,
  TextInput,
  ScrollView,
  Pressable,
  Image,
  ActivityIndicator,
  Modal,
  Alert,
} from "react-native";
import { MaterialCommunityIcons } from "@expo/vector-icons";
import { useAppTheme, http, API } from "../App";
import DSVVIdCard from "./DSVVIdCard";

interface VisitorsDirectoryProps {
  go: (s: string) => void;
}

export function AdminVisitorsDirectory({ go }: VisitorsDirectoryProps) {
  const { theme, isDark } = useAppTheme();
  const [visitors, setVisitors] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState("");
  const [filterTab, setFilterTab] = useState<"ALL" | "REGISTERED" | "APPROVED" | "CHECKED_IN">("ALL");
  const [selectedVisitor, setSelectedVisitor] = useState<any | null>(null);
  const [showPreRegModal, setShowPreRegModal] = useState(false);

  // Pre-registration form state
  const [preName, setPreName] = useState("");
  const [preEmail, setPreEmail] = useState("");
  const [prePhone, setPrePhone] = useState("");
  const [prePurpose, setPrePurpose] = useState("Academic Visit");
  const [savingPreReg, setSavingPreReg] = useState(false);

  const loadVisitors = useCallback(async () => {
    setLoading(true);
    try {
      const res = await http.get("/admin/visitors", {
        headers: { "Cache-Control": "no-cache" },
      });
      setVisitors(res.data?.visitors || []);
    } catch {
      setVisitors([]);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadVisitors();
  }, [loadVisitors]);

  const approvedCount = useMemo(
    () => visitors.filter((v) => (v.status || "APPROVED").toUpperCase() === "APPROVED").length,
    [visitors]
  );
  const registeredCount = useMemo(
    () => visitors.filter((v) => (v.status || "").toUpperCase() === "REGISTERED").length,
    [visitors]
  );
  const checkedInCount = useMemo(
    () => visitors.filter((v) => (v.status || "").toUpperCase() === "CHECKED_IN").length,
    [visitors]
  );

  const filteredVisitors = useMemo(() => {
    let list = visitors;
    if (filterTab === "REGISTERED") {
      list = list.filter((v) => (v.status || "").toUpperCase() === "REGISTERED");
    } else if (filterTab === "APPROVED") {
      list = list.filter((v) => (v.status || "APPROVED").toUpperCase() === "APPROVED");
    } else if (filterTab === "CHECKED_IN") {
      list = list.filter((v) => (v.status || "").toUpperCase() === "CHECKED_IN");
    }

    if (search.trim()) {
      const q = search.toLowerCase();
      list = list.filter(
        (v) =>
          (v.full_name || "").toLowerCase().includes(q) ||
          (v.visitor_id || "").toLowerCase().includes(q) ||
          (v.purpose_of_visit || "").toLowerCase().includes(q) ||
          (v.email || "").toLowerCase().includes(q)
      );
    }
    return list;
  }, [visitors, filterTab, search]);

  const handleCreatePreReg = async () => {
    if (!preName.trim() || !preEmail.trim()) {
      Alert.alert("Validation", "Please provide visitor name and email.");
      return;
    }
    setSavingPreReg(true);
    try {
      await http.post("/visitors/register", {
        full_name: preName.trim(),
        email: preEmail.trim(),
        phone: prePhone.trim() || "+91 90000 00000",
        purpose_of_visit: prePurpose,
        identification_type: "Government ID",
        identification_number: "DSVV-VIS-PASS",
        status: "APPROVED",
      });
      Alert.alert("Visitor Registered", "Pre-registration completed successfully.");
      setShowPreRegModal(false);
      setPreName("");
      setPreEmail("");
      setPrePhone("");
      loadVisitors();
    } catch (e: any) {
      Alert.alert("Registration Error", e?.response?.data?.detail || "Could not register visitor.");
    } finally {
      setSavingPreReg(false);
    }
  };

  const handleUpdateStatus = async (visitorId: string, newStatus: string) => {
    try {
      await http.patch(`/admin/visitors/${visitorId}/status`, {
        status: newStatus,
      });
      setVisitors((prev) =>
        prev.map((v) => (v.visitor_id === visitorId ? { ...v, status: newStatus } : v))
      );
      if (selectedVisitor?.visitor_id === visitorId) {
        setSelectedVisitor((prev: any) => ({ ...prev, status: newStatus }));
      }
      Alert.alert("Status Updated", `Visitor pass marked as ${newStatus}.`);
    } catch {
      Alert.alert("Update Error", "Could not update visitor status.");
    }
  };

  const formatVisitDate = (v: any) => {
    const raw = v.expected_check_in || v.registration_date || v.created_at;
    if (!raw) return "Nov 15 • 1:30 PM";
    try {
      const d = new Date(raw);
      if (isNaN(d.getTime())) return String(raw);
      const month = d.toLocaleDateString("en-US", { month: "short" });
      const day = d.getDate();
      const time = d.toLocaleTimeString("en-US", { hour: "numeric", minute: "2-digit" });
      return `${month} ${day} • ${time}`;
    } catch {
      return String(raw);
    }
  };

  return (
    <View style={[styles.container, { backgroundColor: isDark ? "#060B13" : "#F8FAFC" }]}>
      {/* ── Top Header ── */}
      <View style={styles.topHeader}>
        <View style={{ flex: 1 }}>
          <Text style={[styles.headerTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
            Visitors Directory
          </Text>
          <Text style={styles.headerSubtitle}>
            {visitors.length} registered campus visitors
          </Text>
        </View>

        <Pressable
          style={styles.preRegBtn}
          onPress={() => setShowPreRegModal(true)}
        >
          <MaterialCommunityIcons name="plus" size={16} color="#FFFFFF" />
          <Text style={styles.preRegBtnText}>PRE-REG</Text>
        </Pressable>
      </View>

      {/* ── Search Bar ── */}
      <View style={[styles.searchBar, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}>
        <MaterialCommunityIcons name="magnify" size={20} color="#94A3B8" />
        <TextInput
          style={[styles.searchInput, { color: isDark ? "#F8FAFC" : "#0F172A" }]}
          placeholder="Search by visitor name, ID, or purpose..."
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

      {/* ── Filter Chips ── */}
      <View style={styles.filterTabsRow}>
        <Pressable
          style={[
            styles.filterTabPill,
            filterTab === "ALL" && styles.filterTabPillActive,
          ]}
          onPress={() => setFilterTab("ALL")}
        >
          <Text
            style={[
              styles.filterTabText,
              filterTab === "ALL" && styles.filterTabTextActive,
            ]}
          >
            All Passes ({visitors.length})
          </Text>
        </Pressable>

        <Pressable
          style={[
            styles.filterTabPill,
            filterTab === "REGISTERED" && styles.filterTabPillActive,
          ]}
          onPress={() => setFilterTab("REGISTERED")}
        >
          <Text
            style={[
              styles.filterTabText,
              filterTab === "REGISTERED" && styles.filterTabTextActive,
            ]}
          >
            Registered ({registeredCount})
          </Text>
        </Pressable>

        <Pressable
          style={[
            styles.filterTabPill,
            filterTab === "APPROVED" && styles.filterTabPillActive,
          ]}
          onPress={() => setFilterTab("APPROVED")}
        >
          <Text
            style={[
              styles.filterTabText,
              filterTab === "APPROVED" && styles.filterTabTextActive,
            ]}
          >
            Approved ({approvedCount})
          </Text>
        </Pressable>

        <Pressable
          style={[
            styles.filterTabPill,
            filterTab === "CHECKED_IN" && styles.filterTabPillActive,
          ]}
          onPress={() => setFilterTab("CHECKED_IN")}
        >
          <Text
            style={[
              styles.filterTabText,
              filterTab === "CHECKED_IN" && styles.filterTabTextActive,
            ]}
          >
            Checked In ({checkedInCount})
          </Text>
        </Pressable>
      </View>

      {/* ── Visitors Cards List ── */}
      {loading ? (
        <ActivityIndicator size="large" color="#2563EB" style={{ marginTop: 40 }} />
      ) : filteredVisitors.length === 0 ? (
        <View style={styles.emptyState}>
          <MaterialCommunityIcons name="badge-account-outline" size={48} color="#94A3B8" />
          <Text style={[styles.emptyTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
            No Visitors Found
          </Text>
          <Text style={styles.emptyDesc}>
            No campus visitors matching your search or active filter.
          </Text>
        </View>
      ) : (
        <View style={styles.listContent}>
          {filteredVisitors.map((v, idx) => {
            const photoSrc = v.photo_base64 || v.photo_url || v.profile_photo_thumbnail;
            const statusUpper = (v.status || "APPROVED").toUpperCase();
            const isApproved = statusUpper === "APPROVED";
            const isCheckedIn = statusUpper === "CHECKED_IN";

            const statusBg = isApproved ? "#DCFCE7" : isCheckedIn ? "#E0F2FE" : "#FEF3C7";
            const statusColor = isApproved ? "#166534" : isCheckedIn ? "#0284C7" : "#B45309";

            return (
              <Pressable
                key={v.id || v.visitor_id || idx}
                style={[styles.visitorCard, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}
                onPress={() => setSelectedVisitor(v)}
              >
                {/* Upper Row: Photo + Name/Pass + Status Badge */}
                <View style={styles.cardTopRow}>
                  <View style={[styles.avatarCircle, { borderColor: "#10B981", borderWidth: 1.5 }]}>
                    {photoSrc ? (
                      <Image
                        source={{
                          uri: photoSrc.startsWith("http") || photoSrc.startsWith("data:")
                            ? photoSrc
                            : `${API}${photoSrc}`,
                        }}
                        style={styles.avatarImg}
                        resizeMode="cover"
                      />
                    ) : (
                      <View style={styles.avatarInitial}>
                        <Text style={styles.avatarInitialText}>
                          {(v.full_name || "V").charAt(0).toUpperCase()}
                        </Text>
                      </View>
                    )}
                  </View>

                  <View style={{ flex: 1, paddingHorizontal: 12 }}>
                    <Text style={[styles.visitorName, { color: isDark ? "#F8FAFC" : "#0F172A" }]} numberOfLines={1}>
                      {v.full_name || "Campus Visitor"}
                    </Text>
                    <View style={styles.passIdRow}>
                      <MaterialCommunityIcons name="card-account-details-outline" size={13} color="#2563EB" />
                      <Text style={styles.passIdText}>
                        Pass #{v.visitor_id || `VIS-20261115-${String(idx).padStart(4, "0")}`}
                      </Text>
                    </View>
                  </View>

                  <View style={[styles.statusBadge, { backgroundColor: statusBg }]}>
                    <Text style={[styles.statusBadgeText, { color: statusColor }]}>{statusUpper}</Text>
                  </View>
                </View>

                {/* Bottom Row: Purpose Pill + Date/Time + Chevron */}
                <View style={styles.cardBottomRow}>
                  <View style={styles.purposePill}>
                    <MaterialCommunityIcons name="briefcase-outline" size={13} color="#64748B" />
                    <Text style={styles.purposeText} numberOfLines={1}>
                      {v.purpose_of_visit || "Academic Visit"}
                    </Text>
                  </View>

                  <View style={styles.dateTimeRow}>
                    <MaterialCommunityIcons name="clock-outline" size={13} color="#64748B" />
                    <Text style={styles.dateTimeText}>{formatVisitDate(v)}</Text>
                  </View>

                  <MaterialCommunityIcons name="chevron-right" size={18} color="#94A3B8" />
                </View>
              </Pressable>
            );
          })}
        </View>
      )}

      {/* ── Visitor Pass Inspection & Actions Modal ── */}
      <Modal visible={!!selectedVisitor} animationType="slide" transparent onRequestClose={() => setSelectedVisitor(null)}>
        <View style={styles.modalBackdrop}>
          <View style={[styles.modalCard, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}>
            <View style={styles.modalHeader}>
              <View style={{ flex: 1 }}>
                <Text style={[styles.modalTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
                  {selectedVisitor?.full_name || "Visitor"} • Pass Details
                </Text>
                <Text style={{ fontSize: 11.5, color: "#2563EB", fontWeight: "700" }}>
                  Pass #{selectedVisitor?.visitor_id}
                </Text>
              </View>
              <Pressable onPress={() => setSelectedVisitor(null)}>
                <MaterialCommunityIcons name="close" size={22} color="#64748B" />
              </Pressable>
            </View>

            {selectedVisitor && (
              <ScrollView showsVerticalScrollIndicator={false}>
                {/* Status Update Options */}
                <Text style={{ fontSize: 11.5, fontWeight: "800", color: "#64748B", letterSpacing: 0.5, marginBottom: 8 }}>
                  PASS STATUS ACTIONS
                </Text>
                <View style={{ flexDirection: "row", gap: 8, marginBottom: 16 }}>
                  <Pressable
                    style={[
                      styles.statusActionBtn,
                      {
                        backgroundColor: (selectedVisitor.status || "APPROVED").toUpperCase() === "APPROVED" ? "#166534" : "#DCFCE7",
                        borderColor: "#86EFAC",
                      },
                    ]}
                    onPress={() => handleUpdateStatus(selectedVisitor.visitor_id, "APPROVED")}
                  >
                    <MaterialCommunityIcons
                      name="check-circle-outline"
                      size={15}
                      color={(selectedVisitor.status || "APPROVED").toUpperCase() === "APPROVED" ? "#FFFFFF" : "#166534"}
                    />
                    <Text
                      style={{
                        color: (selectedVisitor.status || "APPROVED").toUpperCase() === "APPROVED" ? "#FFFFFF" : "#166534",
                        fontWeight: "800",
                        fontSize: 11.5,
                      }}
                    >
                      APPROVE
                    </Text>
                  </Pressable>

                  <Pressable
                    style={[
                      styles.statusActionBtn,
                      {
                        backgroundColor: (selectedVisitor.status || "").toUpperCase() === "CHECKED_IN" ? "#0284C7" : "#E0F2FE",
                        borderColor: "#7DD3FC",
                      },
                    ]}
                    onPress={() => handleUpdateStatus(selectedVisitor.visitor_id, "CHECKED_IN")}
                  >
                    <MaterialCommunityIcons
                      name="login"
                      size={15}
                      color={(selectedVisitor.status || "").toUpperCase() === "CHECKED_IN" ? "#FFFFFF" : "#0284C7"}
                    />
                    <Text
                      style={{
                        color: (selectedVisitor.status || "").toUpperCase() === "CHECKED_IN" ? "#FFFFFF" : "#0284C7",
                        fontWeight: "800",
                        fontSize: 11.5,
                      }}
                    >
                      CHECK IN
                    </Text>
                  </Pressable>

                  <Pressable
                    style={[
                      styles.statusActionBtn,
                      {
                        backgroundColor: (selectedVisitor.status || "").toUpperCase() === "CANCELLED" ? "#991B1B" : "#FEE2E2",
                        borderColor: "#FCA5A5",
                      },
                    ]}
                    onPress={() => handleUpdateStatus(selectedVisitor.visitor_id, "CANCELLED")}
                  >
                    <MaterialCommunityIcons
                      name="close-circle-outline"
                      size={15}
                      color={(selectedVisitor.status || "").toUpperCase() === "CANCELLED" ? "#FFFFFF" : "#991B1B"}
                    />
                    <Text
                      style={{
                        color: (selectedVisitor.status || "").toUpperCase() === "CANCELLED" ? "#FFFFFF" : "#991B1B",
                        fontWeight: "800",
                        fontSize: 11.5,
                      }}
                    >
                      CANCEL
                    </Text>
                  </Pressable>
                </View>

                {/* Details Breakdown */}
                <View
                  style={{
                    backgroundColor: isDark ? "#1E293B" : "#F8FAFC",
                    borderRadius: 12,
                    padding: 14,
                    borderWidth: 1,
                    borderColor: isDark ? "rgba(255,255,255,0.06)" : "#E2E8F0",
                    marginBottom: 14,
                  }}
                >
                  <View style={{ flexDirection: "row", justifyContent: "space-between", marginBottom: 8 }}>
                    <Text style={{ fontSize: 12, color: "#64748B", fontWeight: "700" }}>Purpose</Text>
                    <Text style={{ fontSize: 12, fontWeight: "800", color: isDark ? "#F8FAFC" : "#0F172A" }}>
                      {selectedVisitor.purpose_of_visit || "Academic Visit"}
                    </Text>
                  </View>
                  <View style={{ flexDirection: "row", justifyContent: "space-between", marginBottom: 8 }}>
                    <Text style={{ fontSize: 12, color: "#64748B", fontWeight: "700" }}>Email</Text>
                    <Text style={{ fontSize: 12, fontWeight: "600", color: isDark ? "#F8FAFC" : "#0F172A" }}>
                      {selectedVisitor.email || "—"}
                    </Text>
                  </View>
                  <View style={{ flexDirection: "row", justifyContent: "space-between", marginBottom: 8 }}>
                    <Text style={{ fontSize: 12, color: "#64748B", fontWeight: "700" }}>Phone</Text>
                    <Text style={{ fontSize: 12, fontWeight: "600", color: isDark ? "#F8FAFC" : "#0F172A" }}>
                      {selectedVisitor.phone || "—"}
                    </Text>
                  </View>
                  <View style={{ flexDirection: "row", justifyContent: "space-between", marginBottom: 8 }}>
                    <Text style={{ fontSize: 12, color: "#64748B", fontWeight: "700" }}>Visit Time</Text>
                    <Text style={{ fontSize: 12, fontWeight: "700", color: "#2563EB" }}>
                      {formatVisitDate(selectedVisitor)}
                    </Text>
                  </View>
                  <View style={{ flexDirection: "row", justifyContent: "space-between" }}>
                    <Text style={{ fontSize: 12, color: "#64748B", fontWeight: "700" }}>ID Verification</Text>
                    <Text style={{ fontSize: 12, fontWeight: "600", color: isDark ? "#F8FAFC" : "#0F172A" }}>
                      {selectedVisitor.identification_type || "Government ID"}
                    </Text>
                  </View>
                </View>

                {/* DSVV Official Identity Card Preview */}
                <DSVVIdCard
                  name={selectedVisitor.full_name}
                  role="others"
                  photoUrl={selectedVisitor.photo_base64 || selectedVisitor.photo_url || selectedVisitor.profile_photo_thumbnail}
                  fatherName={selectedVisitor.purpose_of_visit || "Academic Visit"}
                  course={selectedVisitor.identification_type || "Verified Visitor"}
                  rollNo={selectedVisitor.visitor_id}
                  enrollNo={selectedVisitor.visitor_id}
                  dob={formatVisitDate(selectedVisitor)}
                  validity="Authorized Pass"
                  department={selectedVisitor.purpose_of_visit || "Academic Visit"}
                  badgeTitle="VISITOR IDENTITY CARD"
                  scale={0.92}
                />
              </ScrollView>
            )}
          </View>
        </View>
      </Modal>

      {/* ── Pre-Registration Modal ── */}
      <Modal visible={showPreRegModal} animationType="slide" transparent>
        <View style={styles.modalBackdrop}>
          <View style={[styles.modalCard, { backgroundColor: isDark ? "#111827" : "#FFFFFF" }]}>
            <View style={styles.modalHeader}>
              <Text style={[styles.modalTitle, { color: isDark ? "#F8FAFC" : "#0F172A" }]}>
                Pre-Register Campus Visitor
              </Text>
              <Pressable onPress={() => setShowPreRegModal(false)}>
                <MaterialCommunityIcons name="close" size={22} color="#64748B" />
              </Pressable>
            </View>

            <ScrollView>
              <Text style={styles.fieldLabel}>Full Name *</Text>
              <TextInput
                style={[styles.formInput, { color: isDark ? "#F8FAFC" : "#0F172A" }]}
                placeholder="e.g. Dr. Rajesh Sharma"
                placeholderTextColor="#94A3B8"
                value={preName}
                onChangeText={setPreName}
              />

              <Text style={styles.fieldLabel}>Email Address *</Text>
              <TextInput
                style={[styles.formInput, { color: isDark ? "#F8FAFC" : "#0F172A" }]}
                placeholder="visitor@example.com"
                placeholderTextColor="#94A3B8"
                keyboardType="email-address"
                autoCapitalize="none"
                value={preEmail}
                onChangeText={setPreEmail}
              />

              <Text style={styles.fieldLabel}>Phone / Mobile Number</Text>
              <TextInput
                style={[styles.formInput, { color: isDark ? "#F8FAFC" : "#0F172A" }]}
                placeholder="+91 98765 43210"
                placeholderTextColor="#94A3B8"
                keyboardType="phone-pad"
                value={prePhone}
                onChangeText={setPrePhone}
              />

              <Text style={styles.fieldLabel}>Purpose of Visit</Text>
              <TextInput
                style={[styles.formInput, { color: isDark ? "#F8FAFC" : "#0F172A" }]}
                placeholder="e.g. Academic Visit / Interview"
                placeholderTextColor="#94A3B8"
                value={prePurpose}
                onChangeText={setPrePurpose}
              />

              <Pressable
                style={styles.submitBtn}
                onPress={handleCreatePreReg}
                disabled={savingPreReg}
              >
                {savingPreReg ? (
                  <ActivityIndicator size="small" color="#FFFFFF" />
                ) : (
                  <>
                    <MaterialCommunityIcons name="check" size={18} color="#FFFFFF" />
                    <Text style={styles.submitBtnText}>Issue Authorized Gate Pass</Text>
                  </>
                )}
              </Pressable>
            </ScrollView>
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
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "space-between",
    marginBottom: 12,
  },
  headerTitle: {
    fontSize: 22,
    fontWeight: "900",
  },
  headerSubtitle: {
    fontSize: 12,
    color: "#64748B",
    marginTop: 2,
  },
  preRegBtn: {
    flexDirection: "row",
    alignItems: "center",
    gap: 4,
    backgroundColor: "#2563EB",
    paddingHorizontal: 14,
    paddingVertical: 7,
    borderRadius: 8,
    shadowColor: "#2563EB",
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.25,
    shadowRadius: 4,
    elevation: 3,
  },
  preRegBtnText: {
    color: "#FFFFFF",
    fontSize: 12,
    fontWeight: "800",
    letterSpacing: 0.5,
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
    backgroundColor: "#2563EB",
    borderColor: "#2563EB",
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
  visitorCard: {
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
  cardTopRow: {
    flexDirection: "row",
    alignItems: "center",
  },
  avatarCircle: {
    width: 44,
    height: 44,
    borderRadius: 22,
    overflow: "hidden",
    backgroundColor: "#E2E8F0",
    alignItems: "center",
    justifyContent: "center",
  },
  avatarImg: {
    width: "100%",
    height: "100%",
  },
  avatarInitial: {
    width: "100%",
    height: "100%",
    backgroundColor: "#3B82F6",
    alignItems: "center",
    justifyContent: "center",
  },
  avatarInitialText: {
    fontSize: 20,
    fontWeight: "900",
    color: "#FFFFFF",
  },
  visitorName: {
    fontSize: 15,
    fontWeight: "800",
  },
  passIdRow: {
    flexDirection: "row",
    alignItems: "center",
    gap: 4,
    marginTop: 2,
  },
  passIdText: {
    fontSize: 11.5,
    fontWeight: "700",
    color: "#2563EB",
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
  cardBottomRow: {
    flexDirection: "row",
    alignItems: "center",
    marginTop: 12,
    paddingTop: 10,
    borderTopWidth: 1,
    borderTopColor: "#F1F5F9",
  },
  purposePill: {
    flexDirection: "row",
    alignItems: "center",
    gap: 5,
    paddingHorizontal: 8,
    paddingVertical: 3.5,
    borderRadius: 6,
    backgroundColor: "#F1F5F9",
  },
  purposeText: {
    fontSize: 11.5,
    fontWeight: "600",
    color: "#475569",
    maxWidth: 100,
  },
  dateTimeRow: {
    flex: 1,
    flexDirection: "row",
    alignItems: "center",
    gap: 5,
    paddingLeft: 10,
  },
  dateTimeText: {
    fontSize: 11.5,
    color: "#64748B",
    fontWeight: "600",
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
    maxHeight: "85%",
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
  statusActionBtn: {
    flex: 1,
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "center",
    gap: 4,
    paddingVertical: 8,
    borderRadius: 8,
    borderWidth: 1,
  },
  fieldLabel: {
    fontSize: 12,
    fontWeight: "700",
    color: "#64748B",
    marginTop: 10,
    marginBottom: 4,
  },
  formInput: {
    borderRadius: 10,
    paddingHorizontal: 12,
    paddingVertical: 9,
    borderWidth: 1,
    borderColor: "#E2E8F0",
    fontSize: 13,
  },
  submitBtn: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "center",
    gap: 6,
    backgroundColor: "#2563EB",
    paddingVertical: 12,
    borderRadius: 10,
    marginTop: 18,
    marginBottom: 10,
  },
  submitBtnText: {
    color: "#FFFFFF",
    fontSize: 13,
    fontWeight: "800",
  },
});

export default AdminVisitorsDirectory;
