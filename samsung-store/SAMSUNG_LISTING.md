# Samsung Galaxy Store Submission Kit — CobaCare B12

Complete ready-to-upload package matching Samsung Galaxy Store Seller Portal **App Registration Guide (`0201010000`)**.

- **Cost:** **FREE** (no registration fee on Samsung Galaxy Store!)
- **Portal URL:** https://seller.samsungapps.com/
- **Review time:** Typically 1–5 business days

---

## 1. Files Ready to Upload

| Field in Samsung Seller Portal | File / Link | Spec Check |
|---|---|---|
| **Binary (`.apk` recommended)** | `apk/CobaCare-B12-v1.0.1.apk` (`138 KB`) | `minSdk 24`, `targetSdk 35`, signed v2+v3, **no `.so` libs (16KB page-size safe)** |
| **App Icon (`512×512 PNG`)** | `samsung-store/icon-512.png` | Exact `512×512` PNG |
| **Hero Image (`1200×675 PNG`)** | `samsung-store/hero-1200x675.png` | Exact `1200×675` PNG (`16:9`) |
| **Screenshots (min 4, max 8)** | Capture **4+ screenshots** on your Android phone (`Home`, `Lab Check`, `Triage`, `Diet`, `Tamil mode`) | PNG/JPG, 320–3840 px, max ratio `2:1` *(crop tall 20:9 screenshots slightly if Seller Portal warns about `>2:1` ratio!)* |

---

## 2. Copy-Paste Form Details (App Information Tab)

- **Default Language:** `English` *(required when offering in 2+ countries)*
- **App Title:** `CobaCare B12`
- **Short Description:** `Offline bilingual (EN/Tamil) Vitamin B12 reference for nurses & clinicians.`
- **Category:** `Medical` (or `Health / Fitness` → `Medical` if sub-category differs)
- **Age Rating:** `All ages` / `18+` *(recommended: `18+` or `16+` since it is a professional clinical reference)*
- **Price:** `Free`
- **Contains Ads:** `No` *(if you add ads later, Samsung requires updating this + adding ad disclosure in description/screenshots!)*
- **In-App Purchases:** `No`
- **Countries:** Select **`India`** (or All Countries!)
- **Tags / Keywords:** `Vitamin B12, nursing, medical reference, Tamil, ICMR-NIN, lab interpreter, anemia`
- **Support Email / Website:** Your email (and `https://github.com/kalaiarasan-art/cobacare-b12-android`)
- **Privacy Policy URL:** Must be a live `https://` URL (we can publish `privacy.html` for free via **GitHub Pages** whenever you're ready!)

### Full Description (Copy & Paste)
```text
CobaCare B12 is a clean, 100% offline, bilingual (English & Tamil) Vitamin B12 clinical reference designed for nurses, nursing students, OPD staff, and healthcare professionals in India.

Built for fast bedside clarity with zero clutter and zero ads:
- Lab Interpreter & Unit Converter: Total serum B12 (pg/mL to pmol/L), Active B12 (HoloTC), MMA (with renal impairment note), Homocysteine, MCV, WHO hemoglobin thresholds, Nitrous Oxide (N2O) exposure alert, and one-tap SBAR handoff sharing.
- Neuro & SCD Triage: Bedside checklist for Romberg, Babinski, vibration/proprioception loss, peripheral neuropathy, anemia signs, and risk factors.
- IM Safety Checklist: 8-step nurse safety list (baseline labs, allergy readiness, deep IM route only, no folic acid alone, and Serum K+ monitoring).
- Dosing Protocols & Recovery Timeline: Reference schedules for IM Hydroxocobalamin (NICE/Medsafe), IM Cyanocobalamin (CIMS India/StatPearls), and oral maintenance options.
- Drug Interactions: Metformin + PPI co-prescription alert, H2 blockers, Nitrous Oxide, Folic Acid masking, Colchicine, and Neomycin.
- Indian & Tamil Diet Planner: Daily B12 calculator vs ICMR-NIN 2020 RDA with English & Tamil food names (USDA FoodData Central; notes IFCT 2017 limitation, Paneer estimate, liver pregnancy warning, and ghee = 0 mcg myth).
- Printable Patient Handout: English, Tamil, or bilingual counseling sheet via Android Print / Save-as-PDF.

Clinical Sources: ICMR-NIN (2020 & DGI 2024), CNNS 2019, NICE NG239 (2024), StatPearls (NIH/NCBI), CIMS/MIMS India, Medsafe, and USDA FoodData Central.

Disclaimer: Educational reference only for qualified healthcare professionals and students. Not a certified medical device and does not replace physician judgment, hospital protocols, or lab-specific reference intervals.
```

---

## 3. Step-by-Step Phone Upload Checklist

1. Open **https://seller.samsungapps.com/** in Chrome on your phone (enable **Desktop site** in Chrome menu `⋮` for the easiest layout!).
2. Tap **Sign Up / Sign In** with your **Samsung Account** and request **Commercial Seller** status (free — required to publish Android apps).
3. Tap **Add New Application** → select **Android**.
4. **App Information tab:** Paste the title, short description, full description, category, tags, Privacy Policy URL, `icon-512.png`, `hero-1200x675.png`, and 4+ phone screenshots.
5. **Binary tab:** Tap **Add binary** → upload **`CobaCare-B12-v1.0.1.apk`**.
6. **Country & Price tab:** Choose **Free**, select **India** (or All countries).
7. **Publication Date:** Choose **Publish immediately after certification** (or pick a UTC date).
8. Tap **Save → Submit**!

*(Important Samsung tip: Do **NOT** mention "Google Play" or third-party app stores anywhere inside your Galaxy Store description or screenshots — Samsung rejects metadata that promotes other stores!)*
