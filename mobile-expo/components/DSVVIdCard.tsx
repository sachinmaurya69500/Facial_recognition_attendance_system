import React, { useState } from "react";
import {
  View,
  Text,
  Image,
  StyleSheet,
  Dimensions,
  Pressable,
} from "react-native";
import { MaterialCommunityIcons } from "@expo/vector-icons";

export interface DSVVIdCardField {
  label: string;
  value: string;
}

export interface DSVVIdCardProps {
  name?: string;
  role?: string;
  photoUrl?: string;
  token?: string;
  baseUrl?: string;
  fatherName?: string;
  course?: string;
  rollNo?: string;
  enrollNo?: string;
  dob?: string;
  validity?: string;
  department?: string;
  badgeTitle?: string;
  fields?: DSVVIdCardField[];
  showLanyard?: boolean;
  scale?: number;
  qrDataUri?: string;
  onFlip?: () => void;
}

const SCREEN_W = Dimensions.get("window").width;
const CARD_WIDTH = Math.min(SCREEN_W - 32, 350);

export function DSVVIdCard({
  name,
  role = "student",
  photoUrl,
  token,
  baseUrl = "",
  fatherName,
  course,
  rollNo,
  enrollNo,
  dob,
  validity,
  department,
  badgeTitle,
  fields,
  showLanyard = true,
  scale = 1,
  qrDataUri,
  onFlip,
}: DSVVIdCardProps) {
  const [photoError, setPhotoError] = useState(false);
  const [isFlipped, setIsFlipped] = useState(false);

  const normalizedRole = (role || "student").toLowerCase();

  // Resolve photo URL with token authorization if needed
  let resolvedPhotoUri: string | null = null;
  if (photoUrl && !photoError) {
    if (
      photoUrl.startsWith("http") ||
      photoUrl.startsWith("data:") ||
      photoUrl.startsWith("file:")
    ) {
      resolvedPhotoUri = photoUrl;
    } else {
      const cleanBase = baseUrl.replace(/\/+$/, "");
      const cleanPath = photoUrl.startsWith("/") ? photoUrl : `/${photoUrl}`;
      const sep = cleanPath.includes("?") ? "&" : "?";
      const tokenParam = token ? `token=${token}` : "";
      resolvedPhotoUri = `${cleanBase}${cleanPath}${tokenParam ? sep + tokenParam : ""}`;
    }
  }

  // Derive badge ribbon title
  let computedBadge = badgeTitle;
  if (!computedBadge) {
    if (normalizedRole === "teacher" || normalizedRole === "faculty") {
      computedBadge = "FACULTY IDENTITY CARD";
    } else if (
      normalizedRole === "visitor" ||
      normalizedRole === "others" ||
      normalizedRole === "other"
    ) {
      computedBadge = "VISITOR IDENTITY CARD";
    } else if (normalizedRole === "admin") {
      computedBadge = "OFFICIAL IDENTITY CARD";
    } else {
      computedBadge = "IDENTITY CARD";
    }
  }

  // Derive fields if not custom provided
  let computedFields: DSVVIdCardField[] = fields || [];
  if (!fields || fields.length === 0) {
    if (normalizedRole === "admin") {
      computedFields = [
        { label: "NAME", value: name || "System Administrator" },
        { label: "DESIGNATION", value: fatherName || "System Administrator" },
        {
          label: "DEPARTMENT",
          value: course || department || "Administration & IT Systems",
        },
        { label: "ADMIN ID", value: rollNo || "admin" },
        { label: "OFFICIAL NO", value: enrollNo || "DSVV/ADM/0001" },
        { label: "DOB / JOINED", value: dob || "—" },
        { label: "VALIDITY", value: validity || "Institutional Active" },
      ];
    } else if (
      normalizedRole === "visitor" ||
      normalizedRole === "others" ||
      normalizedRole === "other"
    ) {
      computedFields = [
        { label: "NAME", value: name || "—" },
        { label: "PURPOSE", value: fatherName || course || "Visitor Pass" },
        { label: "ID PROOF", value: department || "Verified Visitor" },
        { label: "VISITOR ID", value: rollNo || "—" },
        { label: "PASS NO", value: enrollNo || "—" },
        { label: "DATE", value: dob || "—" },
        { label: "VALIDITY", value: validity || "Authorized Pass" },
      ];
    } else if (normalizedRole === "teacher" || normalizedRole === "faculty") {
      computedFields = [
        { label: "NAME", value: name || "—" },
        {
          label: "DESIGNATION",
          value: fatherName || "Assistant Professor",
        },
        {
          label: "DEPARTMENT",
          value: course || department || "Dev Sanskriti Vishwavidyalaya",
        },
        { label: "FACULTY ID", value: rollNo || "—" },
        { label: "EMP NO", value: enrollNo || "—" },
        { label: "DOB / JOINED", value: dob || "—" },
        { label: "VALIDITY", value: validity || "Institutional Faculty" },
      ];
    } else {
      // Student
      computedFields = [
        { label: "NAME", value: name || "—" },
        { label: "FATHER'S NAME", value: fatherName || "—" },
        { label: "COURSE", value: course || department || "—" },
        { label: "ROLL NO", value: rollNo || "—" },
        { label: "ENROLL NO", value: enrollNo || rollNo || "—" },
        { label: "DOB", value: dob || "—" },
        { label: "VALIDITY", value: validity || "—" },
      ];
    }
  }

  const handleFlipPress = () => {
    if (onFlip) {
      onFlip();
    } else {
      setIsFlipped((prev) => !prev);
    }
  };

  return (
    <View style={[styles.outerWrapper, { transform: [{ scale }] }]}>
      {/* ── Lanyard Mount ── */}
      {showLanyard && (
        <View style={styles.lanyardTopBox}>
          <View style={styles.lanyardStrap} />
          <View style={styles.lanyardHoleCutout}>
            <View style={styles.lanyardHoleInner} />
          </View>
        </View>
      )}

      {/* ── Official DSVV Physical Card ── */}
      <View style={styles.cardContainer}>
        {/* Maroon Header Banner */}
        <View style={styles.headerBanner}>
          <View style={styles.headerLeftLogoBox}>
            <Image
              source={require("../assets/dsvv_official_logo.png")}
              style={styles.headerLogoImg}
              resizeMode="contain"
            />
          </View>
          <View style={styles.headerTitleBox}>
            <Text style={styles.headerHindiText}>देव संस्कृति विश्वविद्यालय</Text>
            <Text style={styles.headerEnglishText}>
              DEV SANSKRITI VISHWAVIDYALAYA
            </Text>
          </View>
        </View>

        {/* Gold Accent Divider */}
        <View style={styles.goldDivider} />

        {/* Maroon Ribbon Badge */}
        <View style={styles.ribbonWrapper}>
          <View style={styles.ribbonBadge}>
            <Text style={styles.ribbonText}>{computedBadge}</Text>
          </View>
        </View>

        {/* ── Card Body (Clean White, No Background Noise/Watermark) ── */}
        {!isFlipped ? (
          <View style={styles.cardBody}>
            <View style={styles.bodyContentRow}>
              {/* Left Column: Key-Value Field Rows */}
              <View style={styles.detailsColumn}>
                {computedFields.map((f, idx) => (
                  <View key={`${f.label}-${idx}`} style={styles.detailRow}>
                    <Text style={styles.detailLabel} numberOfLines={1}>
                      {f.label}
                    </Text>
                    <Text style={styles.detailColon}>:</Text>
                    <Text style={styles.detailValue} numberOfLines={2}>
                      {f.value}
                    </Text>
                  </View>
                ))}
              </View>

              {/* Right Column: User Photo & QR Pass Action */}
              <View style={styles.photoColumn}>
                <View style={styles.photoFrame}>
                  {resolvedPhotoUri ? (
                    <Image
                      source={{ uri: resolvedPhotoUri }}
                      style={styles.photoImg}
                      resizeMode="cover"
                      onError={() => setPhotoError(true)}
                    />
                  ) : (
                    <View style={styles.photoPlaceholder}>
                      <Text style={styles.photoInitials}>
                        {(name || "U").charAt(0).toUpperCase()}
                      </Text>
                      <Text style={styles.photoPlaceholderSub}>
                        {normalizedRole.toUpperCase()}
                      </Text>
                    </View>
                  )}
                </View>

                {qrDataUri && (
                  <Pressable
                    style={styles.qrFlipBadge}
                    onPress={handleFlipPress}
                  >
                    <MaterialCommunityIcons
                      name="qrcode-scan"
                      size={13}
                      color="#5B101E"
                    />
                    <Text style={styles.qrFlipBadgeText}>QR Pass</Text>
                  </Pressable>
                )}
              </View>
            </View>

            {/* University Motto with Gold Wings */}
            <View style={styles.mottoContainer}>
              <View style={styles.mottoWing} />
              <Text style={styles.mottoText}>ज्ञानं ब्रह्म</Text>
              <View style={styles.mottoWing} />
            </View>
          </View>
        ) : (
          /* Backside View with QR Code */
          <View style={styles.cardBodyBackside}>
            <Text style={styles.backsideTitle}>AUTHENTICATED PASS QR</Text>
            <Text style={styles.backsideSubtitle}>
              Scan at automated turnstiles & verified readers
            </Text>
            <View style={styles.backsideQrBox}>
              {qrDataUri ? (
                <Image
                  source={{ uri: qrDataUri }}
                  style={{ width: 140, height: 140 }}
                  resizeMode="contain"
                />
              ) : (
                <MaterialCommunityIcons
                  name="qrcode"
                  size={120}
                  color="#5B101E"
                />
              )}
            </View>
            <Pressable style={styles.flipBackBtn} onPress={handleFlipPress}>
              <MaterialCommunityIcons
                name="card-account-details-outline"
                size={14}
                color="#FFFFFF"
              />
              <Text style={styles.flipBackBtnText}>Tap to View Front</Text>
            </Pressable>
          </View>
        )}

        {/* Maroon Institutional Footer */}
        <View style={styles.footerBanner}>
          <Text style={styles.footerText}>
            DSVV | Shantikunj, Haridwar - 249411, Uttarakhand, INDIA | www.dsvv.ac.in
          </Text>
        </View>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  outerWrapper: {
    width: CARD_WIDTH,
    alignSelf: "center",
    alignItems: "center",
  },
  lanyardTopBox: {
    alignItems: "center",
    marginBottom: -8,
    zIndex: 20,
  },
  lanyardStrap: {
    width: 28,
    height: 16,
    backgroundColor: "#541B1F",
    borderTopLeftRadius: 4,
    borderTopRightRadius: 4,
  },
  lanyardHoleCutout: {
    width: 48,
    height: 12,
    backgroundColor: "#DED6C8",
    borderRadius: 6,
    borderWidth: 1.5,
    borderColor: "#B8AC97",
    alignItems: "center",
    justifyContent: "center",
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 1 },
    shadowOpacity: 0.15,
    shadowRadius: 2,
    elevation: 3,
  },
  lanyardHoleInner: {
    width: 24,
    height: 5,
    backgroundColor: "#2B1A13",
    borderRadius: 3,
  },
  cardContainer: {
    width: CARD_WIDTH,
    backgroundColor: "#FFFFFF",
    borderRadius: 14,
    overflow: "hidden",
    borderWidth: 1,
    borderColor: "#D8CDBC",
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 8 },
    shadowOpacity: 0.22,
    shadowRadius: 18,
    elevation: 10,
  },
  headerBanner: {
    backgroundColor: "#600E1C",
    flexDirection: "row",
    alignItems: "center",
    paddingHorizontal: 10,
    paddingVertical: 10,
  },
  headerLeftLogoBox: {
    width: 42,
    height: 38,
    marginRight: 6,
    alignItems: "center",
    justifyContent: "center",
  },
  headerLogoImg: {
    width: 40,
    height: 36,
  },
  headerTitleBox: {
    flex: 1,
    justifyContent: "center",
  },
  headerHindiText: {
    color: "#FDE047",
    fontSize: 13,
    fontWeight: "800",
    letterSpacing: 0.4,
  },
  headerEnglishText: {
    color: "#FFFFFF",
    fontSize: 9.5,
    fontWeight: "700",
    letterSpacing: 0.3,
    marginTop: 1,
  },
  goldDivider: {
    height: 2.5,
    backgroundColor: "#D4AF37",
    width: "100%",
  },
  ribbonWrapper: {
    alignItems: "center",
    marginTop: 6,
    marginBottom: 4,
  },
  ribbonBadge: {
    backgroundColor: "#540C18",
    paddingHorizontal: 22,
    paddingVertical: 3.5,
    borderRadius: 12,
    borderWidth: 1,
    borderColor: "#D4AF37",
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 1 },
    shadowOpacity: 0.2,
    shadowRadius: 2,
    elevation: 2,
  },
  ribbonText: {
    color: "#FFFFFF",
    fontSize: 10,
    fontWeight: "900",
    letterSpacing: 1.2,
  },
  // Clean card body — pure white, no noise, no watermark image
  cardBody: {
    backgroundColor: "#FFFFFF",
    paddingHorizontal: 12,
    paddingTop: 8,
    paddingBottom: 6,
  },
  bodyContentRow: {
    flexDirection: "row",
    justifyContent: "space-between",
  },
  detailsColumn: {
    flex: 1,
    paddingRight: 8,
    justifyContent: "flex-start",
  },
  detailRow: {
    flexDirection: "row",
    alignItems: "flex-start",
    marginBottom: 4,
    minHeight: 18,
  },
  detailLabel: {
    width: 86,
    fontSize: 9.2,
    fontWeight: "800",
    color: "#1E293B",
    letterSpacing: 0.1,
  },
  detailColon: {
    width: 10,
    fontSize: 9.2,
    fontWeight: "800",
    color: "#1E293B",
  },
  detailValue: {
    flex: 1,
    fontSize: 9.5,
    fontWeight: "700",
    color: "#0F172A",
    lineHeight: 13,
  },
  photoColumn: {
    width: 86,
    alignItems: "center",
    justifyContent: "flex-start",
  },
  photoFrame: {
    width: 84,
    height: 104,
    borderRadius: 8,
    overflow: "hidden",
    borderWidth: 1.5,
    borderColor: "#540C18",
    backgroundColor: "#FEF3C7",
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.15,
    shadowRadius: 3,
    elevation: 3,
  },
  photoImg: {
    width: "100%",
    height: "100%",
  },
  photoPlaceholder: {
    width: "100%",
    height: "100%",
    alignItems: "center",
    justifyContent: "center",
    backgroundColor: "#F59E0B",
  },
  photoInitials: {
    fontSize: 26,
    fontWeight: "900",
    color: "#FFFFFF",
  },
  photoPlaceholderSub: {
    fontSize: 8,
    fontWeight: "800",
    color: "rgba(255,255,255,0.9)",
    marginTop: 2,
    letterSpacing: 0.5,
  },
  qrFlipBadge: {
    flexDirection: "row",
    alignItems: "center",
    gap: 4,
    marginTop: 6,
    paddingHorizontal: 8,
    paddingVertical: 3,
    borderRadius: 8,
    backgroundColor: "#FEF3C7",
    borderWidth: 1,
    borderColor: "#D4AF37",
  },
  qrFlipBadgeText: {
    fontSize: 9.5,
    fontWeight: "800",
    color: "#540C18",
  },
  mottoContainer: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "center",
    marginTop: 8,
    marginBottom: 4,
    gap: 10,
  },
  mottoWing: {
    flex: 1,
    height: 1,
    backgroundColor: "#D4AF37",
  },
  mottoText: {
    color: "#540C18",
    fontSize: 12,
    fontWeight: "900",
    letterSpacing: 1.5,
  },
  cardBodyBackside: {
    backgroundColor: "#FFFFFF",
    padding: 16,
    alignItems: "center",
    justifyContent: "center",
  },
  backsideTitle: {
    fontSize: 11,
    fontWeight: "900",
    color: "#540C18",
    letterSpacing: 1,
  },
  backsideSubtitle: {
    fontSize: 9,
    color: "#64748B",
    marginTop: 2,
    marginBottom: 10,
    textAlign: "center",
  },
  backsideQrBox: {
    padding: 10,
    backgroundColor: "#F8FAFC",
    borderRadius: 10,
    borderWidth: 1,
    borderColor: "#CBD5E1",
    alignItems: "center",
    justifyContent: "center",
    marginBottom: 12,
  },
  flipBackBtn: {
    flexDirection: "row",
    alignItems: "center",
    gap: 6,
    backgroundColor: "#540C18",
    paddingHorizontal: 14,
    paddingVertical: 6,
    borderRadius: 8,
  },
  flipBackBtnText: {
    color: "#FFFFFF",
    fontSize: 10,
    fontWeight: "800",
  },
  footerBanner: {
    backgroundColor: "#600E1C",
    paddingVertical: 4.5,
    paddingHorizontal: 6,
    alignItems: "center",
    justifyContent: "center",
  },
  footerText: {
    color: "#FFFFFF",
    fontSize: 7.2,
    fontWeight: "600",
    letterSpacing: 0.1,
    textAlign: "center",
  },
});

export default DSVVIdCard;
