#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
SDK="${ANDROID_HOME:-/opt/android-sdk}"
BT="$SDK/build-tools/35.0.0"
PLATFORM="$SDK/platforms/android-35/android.jar"
SRC="$ROOT/app/src/main"
BUILD="$ROOT/build"
OUT_DIR="$ROOT/apk"
KEYSTORE="$BUILD/cobacare-release.jks"
APK_UNSIGNED="$BUILD/app-unsigned.apk"
APK_ALIGNED="$BUILD/app-aligned.apk"
APK_FINAL="$OUT_DIR/CobaCare-B12-v1.0.0.apk"

rm -rf "$BUILD"
mkdir -p "$BUILD/res-compiled" "$BUILD/gen" "$BUILD/classes" "$BUILD/dex" "$OUT_DIR"

echo "1/6 Compiling Android resources (aapt2)..."
"$BT/aapt2" compile --dir "$SRC/res" -o "$BUILD/res-compiled/res.zip"

echo "2/6 Linking resources, manifest & offline assets (aapt2)..."
"$BT/aapt2" link \
  -o "$APK_UNSIGNED" \
  -I "$PLATFORM" \
  --manifest "$SRC/AndroidManifest.xml" \
  -A "$SRC/assets" \
  --java "$BUILD/gen" \
  --auto-add-overlay \
  "$BUILD/res-compiled/res.zip"

echo "3/6 Compiling Java sources (javac)..."
javac -source 8 -target 8 -bootclasspath "$PLATFORM" \
  -classpath "$PLATFORM" \
  -d "$BUILD/classes" \
  $(find "$SRC/java" "$BUILD/gen" -name '*.java')

echo "4/6 Converting bytecode to DEX (d8)..."
"$BT/d8" --release --min-api 24 --lib "$PLATFORM" \
  --output "$BUILD/dex" \
  $(find "$BUILD/classes" -name '*.class')

echo "5/6 Packaging classes.dex & aligning APK (zipalign)..."
cp "$BUILD/dex/classes.dex" "$BUILD/classes.dex"
(cd "$BUILD" && zip -qj "$APK_UNSIGNED" classes.dex)
"$BT/zipalign" -f -p 4 "$APK_UNSIGNED" "$APK_ALIGNED"

echo "6/6 Signing APK (v1 + v2 + v3) & verifying..."
KS_PASS="cobacare2027"
if [ -f "${KEYSTORE_PATH:-}" ]; then
  USE_KS="$KEYSTORE_PATH"
  USE_PASS="${KEYSTORE_PASS:-$KS_PASS}"
  USE_ALIAS="${KEY_ALIAS:-cobacare}"
else
  keytool -genkeypair -noprompt \
    -keystore "$KEYSTORE" \
    -alias cobacare \
    -keyalg RSA -keysize 2048 -validity 10000 \
    -storepass "$KS_PASS" -keypass "$KS_PASS" \
    -dname "CN=CobaCare B12, OU=Clinical Reference, O=CobaCare India, C=IN" >/dev/null 2>&1
  USE_KS="$KEYSTORE"
  USE_PASS="$KS_PASS"
  USE_ALIAS="cobacare"
fi

"$BT/apksigner" sign \
  --ks "$USE_KS" \
  --ks-pass "pass:$USE_PASS" \
  --ks-key-alias "$USE_ALIAS" \
  --key-pass "pass:$USE_PASS" \
  --v1-signing-enabled true \
  --v2-signing-enabled true \
  --v3-signing-enabled true \
  --out "$APK_FINAL" \
  "$APK_ALIGNED"

"$BT/apksigner" verify --print-certs "$APK_FINAL"
ls -lh "$APK_FINAL"
echo "SUCCESS: $APK_FINAL"
