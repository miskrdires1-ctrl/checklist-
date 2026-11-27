# Silicon Labs — School System Configuration & Admin Dashboard

An enterprise-grade, field-ready deployment management web application created for **Silicon Labs** staff, implementation project managers, and school administrators.

This system digitizes the official **"SILICON LABS SCHOOL SYSTEM CONFIGURATION — Configuration Checklist & Approval Record"** used after school assessment and prior to data migration, user training, pilot testing, and official go-live.

---

## 🚀 Quick Launch

### Option 1: Direct Double-Click (Zero Installation Required)
Double-click [`launch.bat`](file:///C:/Users/miskr/.gemini/antigravity/scratch/silabs-tech-checklist/launch.bat) or open [`index.html`](file:///C:/Users/miskr/.gemini/antigravity/scratch/silabs-tech-checklist/index.html) in any web browser.

### Option 2: Local HTTP Server
```powershell
cd C:\Users\miskr\.gemini\antigravity\scratch\silabs-tech-checklist
npm start
```
Then open: `http://localhost:3000`

---

## 🏛️ System Architecture & Views

### 1. 📊 Executive Admin Dashboard (Multi-School Intelligence)
- **Portfolio Health Metrics**:
  - Total Deployments under management
  - Approval Rate (% of institutions approved for go-live)
  - Verification Testing Pass Rate (e.g. 28/33 tests passed across schools)
  - Active Critical Defects / Blockers requiring PM attention
- **Multi-School Deployment Pipeline (Stage Cards)**:
  - Visual cards for all enrolled client schools (e.g., *Bole International Academy*, *Aderax Community Academy*, *Sandford International School*).
  - Quick status chips: `APPROVED`, `APPROVED WITH ACTIONS`, `NOT APPROVED`, `IN PROGRESS`.
  - Live readiness index progress bar with target go-live dates and assigned PM / Officer.
- **Deep-Dive Audit Matrix**:
  - Live radial gauge and completion bars across all 9 governance domains.
  - Interactive **UAT Scoreboard** highlighting pass/fail status for all 11 integration tests.
  - **Defect & Action Item Radar** displaying blockers and notes with direct jump-to-fix capabilities.

### 2. 📝 Official Configuration Checklist (Sections 1–9)
Includes every section and field from the official Silicon Labs specification:

1. **Header & Project Information**:
   - School name, School ID / tenant reference, Implementation PM, School focal person, Agreed modules / scope, Target go-live date, System environment / URL.
   - Configuration officer and date.
2. **Section 1: Purpose and Configuration Rules**:
   - 7 Core governance checkboxes (School Assessment Form source, Authorized representative confirmation, Non-production test environment, Unique user accounts, Least-privilege access, Audit logging, No live data import until sign-off).
3. **Section 2: School Profile Configuration**:
   - 9 Essential parameters (Official name, Logo/branding, Address/campus, Phone/email, Authorized administrator, Timezone/date format, Language/localization, Working hours, Academic calendar) with required values and *Done* toggles.
   - Configuration notes log.
4. **Section 3: Academic Structure Configuration**:
   - 12 Academic settings (Academic year, Terms/semesters, Education levels KG/primary/secondary, Grades offered, Sections, Subjects, Class teachers, Grading scale & pass marks, Assessment types, Promotion rules, Report card format, Timetable periods) with school-approved values and *Verified* checkboxes.
   - *Academic rules confirmed by* and *Items requiring school decision* fields.
5. **Section 4: User Roles and Permissions**:
   - 8 Standard system roles (*School director*, *Registrar*, *Academic director*, *Teacher*, *Finance officer*, *HR / staff officer*, *IT / system administrator*, *Parent / guardian*) with permitted activities and approval notes.
   - 6 Account security and least-privilege verification checkboxes.
6. **Section 5: Module Configuration**:
   - 12 Functional modules (*Student registration*, *Attendance*, *Academic management*, *Teacher/staff management*, *Finance*, *Parent portal*, *Notifications*, *Timetable*, *Library*, *Inventory*, *Student ID integration*, *Reports & analytics*) with settings confirmations, `Configured / N/A` status, and operational notes.
7. **Section 6: Security, Privacy, and Backup Checks**:
   - 9 Security rules (Role-based access, Default password rotation, Sensitive record protection, HTTPS/TLS 1.3, Export restrictions, Backup frequency, Backup restoration drill, Offboarding policy, School vs Silicon Labs DPA responsibilities).
   - Security decisions and outstanding actions notes.
8. **Section 7: Configuration Testing (UAT)**:
   - 11 End-to-end integration tests (*School profile*, *Academic structure*, *User permissions*, *Student workflow*, *Attendance*, *Academic workflow*, *Finance workflow*, *Parent access*, *Reports*, *Notifications/integration*, *Backup/recovery*) with 3-way `Pass | Fail | N/A` evaluation.
   - Tester credentials and critical defect registry.
9. **Section 8: Configuration Change Log**:
   - Dynamic audit table tracking modifications (*Date*, *Setting / change*, *Reason / approval*, *Changed by*, *Verified by*) with dynamic row addition and removal.
10. **Section 9: Configuration Approval & Formal Sign-Off**:
    - 6 Prerequisite checklist sign-offs.
    - Outstanding items and accepted operational limitations.
    - Configuration status selector:
      - `APPROVED – ready for data migration and user acceptance testing.`
      - `APPROVED WITH ACTIONS – proceed only after listed actions are completed.`
      - `NOT APPROVED – resolve major issues and repeat verification.`
    - **3-Party Signatures**:
      1. Silicon Labs configuration officer
      2. School authorized representative
      3. Silicon Labs project manager

### 3. 📜 Official Approval Record (Print & PDF)
- Fully styled A4 printable certificate mirroring official documentation standards.
- Executive summary of all 9 sections.
- Verified status stamps, outstanding limitations, and formal 3-party signature blocks.
- One-click browser print dialog optimized for clean paper and PDF output.

### 4. ☁️ Supabase Cloud Sync & Data Persistence
- **Zero Configuration Local Storage**: All edits, tests, notes, and schools persist in `localStorage` automatically across page refreshes.
- **Supabase Cloud Sync Ready**: Connect any Supabase project with URL and Anon Key for multi-device team collaboration.
- **Instant SQL DDL Generator**: Includes copyable PostgreSQL schema script with Row Level Security (RLS) policies.
- **JSON Backup**: Export or import all institutional configuration files in standard JSON format.

---

## 🎨 Design & Usability Highlights
- **Silicon Labs Visual Identity**: Dark obsidian surfaces (`#08090E`, `#10131E`), subtle slate borders (`#22283B`), and high-tech Silicon Labs Lemon Green accents (`#B7F000`).
- **Responsive & Clean**: High-contrast labels, spacious layout, sticky section navigation sub-bar, and instantaneous client-side reactivity.
- **Light / Dark Mode**: One-click theme toggle in top header.
