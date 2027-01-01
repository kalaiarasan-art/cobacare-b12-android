# CobaCare B12 — Android App (EN / தமிழ்)

Clean, **100% offline** Android clinical dashboard for **Vitamin B12** reference designed for **nurses, nursing students, and medical staff in India** — in **English**, **தமிழ் (Tamil)**, and **Bilingual (EN + த)** mode.

## 📲 Download & Install on Android Phone (No Computer Needed)

1. Open the **Releases** section on the right (or tap `apk/CobaCare-B12-v1.0.0.apk` → **Download**).
2. Download **`CobaCare-B12-v1.0.0.apk`**.
3. Open the downloaded file on your Android phone.
4. If prompted, tap **Settings → Allow from this source**, then tap **Install**.
5. Launch **CobaCare B12** — works completely offline (Android 7.0+ through Android 16).

## ✨ Key Features

- **Ultra-Clean Mobile UI** — Bottom navigation bar (`Home`, `Lab`, `Triage`, `Diet`, `More`), dark mode, large touch targets, and instant `EN` | `த` | `EN+த` switching.
- **Lab Interpreter & Unit Converter** — Total B12 (`pg/mL ↔ pmol/L`), Active B12 (HoloTC), MMA (renal confounder flag), Homocysteine, MCV, WHO Hb, N₂O exposure warning, and **one-tap WhatsApp / Share SBAR handoff note**.
- **Neuro & SCD Triage + IM Safety Checklist** — Romberg, Babinski, vibration loss, anemia & drug risks, plus an 8-step nurse IM injection safety checklist (`K⁺` watch, no IV bolus, no folic acid alone).
- **Dosing Protocols & Recovery Timeline** — Hydroxocobalamin IM (NICE/Medsafe), Cyanocobalamin IM (CIMS India/StatPearls), and Oral options.
- **Drug Interactions** — Highlights **Metformin + PPI**, H2 blockers, Nitrous Oxide, Folic Acid masking, Colchicine, and Neomycin.
- **Indian & Tamil Diet Planner** — Daily B12 tracker vs **ICMR-NIN 2020 RDA** with English + Tamil food names (USDA FoodData Central; notes IFCT 2017 limitation, Paneer estimate, liver pregnancy warning, and ghee = `0 µg` myth).
- **Printable Patient Handout** — Native Android Print / Save-as-PDF sheet in English, Tamil, or bilingual mode.
- **Medical Ad Revenue Hub (`₹ INR`)** — Toggleable ethical `SPONSORED` ad slots + INR revenue calculator for diagnostic lab & CME sponsors.

## 🏥 Medical & Privacy Note

- **100% Offline & Private:** Requires **zero** dangerous permissions (no camera, contacts, location, or network tracking). All entered lab values stay strictly on your device.
- **Educational Disclaimer:** Designed as a clinical reference aid for qualified healthcare professionals and nursing education. Always verify with lab-specific reference intervals, institutional protocols, and physician prescriptions.

## 🛠 Rebuild APK (Developers)

Requires JDK 11+, Android SDK (`platforms/android-35` and `build-tools/35.0.0`):

```bash
python3 scripts/generate_icons.py
chmod +x build_apk.sh
./build_apk.sh
```
