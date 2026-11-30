# Silicon Labs — School System Configuration & Admin Governance Dashboard

An enterprise-grade, field-ready deployment management web application created for **Silicon Labs** staff, implementation project managers, and school administrators.

This system digitizes the official **"SILICON LABS SCHOOL SYSTEM CONFIGURATION — Configuration Checklist & Approval Record"** used after school assessment and prior to data migration, user training, pilot testing, and official go-live.

---

## 🎨 60-30-10 Enterprise Design System
The visual architecture strictly adheres to the **60-30-10 Rule**:
* **60% Dominant Canvas**: Pure Crisp White (`#FFFFFF` & `#F8F9FA`) for elevated workspace cards and expansive background canvas.
* **30% Structural Hierarchy**: Jet Black (`#0A0A0C` & `#111116`) for command navigation, bold headers, dark table heads, frames, and typography.
* **10% High-Impact Accent**: Vivid Lemon Green (`#CCFF00`) for primary action buttons, active segmented control toggles (`PASS`, `Configured`, `APPROVED`), progress fills, and status chips.
* **Theme Toggle**: 1-click switch between **Crisp White 60-30-10** (Default) and **Obsidian Black 60-30-10**.

---

## 🚀 GitHub Repository
* **GitHub Repository URL**: [https://github.com/miskrdires1-ctrl/checklist-](https://github.com/miskrdires1-ctrl/checklist-)
* **Default Branch**: `main`

---

## ⚡ Supabase Cloud Database Integration
* **Project Reference ID**: `aqbedwiummukvvakxrzo`
* **REST API Endpoint**: `https://aqbedwiummukvvakxrzo.supabase.co/rest/v1/`
* **Storage S3 Endpoint**: `https://aqbedwiummukvvakxrzo.storage.supabase.co/storage/v1/s3`
* **SQL Schema File**: [`supabase_schema.sql`](supabase_schema.sql)

### Setup in 2 Simple Steps:
1. **Initialize the Database**:
   Open [Supabase SQL Editor](https://supabase.com/dashboard/project/aqbedwiummukvvakxrzo/sql/new), paste the contents of `supabase_schema.sql`, and click **Run**.
2. **Connect & Sync**:
   In the web app, click **`⚡ Supabase Sync`** in the top navigation bar, copy your `anon public` key from [Supabase API Settings](https://supabase.com/dashboard/project/aqbedwiummukvvakxrzo/settings/api), and click **Test & Connect**!

---

## 🚀 Quick Launch Locally

### Option 1: Direct Double-Click (Zero Installation Required)
Double-click [`launch.bat`](launch.bat) or open [`index.html`](index.html) in any web browser.

### Option 2: Local HTTP Server
```powershell
cd C:\Users\miskr\.gemini\antigravity\scratch\silabs-tech-checklist
npm start
```
Then open: `http://localhost:3000`

---

## 🏛️ System Architecture & Views

### 1. 📊 Executive Admin Dashboard (Multi-School Intelligence)
- **Portfolio Health Metrics**: Total Deployments under management, Approval Rate, Verification Testing Pass Rate, Active Critical Defects.
- **Multi-School Deployment Pipeline**: Visual cards for enrolled client schools (*Bole International Academy*, *Aderax Community Academy*, *Sandford International School*).
- **Interactive UAT Scoreboard**: Full 11-point integration test scoreboard across all enrolled institutions.
- **Active Blockers & Defect Radar**: Immediate drill-down into unresolved issues with direct jump-to-fix navigation.

### 2. 📝 Official Configuration Checklist (Sections 1–9)
1. **Purpose and Configuration Rules** (7 core operational rules + Project Information table)
2. **School Profile Configuration** (9 parameters with confirmation values & notes)
3. **Academic Structure Configuration** (12 settings with school-approved values & verified toggles)
4. **User Roles and Permissions** (8 roles matrix + 6 identity security verifications)
5. **Module Configuration** (12 functional modules with Configured / N/A toggles & notes)
6. **Security, Privacy, and Backup Checks** (9 safeguard rules + outstanding actions log)
7. **Configuration Testing** (11-point live UAT matrix with Pass / Fail / N/A segmented toggles & defect logging)
8. **Configuration Change Log** (appendable, structured audit trail)
9. **Configuration Approval & Digital Signatures** (status selector + **3 interactive HTML5 digital signature canvas pads**)
