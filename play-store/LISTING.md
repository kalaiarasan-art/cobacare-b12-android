# Google Play Store Submission Kit — CobaCare B12

Ready-to-paste copy, exact Play Console declaration answers, graphic checklist, and mobile-friendly upload instructions for **`in.cobacare.b12clinical` (v1.0.1)**.

---

## 1. Store Listing Text (Copy & Paste)

- **App Name (max 30 chars):** `CobaCare B12: Clinical Guide` *(28 chars)*
- **Short Description (max 80 chars):** `Offline bilingual (EN/தமிழ்) Vitamin B12 reference for nurses & clinicians.` *(75 chars)*
- **Category:** `Medical`
- **Tags:** `Medical`, `Health & Fitness`, `Education`, `Nursing`
- **Default Language:** `English (India)` (add Tamil localization anytime!)
- **Free or Paid:** `Free` · **Contains Ads:** `No` *(update this before ever adding AdMob!)*

### Full Description
```text
CobaCare B12 is a clean, 100% offline, bilingual (English & தமிழ்) Vitamin B12 clinical reference designed for nurses, nursing students, OPD staff, and healthcare professionals in India.

Built for fast bedside clarity with zero clutter and zero ads, CobaCare B12 helps clinicians verify reference ranges, screen neurological red flags, review safe intramuscular administration steps, and counsel patients in English or Tamil.

KEY CLINICAL MODULES
• Lab Interpreter & Unit Converter — Total serum B12 (pg/mL ↔ pmol/L), Active B12 (HoloTC), MMA (with renal impairment note), Homocysteine, MCV, WHO hemoglobin thresholds, Nitrous Oxide (N₂O) exposure alert, and one-tap SBAR handoff sharing.
• Neuro & SCD Triage — Bedside checklist for Romberg, Babinski, vibration/proprioception loss, peripheral neuropathy, hematological symptoms, and risk factors.
• IM Safety Checklist — 8-step nurse safety tracker covering baseline labs, allergy/adrenaline readiness, deep IM route check (never IV bolus), avoiding folic acid monotherapy, and Serum K⁺ monitoring in severe anemia.
• Dosing Protocols & Recovery Timeline — Reference schedules for IM Hydroxocobalamin (NICE/Medsafe), IM Cyanocobalamin (CIMS India/StatPearls), and oral maintenance options.
• Drug Interactions — Searchable alerts highlighting Metformin + PPI co-prescription, H2 blockers, Nitrous Oxide, Folic Acid masking, Colchicine, and Neomycin.
• Indian & Tamil Diet Planner — Daily B12 calculator against ICMR-NIN 2020 RDA with English & Tamil food names (USDA FoodData Central referenced; notes IFCT 2017 limitation, Paneer estimate, liver pregnancy warning, and ghee = 0 µg myth).
• Printable Patient Handout — Clean counseling sheet in English, Tamil, or bilingual mode using Android's native Print / Save-as-PDF.

DESIGNED FOR INDIA & PRIVACY-FIRST
• Instant language switch: EN | த | EN+த
• Light & Dark (ward night shift) modes
• 100% offline — works in wards with zero mobile signal
• Zero accounts, zero tracking, zero dangerous permissions

CLINICAL SOURCES
ICMR-NIN (2020 & DGI 2024), CNNS 2019, NICE NG239 (2024), StatPearls (NIH/NCBI), CIMS/MIMS India, Medsafe, and USDA FoodData Central.

MEDICAL DISCLAIMER
CobaCare B12 is an educational reference and bedside aid for qualified healthcare professionals and students. It is not a certified medical device and does not replace individualized physician judgment, hospital protocols, or laboratory-specific reference intervals.
```

---

## 2. Graphics Checklist (Included in `play-store/`)

- ✅ **App Icon (`512×512 PNG`, 32-bit):** `play-store/icon-512.png`
- ✅ **Feature Graphic (`1024×500 PNG`):** `play-store/feature-graphic-1024x500.png`
- 📸 **Phone Screenshots (minimum 2, recommended 4–6):** Open CobaCare B12 on your Android phone and take clean screenshots of:
  1. `Home` screen (Light mode)
  2. `Lab Check` with `Sample` loaded
  3. `Triage` checklist (with Romberg ticked → `HIGH ALERT`)
  4. `Diet` planner (with milk/egg added)
  5. `Home` or `Patient Sheet` in **தமிழ் (`த`)** mode
  6. `Home` in **Dark Mode**

---

## 3. Exact Google Play Console Declarations

- **Privacy Policy URL:** Paste your live Cloud Run URL: `https://<YOUR-LIVE-DOMAIN>/privacy`
- **App Access:** `All functionality is available without special access` (no login wall!)
- **Ads:** `No, my app does not contain ads`
- **Content Rating (IARC):** Category = `Reference, News, or Educational` → answer **No** to violence, gambling, user interaction, location sharing, digital purchases. (Result: `Everyone / Rated for 3+`)
- **Target Audience:** `18 and over` (healthcare professionals & nursing students)
- **Data Safety Form:**
  - *Does your app collect or share any of the required user data types?* → **`No`**
- **Health Apps Declaration (Google Play Health Content & Services):**
  - Check **`Healthcare Services and Management`** → **`Clinical Decision Support` / `Medical Reference and Education`**
  - Confirm the app includes an explicit medical disclaimer and does NOT diagnose/prescribe autonomously.
- **Financial Features / Government App / News App:** `No`

---

## 4. Publishing Steps (Doable on Your Phone in Chrome!)

1. **Create a Google Play Console Account:** Go to `play.google.com/console` (\$25 one-time fee via Debit/Credit card or international-enabled UPI/RuPay/Visa/Mastercard). Complete identity verification.
2. **Create App:** Tap **Create app** → Name: `CobaCare B12: Clinical Guide` → Language: `English (India)` → App → Free → Accept declarations.
3. **Upload Store Listing & Assets:** Paste the text above, upload `play-store/icon-512.png`, `play-store/feature-graphic-1024x500.png`, and your 4–6 phone screenshots.
4. **Build & Upload `.aab` (Android App Bundle):**
   - Google Play requires an `.aab` file (not `.apk`).
   - Run the **`Build Play Store AAB`** workflow in your GitHub repo (`Actions` tab → `Run workflow`), download the generated **`CobaCare-B12-v1.0.1.aab`**, and upload it under **Testing → Closed testing**.
   - *(Google Play automatically enables **Play App Signing** so Google protects your app-signing key.)*
5. **14-Day Closed Testing (Personal Accounts):** If your Play Console account is a new personal account (created after Nov 2023), add **12+ testers** (e.g., nursing classmates/colleagues with Gmail addresses) who opt in and keep it installed for **14 continuous days**.
6. **Apply for Production → Publish Live!** Once Google approves production access, your app goes live worldwide on Google Play Store!
7. **Free Faster Launch Option (India):** You can also publish the existing **`CobaCare-B12-v1.0.1.apk`** right away on **Indus Appstore** (free for Indian developers, PhonePe's Android store) or share your live web app URL on WhatsApp!
