# CobaCare B12 — Android App (EN / தமிழ்)

Clean, **100% offline**, **ad-free** Android clinical dashboard for **Vitamin B12** reference designed for **nurses, nursing students, and medical staff in India** — in **English**, **தமிழ் (Tamil)**, and **Bilingual (EN + த)** mode.

## 📲 Download & Install on Android Phone (No Computer Needed)

1. Tap **[Download CobaCare-B12-v1.0.1.apk](https://raw.githubusercontent.com/kalaiarasan-art/cobacare-b12-android/main/apk/CobaCare-B12-v1.0.1.apk)** (or open the **Releases** page on the right).
2. Open the downloaded **`CobaCare-B12-v1.0.1.apk`** file on your Android phone.
3. If prompted, tap **Settings → Allow from this source**, then tap **Install**. *(If you already installed v1.0.0, uninstall it once first — v1.0.1 uses a persistent signing key so future updates install smoothly over it.)*
4. Launch **CobaCare B12** — works completely offline on Android 7.0 through Android 16.

## ✨ What's New in v1.0.1

- **Fixed Top & Bottom System Bar Overlap (Android 15/16 Edge-to-Edge):** Proper native `WindowInsets` padding keeps the status bar (`clock / 5G / battery`), notch/cutout, and bottom 3-button navigation bar (`◀ ○ ≡`) completely separated from the app header, bottom tab bar, and slide-up menu sheet so every button is 100% readable and tappable.
- **Crisp System Bar Icons:** Light mode uses crisp dark status/nav bar icons on solid white; dark mode switches to crisp light icons on dark navy.
- **Clean & Ad-Free UI:** Removed all placeholder sponsor banners and the Ad Revenue calculator screen so clinicians get a distraction-free medical tool. Ready to integrate Google AdMob or direct medical sponsors cleanly in a future release when partnerships are ready.

## 🩺 Core Clinical Modules

- **Home** — ICMR-NIN 2020 RDA, NICE NG239 ranges, CNNS 2019 adolescent stat, and 4 critical nursing safety rules.
- **Lab Check** — Total B12 (`pg/mL ↔ pmol/L`), Active B12 (HoloTC), MMA (renal confounder flag), Homocysteine, MCV, WHO Hb, N₂O warning, and **one-tap WhatsApp / Share SBAR handoff note**.
- **Triage & IM Safety** — Romberg, Babinski, vibration loss, anemia & drug risks + 8-step nurse IM injection safety checklist (`K⁺` watch, no IV bolus, no folic acid alone).
- **Diet & Food** — Daily B12 tracker vs **ICMR-NIN 2020 RDA** with English + Tamil food names (USDA FoodData Central; notes IFCT 2017 limitation, Paneer estimate, liver pregnancy warning, and ghee = `0 µg` myth).
- **Dosing Protocols** — Hydroxocobalamin IM (NICE/Medsafe), Cyanocobalamin IM (CIMS India/StatPearls), Oral options & recovery timeline.
- **Drug Alerts** — Highlights **Metformin + PPI**, H2 blockers, Nitrous Oxide, Folic Acid masking, Colchicine, and Neomycin.
- **Patient Sheet** — Native Android Print / Save-as-PDF handout in English, Tamil, or bilingual mode.

## 🏥 Privacy & Medical Disclaimer

- **100% Offline & Private:** Zero dangerous permissions (no camera, contacts, location, or network tracking). All entered lab values stay strictly on your device.
- **Educational Disclaimer:** Reference aid for qualified healthcare professionals and nursing education. Always verify with lab-specific reference intervals, institutional protocols, and physician prescriptions.

## 🛠 Rebuild APK (Developers)

Requires JDK 11+, Android SDK (`platforms/android-35` and `build-tools/35.0.0`):

```bash
python3 scripts/generate_icons.py
chmod +x build_apk.sh
./build_apk.sh
```
