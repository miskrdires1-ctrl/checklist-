import json
import os

print("Writing app builder generator...")

builder_code = '''
import json
import os

OUTPUT_FILE = r"C:\\Users\\miskr\\.gemini\\antigravity\\scratch\\silabs-tech-checklist\\index.html"

# Sample initial data for multi-school support
DEFAULT_SCHOOLS = [
    {
        "id": "sch-bole-001",
        "name": "Bole International Academy",
        "tenantId": "SL-ETH-2026-089",
        "implementationPm": "Dawit Tesfaye",
        "schoolFocalPerson": "Dr. Rahel Kebede (Principal)",
        "agreedModules": "Core SMS, Attendance, Academics, Finance, Parent Portal, Reports",
        "targetGoLiveDate": "2026-12-01",
        "systemUrl": "https://sms.bole-academy.silabs.tech",
        "configOfficer": "Yohannes Bekele",
        "configDate": "2026-11-15",
        "status": "APPROVED",
        
        "rules": {
            "reqFromAssessment": True,
            "confirmAuthorizedRep": True,
            "testEnvironment": True,
            "uniqueAccounts": True,
            "leastPrivilege": True,
            "recordDecisions": True,
            "noLiveDataUntilApproved": True
        },

        "profile": {
            "schoolName": { "value": "Bole International Academy", "done": True },
            "logoBranding": { "value": "Vector SVG crest & brand guidelines uploaded to CDN", "done": True },
            "addressCampus": { "value": "Main Campus, Airport Rd, Bole Sub-City, Addis Ababa", "done": True },
            "phoneEmail": { "value": "+251 11 661 2233 / admin@boleacademy.edu.et", "done": True },
            "contactAdmin": { "value": "Ato Henok Mulugeta (ICT Administrator)", "done": True },
            "timezoneDate": { "value": "UTC+3 (East Africa Time) / DD/MM/YYYY", "done": True },
            "language": { "value": "English (Primary), Amharic (Secondary)", "done": True },
            "workingDays": { "value": "Monday - Friday, 08:00 - 16:30", "done": True },
            "calendarDates": { "value": "Term 1: Sep 1 - Dec 18; Term 2: Jan 5 - Apr 10; Term 3: Apr 27 - Jul 10", "done": True },
            "notes": "All contact metadata and authorized administrative delegates verified against formal charter."
        },

        "academic": {
            "year": { "value": "2026-2027", "verified": True },
            "terms": { "value": "3 Terms (Term 1, Term 2, Term 3)", "verified": True },
            "levels": { "value": "Kindergarten (KG1-3), Primary (Gr 1-6), Secondary (Gr 7-12)", "verified": True },
            "grades": { "value": "KG1 through Grade 12 (15 total tiers)", "verified": True },
            "sections": { "value": "A, B, C per grade (Maximum 26 students/section)", "verified": True },
            "subjects": { "value": "MoE Standard + Cambridge International English & Computer Science", "verified": True },
            "classTeachers": { "value": "42 Class teachers mapped to respective homerooms", "verified": True },
            "gradingScale": { "value": "A (90-100), B (80-89), C (70-79), D (60-69), F (<60). Pass mark 60%", "verified": True },
            "assessments": { "value": "Formative Quizzes (20%), Midterm Exam (30%), Final Exam (50%)", "verified": True },
            "promotionRules": { "value": "Minimum 60% cumulative average + passing English & Mathematics", "verified": True },
            "reportCards": { "value": "Silicon Labs Termly Standard Report with electronic seal", "verified": True },
            "timetable": { "value": "8 periods daily (45 mins each), break 10:15-10:45, lunch 12:45-13:45", "verified": True },
            "confirmedBy": "Academic Director: Sr. Mary Vance & Headmaster",
            "decisionsRequired": "Final confirmation on AP Biology elective weightings scheduled for Friday."
        },

        "roles": [
            { "role": "School director", "permitted": "View school-wide dashboards and approved reports; authorize selected actions", "approvedBy": "Board of Governors", "notes": "Full read access across modules, restricted from daily transactional mutations" },
            { "role": "Registrar", "permitted": "Manage admissions, student profiles, class allocation, and student records", "approvedBy": "Registrar Office", "notes": "Authorized for student lifecycle state transitions" },
            { "role": "Academic director", "permitted": "Monitor academic setup, assessments, results, and academic reports", "approvedBy": "Academic Council", "notes": "Lock/unlock assessment submission windows" },
            { "role": "Teacher", "permitted": "Access assigned classes; record attendance and marks as authorized", "approvedBy": "Dean of Faculty", "notes": "Strictly scoped to assigned class rosters and timetable slots" },
            { "role": "Finance officer", "permitted": "Manage approved fee structures, receipts, balances, and finance reports", "approvedBy": "Chief Accountant", "notes": "Fee collection, waivers, and bank reconciliation permissions" },
            { "role": "HR / staff officer", "permitted": "Manage employee records and HR functions within assigned scope", "approvedBy": "HR Director", "notes": "Staff onboarding, leave tracking, and credential audits" },
            { "role": "IT / system administrator", "permitted": "Manage technical configuration and accounts; restrict sensitive data access", "approvedBy": "CTO / Silicon Labs", "notes": "Account provisioning, audit trail review, security policy enforcement" },
            { "role": "Parent / guardian", "permitted": "View only linked child information if parent portal is enabled", "approvedBy": "Student Affairs", "notes": "Read-only access to enrolled student attendance, marks, and invoices" }
        ],
        "roleChecks": {
            "linkedCorrectPerson": True,
            "tempPasswordsSecure": True,
            "mfaEnabled": True,
            "adminPrivilegesLimited": True,
            "parentAccountsLinked": True,
            "testAccountsRemoved": True
        },

        "modules": [
            { "id": "mod_student_reg", "name": "Student registration", "settings": "Required fields, student number format, admission status, transfer/withdrawal workflow", "status": "Configured", "notes": "Format: BIA-2026-XXXX; mandatory photo and guardian national ID" },
            { "id": "mod_attendance", "name": "Attendance", "settings": "Attendance statuses, daily periods, authorized markers, late/absence rules", "status": "Configured", "notes": "Present, Absent, Excused, Tardy. SMS alert triggers on 2nd unexcused absence" },
            { "id": "mod_academic", "name": "Academic management", "settings": "Subjects, assessment types, grading, result approval, report cards", "status": "Configured", "notes": "3-tier assessment workflow with principal sign-off" },
            { "id": "mod_teacher_mgmt", "name": "Teacher / staff management", "settings": "Departments, positions, employment status, staff records", "status": "Configured", "notes": "Department heads assigned; timetable quotas configured" },
            { "id": "mod_finance", "name": "Finance", "settings": "Fee items, billing periods, discounts/waivers, payment methods, receipt numbering, approvals", "status": "Configured", "notes": "Tuition, transport, lab fees with Telebirr/CBE payment references" },
            { "id": "mod_parent_portal", "name": "Parent portal", "settings": "Account verification, child linking, visible information, communication preferences", "status": "Configured", "notes": "Mobile-first responsive parent web view enabled" },
            { "id": "mod_notifications", "name": "Notifications", "settings": "Approved message templates, recipients, channels, consent and opt-out rules", "status": "Configured", "notes": "SMS & Email templates approved by Admin" },
            { "id": "mod_timetable", "name": "Timetable", "settings": "Periods, rooms, teacher assignments, conflict rules", "status": "Configured", "notes": "Zero teacher schedule collisions detected across 42 sections" },
            { "id": "mod_library", "name": "Library", "settings": "Book categories, lending rules, due dates, fines if applicable", "status": "Configured", "notes": "Dewey Decimal numbering, 14-day loan limit, barcode scanner mapped" },
            { "id": "mod_inventory", "name": "Inventory", "settings": "Asset categories, item codes, locations, responsible custodians", "status": "Configured", "notes": "Lab computers, projectors, science equipment tagged and verified" },
            { "id": "mod_student_id", "name": "Student ID integration", "settings": "ID number format, QR/barcode/card mapping, printing and access rules", "status": "Configured", "notes": "Dynamic QR-code format linked to student UUID for gate access" },
            { "id": "mod_reports", "name": "Reports and analytics", "settings": "Approved reports, filters, export permissions, reporting periods", "status": "Configured", "notes": "Term report cards, daily attendance summaries, fee aging reports active" }
        ],

        "securityChecks": {
            "roleBasedLeastPrivilege": True,
            "defaultPasswordsChanged": True,
            "sensitiveDataRestricted": True,
            "secureConnections": True,
            "exportPermissionsRestricted": True,
            "backupFrequencyConfirmed": True,
            "backupRestoreTested": True,
            "offboardingDefined": True,
            "responsibilitiesDocumented": True
        },
        "securityNotes": "Automated snapshot backup runs daily at 02:00 AM UTC with 30-day encrypted retention. SSL certificate verified with TLS 1.3 enforced.",

        "tests": [
            { "name": "School profile", "expected": "Correct name, branding, contact and calendar display", "status": "Pass", "notes": "Verified branding on web & printed header" },
            { "name": "Academic structure", "expected": "Correct grades, sections, subjects and terms appear", "status": "Pass", "notes": "All 12 grades and sections populated correctly" },
            { "name": "User permissions", "expected": "Each role can perform permitted tasks and cannot access restricted functions", "status": "Pass", "notes": "Teacher account verified unable to alter finance balances" },
            { "name": "Student workflow", "expected": "A sample student can be registered and assigned correctly", "status": "Pass", "notes": "Test registration #TEST-9901 enrolled in 7A" },
            { "name": "Attendance", "expected": "Authorized user can record and view attendance accurately", "status": "Pass", "notes": "Marked homeroom attendance reflected in registrar report" },
            { "name": "Academic workflow", "expected": "Assessment and grade calculations follow approved rules", "status": "Pass", "notes": "Grade curve and GPA calculation match school handbook" },
            { "name": "Finance workflow", "expected": "Test transaction produces correct receipt and balance", "status": "Pass", "notes": "Simulated partial payment generated sequential receipt #REC-0012" },
            { "name": "Parent access", "expected": "Parent sees only the linked child's permitted information", "status": "Pass", "notes": "Child data isolation strictly validated" },
            { "name": "Reports", "expected": "Required reports show accurate sample data", "status": "Pass", "notes": "Academic report cards and term summaries render properly" },
            { "name": "Notifications / integration", "expected": "Configured channels and integrations work as agreed", "status": "Pass", "notes": "Test SMS and notification webhook dispatched successfully" },
            { "name": "Backup / recovery", "expected": "Backup and restoration process is verified as agreed", "status": "Pass", "notes": "Restored DB snapshot on sandbox in 4.2 minutes" }
        ],
        "testedBy": "Dawit Tesfaye & IT Lead Henok Mulugeta",
        "testedDate": "2026-11-16",
        "criticalDefects": "None. All 11 verification tests successfully passed.",

        "changeLog": [
            { "date": "2026-11-10", "setting": "Academic grading scale pass mark", "reason": "School requested raise from 50% to 60%", "changedBy": "Yohannes B.", "verifiedBy": "Dawit T." },
            { "date": "2026-11-12", "setting": "Finance payment channels", "reason": "Added Telebirr integration credentials", "changedBy": "Yohannes B.", "verifiedBy": "Henok M." },
            { "date": "2026-11-15", "setting": "Timetable period duration", "reason": "Adjusted period 4 by 5 mins to accommodate assembly", "changedBy": "Dawit T.", "verifiedBy": "Sr. Mary Vance" }
        ],

        "approvalChecks": {
            "profileAcademicReviewed": True,
            "rolesApproved": True,
            "modulesConfigured": True,
            "securityReviewed": True,
            "testsCompleted": True,
            "itemsHaveOwners": True
        },
        "outstandingItems": "Final user orientation for junior teachers scheduled for launch week Monday.",
        "approvalStatus": "APPROVED",
        "signatures": {
            "configOfficer": { "name": "Yohannes Bekele", "signature": "Y. Bekele", "date": "2026-11-16" },
            "schoolRep": { "name": "Dr. Rahel Kebede", "signature": "R. Kebede (Principal)", "date": "2026-11-16" },
            "projectManager": { "name": "Dawit Tesfaye", "signature": "D. Tesfaye (PM)", "date": "2026-11-16" }
        }
    },
    {
        "id": "sch-aderax-002",
        "name": "Aderax Community Academy",
        "tenantId": "SL-ETH-2026-092",
        "implementationPm": "Dawit Tesfaye",
        "schoolFocalPerson": "Ustaz Mohammed Ahmed (Director)",
        "agreedModules": "Core SMS, Lab Computers & Camera Asset Inventory, Attendance, Academics",
        "targetGoLiveDate": "2026-12-15",
        "systemUrl": "https://aderax.sms.silabs.tech",
        "configOfficer": "Yohannes Bekele",
        "configDate": "2026-11-16",
        "status": "APPROVED WITH ACTIONS",
        
        "rules": {
            "reqFromAssessment": True,
            "confirmAuthorizedRep": True,
            "testEnvironment": True,
            "uniqueAccounts": True,
            "leastPrivilege": True,
            "recordDecisions": True,
            "noLiveDataUntilApproved": True
        },

        "profile": {
            "schoolName": { "value": "Aderax Community Academy", "done": True },
            "logoBranding": { "value": "Aderax school crest uploaded", "done": True },
            "addressCampus": { "value": "Aderax Campus, West Zone, Addis Ababa", "done": True },
            "phoneEmail": { "value": "+251 11 552 8899 / contact@aderax.edu.et", "done": True },
            "contactAdmin": { "value": "Mohammed Ahmed (Director)", "done": True },
            "timezoneDate": { "value": "UTC+3 / DD/MM/YYYY", "done": True },
            "language": { "value": "English & Amharic", "done": True },
            "workingDays": { "value": "Monday - Friday, 08:00 - 16:00", "done": True },
            "calendarDates": { "value": "2026/2027 Calendar (Semesters 1 & 2)", "done": True },
            "notes": "Includes special inventory provisions for Aderax computer labs and surveillance equipment."
        },

        "academic": {
            "year": { "value": "2026-2027", "verified": True },
            "terms": { "value": "Semester 1 (Sep - Jan), Semester 2 (Feb - Jun)", "verified": True },
            "levels": { "value": "Primary & Secondary", "verified": True },
            "grades": { "value": "Grades 1 to 10", "verified": True },
            "sections": { "value": "Sections A and B per grade", "verified": True },
            "subjects": { "value": "National Curriculum + Applied ICT Lab modules", "verified": True },
            "classTeachers": { "value": "20 assigned teachers", "verified": True },
            "gradingScale": { "value": "A (85-100), B (75-84), C (60-74), D (50-59), F (<50)", "verified": True },
            "assessments": { "value": "Continuous Assessment (40%), Final (60%)", "verified": True },
            "promotionRules": { "value": "Overall average >= 50%", "verified": True },
            "reportCards": { "value": "Standard Semester Report", "verified": True },
            "timetable": { "value": "7 periods daily (50 mins)", "verified": True },
            "confirmedBy": "Ustaz Mohammed Ahmed",
            "decisionsRequired": "Approval pending on Saturday elective lab timetable."
        },

        "roles": [
            { "role": "School director", "permitted": "View school-wide dashboards and approved reports; authorize selected actions", "approvedBy": "Board", "notes": "Verified" },
            { "role": "Registrar", "permitted": "Manage admissions, student profiles, class allocation, and student records", "approvedBy": "Director", "notes": "Verified" },
            { "role": "Academic director", "permitted": "Monitor academic setup, assessments, results, and academic reports", "approvedBy": "Director", "notes": "Verified" },
            { "role": "Teacher", "permitted": "Access assigned classes; record attendance and marks as authorized", "approvedBy": "Academic Head", "notes": "Verified" },
            { "role": "Finance officer", "permitted": "Manage approved fee structures, receipts, balances, and finance reports", "approvedBy": "Finance Head", "notes": "Verified" },
            { "role": "HR / staff officer", "permitted": "Manage employee records and HR functions within assigned scope", "approvedBy": "Admin", "notes": "Verified" },
            { "role": "IT / system administrator", "permitted": "Manage technical configuration and accounts; restrict sensitive data access", "approvedBy": "Silicon Labs", "notes": "Aderax Lab technician assigned" },
            { "role": "Parent / guardian", "permitted": "View only linked child information if parent portal is enabled", "approvedBy": "Director", "notes": "Pending SMS provider activation" }
        ],
        "roleChecks": {
            "linkedCorrectPerson": True,
            "tempPasswordsSecure": True,
            "mfaEnabled": True,
            "adminPrivilegesLimited": True,
            "parentAccountsLinked": False,
            "testAccountsRemoved": True
        },

        "modules": [
            { "id": "mod_student_reg", "name": "Student registration", "settings": "Required fields, student number format, admission status, transfer/withdrawal workflow", "status": "Configured", "notes": "Format: ADX-2026-XXX" },
            { "id": "mod_attendance", "name": "Attendance", "settings": "Attendance statuses, daily periods, authorized markers, late/absence rules", "status": "Configured", "notes": "Daily morning registration active" },
            { "id": "mod_academic", "name": "Academic management", "settings": "Subjects, assessment types, grading, result approval, report cards", "status": "Configured", "notes": "Grading scale loaded" },
            { "id": "mod_teacher_mgmt", "name": "Teacher / staff management", "settings": "Departments, positions, employment status, staff records", "status": "Configured", "notes": "20 teachers loaded" },
            { "id": "mod_finance", "name": "Finance", "settings": "Fee items, billing periods, discounts/waivers, payment methods, receipt numbering, approvals", "status": "Configured", "notes": "Cash & CBE deposits recorded" },
            { "id": "mod_parent_portal", "name": "Parent portal", "settings": "Account verification, child linking, visible information, communication preferences", "status": "N/A", "notes": "Planned for Phase 2 launch" },
            { "id": "mod_notifications", "name": "Notifications", "settings": "Approved message templates, recipients, channels, consent and opt-out rules", "status": "Configured", "notes": "Internal notifications active" },
            { "id": "mod_timetable", "name": "Timetable", "settings": "Periods, rooms, teacher assignments, conflict rules", "status": "Configured", "notes": "Includes Lab schedule" },
            { "id": "mod_library", "name": "Library", "settings": "Book categories, lending rules, due dates, fines if applicable", "status": "N/A", "notes": "School will catalogue library later" },
            { "id": "mod_inventory", "name": "Inventory", "settings": "Asset categories, item codes, locations, responsible custodians", "status": "Configured", "notes": "Aderax Lab: 45 PC workstations, 8 PTZ IP cameras, 3 projectors tagged" },
            { "id": "mod_student_id", "name": "Student ID integration", "settings": "ID number format, QR/barcode/card mapping, printing and access rules", "status": "Configured", "notes": "Barcode cards printed" },
            { "id": "mod_reports", "name": "Reports and analytics", "settings": "Approved reports, filters, export permissions, reporting periods", "status": "Configured", "notes": "Standard reports configured" }
        ],

        "securityChecks": {
            "roleBasedLeastPrivilege": True,
            "defaultPasswordsChanged": True,
            "sensitiveDataRestricted": True,
            "secureConnections": True,
            "exportPermissionsRestricted": True,
            "backupFrequencyConfirmed": True,
            "backupRestoreTested": True,
            "offboardingDefined": False,
            "responsibilitiesDocumented": True
        },
        "securityNotes": "Offboarding workflow for temp lab interns must be documented prior to data upload.",

        "tests": [
            { "name": "School profile", "expected": "Correct name, branding, contact and calendar display", "status": "Pass", "notes": "Passed" },
            { "name": "Academic structure", "expected": "Correct grades, sections, subjects and terms appear", "status": "Pass", "notes": "Passed" },
            { "name": "User permissions", "expected": "Each role can perform permitted tasks and cannot access restricted functions", "status": "Pass", "notes": "Passed" },
            { "name": "Student workflow", "expected": "A sample student can be registered and assigned correctly", "status": "Pass", "notes": "Passed" },
            { "name": "Attendance", "expected": "Authorized user can record and view attendance accurately", "status": "Pass", "notes": "Passed" },
            { "name": "Academic workflow", "expected": "Assessment and grade calculations follow approved rules", "status": "Pass", "notes": "Passed" },
            { "name": "Finance workflow", "expected": "Test transaction produces correct receipt and balance", "status": "Pass", "notes": "Passed" },
            { "name": "Parent access", "expected": "Parent sees only the linked child's permitted information", "status": "N/A", "notes": "Portal postponed" },
            { "name": "Reports", "expected": "Required reports show accurate sample data", "status": "Pass", "notes": "Passed" },
            { "name": "Notifications / integration", "expected": "Configured channels and integrations work as agreed", "status": "Fail", "notes": "SMS Gateway API timeout under test load" },
            { "name": "Backup / recovery", "expected": "Backup and restoration process is verified as agreed", "status": "Pass", "notes": "Passed" }
        ],
        "testedBy": "Yohannes Bekele",
        "testedDate": "2026-11-16",
        "criticalDefects": "SMS Gateway connection timeout requires Ethio Telecom SMPP endpoint update before student communication can be enabled.",

        "changeLog": [
            { "date": "2026-11-14", "setting": "Inventory asset taxonomy", "reason": "Added special lab asset codes for Aderax cameras & Dell PCs", "changedBy": "Yohannes B.", "verifiedBy": "Dawit T." }
        ],

        "approvalChecks": {
            "profileAcademicReviewed": True,
            "rolesApproved": True,
            "modulesConfigured": True,
            "securityReviewed": True,
            "testsCompleted": True,
            "itemsHaveOwners": True
        },
        "outstandingItems": "1. SMS gateway reconfiguration by Ethio Telecom partner. 2. Lab intern offboarding policy approval.",
        "approvalStatus": "APPROVED WITH ACTIONS",
        "signatures": {
            "configOfficer": { "name": "Yohannes Bekele", "signature": "Y. Bekele", "date": "2026-11-16" },
            "schoolRep": { "name": "Ustaz Mohammed Ahmed", "signature": "M. Ahmed", "date": "2026-11-16" },
            "projectManager": { "name": "Dawit Tesfaye", "signature": "D. Tesfaye", "date": "2026-11-16" }
        }
    },
    {
        "id": "sch-sandford-003",
        "name": "Sandford International School",
        "tenantId": "SL-ETH-2026-095",
        "implementationPm": "Dawit Tesfaye",
        "schoolFocalPerson": "Mr. Colin Vance (Head of Operations)",
        "agreedModules": "All Modules (Full Enterprise SMS Suite)",
        "targetGoLiveDate": "2027-01-10",
        "systemUrl": "https://sandford.silabs.tech",
        "configOfficer": "Yohannes Bekele",
        "configDate": "2026-11-17",
        "status": "NOT APPROVED",
        
        "rules": {
            "reqFromAssessment": True,
            "confirmAuthorizedRep": True,
            "testEnvironment": True,
            "uniqueAccounts": True,
            "leastPrivilege": True,
            "recordDecisions": False,
            "noLiveDataUntilApproved": True
        },

        "profile": {
            "schoolName": { "value": "Sandford International School", "done": True },
            "logoBranding": { "value": "Logo awaiting high-resolution vector from PR department", "done": False },
            "addressCampus": { "value": "Kabana, Addis Ababa", "done": True },
            "phoneEmail": { "value": "+251 11 123 3788 / info@sandfordschool.org", "done": True },
            "contactAdmin": { "value": "Colin Vance", "done": True },
            "timezoneDate": { "value": "UTC+3 / DD/MM/YYYY", "done": True },
            "language": { "value": "English (Primary)", "done": True },
            "workingDays": { "value": "Monday - Friday, 07:45 - 15:30", "done": True },
            "calendarDates": { "value": "Draft calendar under review", "done": False },
            "notes": "Assessment completed; awaiting school sign-off on term date calendar."
        },

        "academic": {
            "year": { "value": "2026-2027", "verified": True },
            "terms": { "value": "Term 1, Term 2, Term 3 (Dates pending board confirmation)", "verified": False },
            "levels": { "value": "Early Years, Primary, Secondary, IB Diploma", "verified": True },
            "grades": { "value": "Nursery to Year 13", "verified": True },
            "sections": { "value": "Pending student counts", "verified": False },
            "subjects": { "value": "IB / British Curriculum", "verified": True },
            "classTeachers": { "value": "Faculty assignment pending", "verified": False },
            "gradingScale": { "value": "IB 1-7 Scale + A*-G for IGCSE", "verified": False },
            "assessments": { "value": "IB Criteria A, B, C, D rubric mapping required", "verified": False },
            "promotionRules": { "value": "IB Diploma conditions apply", "verified": False },
            "reportCards": { "value": "Dual report card template requested", "verified": False },
            "timetable": { "value": "10-day rolling timetable", "verified": False },
            "confirmedBy": "Awaiting Academic Committee meeting",
            "decisionsRequired": "IB Criteria rubric weighting and 10-day timetable period matrix."
        },

        "roles": [
            { "role": "School director", "permitted": "View school-wide dashboards and approved reports; authorize selected actions", "approvedBy": "Pending", "notes": "Draft" },
            { "role": "Registrar", "permitted": "Manage admissions, student profiles, class allocation, and student records", "approvedBy": "Pending", "notes": "Draft" },
            { "role": "Academic director", "permitted": "Monitor academic setup, assessments, results, and academic reports", "approvedBy": "Pending", "notes": "Draft" },
            { "role": "Teacher", "permitted": "Access assigned classes; record attendance and marks as authorized", "approvedBy": "Pending", "notes": "Draft" },
            { "role": "Finance officer", "permitted": "Manage approved fee structures, receipts, balances, and finance reports", "approvedBy": "Pending", "notes": "Draft" },
            { "role": "HR / staff officer", "permitted": "Manage employee records and HR functions within assigned scope", "approvedBy": "Pending", "notes": "Draft" },
            { "role": "IT / system administrator", "permitted": "Manage technical configuration and accounts; restrict sensitive data access", "approvedBy": "Silicon Labs", "notes": "Active" },
            { "role": "Parent / guardian", "permitted": "View only linked child information if parent portal is enabled", "approvedBy": "Pending", "notes": "Draft" }
        ],
        "roleChecks": {
            "linkedCorrectPerson": False,
            "tempPasswordsSecure": True,
            "mfaEnabled": False,
            "adminPrivilegesLimited": True,
            "parentAccountsLinked": False,
            "testAccountsRemoved": False
        },

        "modules": [
            { "id": "mod_student_reg", "name": "Student registration", "settings": "Required fields, student number format, admission status, transfer/withdrawal workflow", "status": "Configured", "notes": "Draft fields" },
            { "id": "mod_attendance", "name": "Attendance", "settings": "Attendance statuses, daily periods, authorized markers, late/absence rules", "status": "Configured", "notes": "Pending period confirmation" },
            { "id": "mod_academic", "name": "Academic management", "settings": "Subjects, assessment types, grading, result approval, report cards", "status": "N/A", "notes": "Awaiting IB rubric matrix" },
            { "id": "mod_teacher_mgmt", "name": "Teacher / staff management", "settings": "Departments, positions, employment status, staff records", "status": "Configured", "notes": "Staff list imported" },
            { "id": "mod_finance", "name": "Finance", "settings": "Fee items, billing periods, discounts/waivers, payment methods, receipt numbering, approvals", "status": "N/A", "notes": "Dual-currency fee structure requires special approval" },
            { "id": "mod_parent_portal", "name": "Parent portal", "settings": "Account verification, child linking, visible information, communication preferences", "status": "N/A", "notes": "Not yet scheduled" },
            { "id": "mod_notifications", "name": "Notifications", "settings": "Approved message templates, recipients, channels, consent and opt-out rules", "status": "N/A", "notes": "Under review" },
            { "id": "mod_timetable", "name": "Timetable", "settings": "Periods, rooms, teacher assignments, conflict rules", "status": "N/A", "notes": "10-day block schedule in modeling" },
            { "id": "mod_library", "name": "Library", "settings": "Book categories, lending rules, due dates, fines if applicable", "status": "Configured", "notes": "Library database connected" },
            { "id": "mod_inventory", "name": "Inventory", "settings": "Asset categories, item codes, locations, responsible custodians", "status": "N/A", "notes": "Not started" },
            { "id": "mod_student_id", "name": "Student ID integration", "settings": "ID number format, QR/barcode/card mapping, printing and access rules", "status": "N/A", "notes": "Mifare RFID card integration pending" },
            { "id": "mod_reports", "name": "Reports and analytics", "settings": "Approved reports, filters, export permissions, reporting periods", "status": "N/A", "notes": "IB report generator requires configuration" }
        ],

        "securityChecks": {
            "roleBasedLeastPrivilege": False,
            "defaultPasswordsChanged": True,
            "sensitiveDataRestricted": False,
            "secureConnections": True,
            "exportPermissionsRestricted": False,
            "backupFrequencyConfirmed": False,
            "backupRestoreTested": False,
            "offboardingDefined": False,
            "responsibilitiesDocumented": False
        },
        "securityNotes": "School Data Protection Agreement (DPA) pending legal review by Sandford Trustees.",

        "tests": [
            { "name": "School profile", "expected": "Correct name, branding, contact and calendar display", "status": "Fail", "notes": "Branding & calendar missing" },
            { "name": "Academic structure", "expected": "Correct grades, sections, subjects and terms appear", "status": "Fail", "notes": "IB grading rubric unconfigured" },
            { "name": "User permissions", "expected": "Each role can perform permitted tasks and cannot access restricted functions", "status": "Fail", "notes": "Test roles have unrestricted access" },
            { "name": "Student workflow", "expected": "A sample student can be registered and assigned correctly", "status": "Pass", "notes": "Basic registration succeeded" },
            { "name": "Attendance", "expected": "Authorized user can record and view attendance accurately", "status": "N/A", "notes": "Not tested" },
            { "name": "Academic workflow", "expected": "Assessment and grade calculations follow approved rules", "status": "Fail", "notes": "IB 7-point scale calculations fail" },
            { "name": "Finance workflow", "expected": "Test transaction produces correct receipt and balance", "status": "N/A", "notes": "Not tested" },
            { "name": "Parent access", "expected": "Parent sees only the linked child's permitted information", "status": "N/A", "notes": "Not tested" },
            { "name": "Reports", "expected": "Required reports show accurate sample data", "status": "N/A", "notes": "Not tested" },
            { "name": "Notifications / integration", "expected": "Configured channels and integrations work as agreed", "status": "N/A", "notes": "Not tested" },
            { "name": "Backup / recovery", "expected": "Backup and restoration process is verified as agreed", "status": "Fail", "notes": "Automated snapshot not yet scheduled" }
        ],
        "testedBy": "Yohannes Bekele",
        "testedDate": "2026-11-17",
        "criticalDefects": "5 failing verification tests: IB grade rubric unmapped, test roles have unrestricted access, and automated backups are not enabled.",

        "changeLog": [
            { "date": "2026-11-17", "setting": "System environment initialized", "reason": "Sandbox environment deployed", "changedBy": "Yohannes B.", "verifiedBy": "Dawit T." }
        ],

        "approvalChecks": {
            "profileAcademicReviewed": False,
            "rolesApproved": False,
            "modulesConfigured": False,
            "securityReviewed": False,
            "testsCompleted": False,
            "itemsHaveOwners": False
        },
        "outstandingItems": "Major blocking issues in academic grading matrix and security review. Cannot proceed to data migration.",
        "approvalStatus": "NOT APPROVED",
        "signatures": {
            "configOfficer": { "name": "Yohannes Bekele", "signature": "", "date": "2026-11-17" },
            "schoolRep": { "name": "Mr. Colin Vance", "signature": "", "date": "" },
            "projectManager": { "name": "Dawit Tesfaye", "signature": "", "date": "" }
        }
    }
]

print("Loaded initial schools count:", len(DEFAULT_SCHOOLS))
'''

with open(r"C:\Users\miskr\.gemini\antigravity\scratch\silabs-tech-checklist\build_app.py", "w", encoding="utf-8") as f:
    f.write(builder_code)

print("Builder base created.")
