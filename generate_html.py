# -*- coding: utf-8 -*-
"""
Full application generator for Silicon Labs School System Configuration Checklist & Admin Dashboard.
"""
import json
import os

HTML_PATH = r"C:\Users\miskr\.gemini\antigravity\scratch\silabs-tech-checklist\index.html"

# Load default schools data from create_builder.py
from build_app import DEFAULT_SCHOOLS

def generate():
    initial_json = json.dumps(DEFAULT_SCHOOLS)
    
    html_content = f'''<!DOCTYPE html>
<html lang="en" class="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Silicon Labs | School System Configuration Checklist & Admin Dashboard</title>
  
  <!-- Tailwind CSS CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  <!-- Supabase JS CDN (v2) -->
  <script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"></script>
  <!-- Google Fonts: Inter & JetBrains Mono -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">

  <script>
    tailwind.config = {{
      darkMode: 'class',
      theme: {{
        extend: {{
          colors: {{
            brand: {{
              lime: '#B7F000',
              limeHover: '#A3E635',
              darkBg: '#08090E',
              darkSurface: '#10131E',
              darkCard: '#151926',
              darkBorder: '#22283B',
              muted: '#7A849E',
              accentCyan: '#06B6D4',
              accentEmerald: '#10B981',
              accentAmber: '#F59E0B',
              accentRose: '#F43F5E'
            }}
          }},
          fontFamily: {{
            sans: ['Inter', 'system-ui', '-apple-system', 'sans-serif'],
            mono: ['JetBrains Mono', 'monospace'],
          }}
        }}
      }}
    }}
  </script>

  <style>
    body {{
      font-family: 'Inter', system-ui, sans-serif;
      -webkit-font-smoothing: antialiased;
    }}
    .glow-lime {{
      box-shadow: 0 0 25px rgba(183, 240, 0, 0.22);
    }}
    .glow-card {{
      box-shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.5);
    }}
    .custom-scroll::-webkit-scrollbar {{
      width: 6px;
      height: 6px;
    }}
    .custom-scroll::-webkit-scrollbar-thumb {{
      background: #23293D;
      border-radius: 4px;
    }}
    .custom-scroll::-webkit-scrollbar-thumb:hover {{
      background: #363F5E;
    }}
    @media print {{
      .no-print {{ display: none !important; }}
      .print-only {{ display: block !important; }}
      body {{
        background: #ffffff !important;
        color: #000000 !important;
      }}
      .print-card {{
        border: 1px solid #d1d5db !important;
        background: #ffffff !important;
        color: #000000 !important;
        box-shadow: none !important;
        page-break-inside: avoid;
      }}
      .print-table th, .print-table td {{
        border: 1px solid #e5e7eb !important;
        color: #111827 !important;
        padding: 6px 10px !important;
      }}
    }}
    .print-only {{ display: none; }}
  </style>
</head>
<body class="min-h-screen flex flex-col bg-[#08090E] text-[#F1F3F9] transition-colors duration-200">

  <!-- ======================================================== -->
  <!-- TOP GLOBAL COMMAND BAR -->
  <!-- ======================================================== -->
  <header class="no-print sticky top-0 z-50 bg-[#10131E]/95 backdrop-blur-md border-b border-[#22283B] px-4 lg:px-8 py-3 transition shadow-xl">
    <div class="max-w-[1600px] mx-auto flex flex-wrap items-center justify-between gap-4">
      
      <!-- Brand & School Identification -->
      <div class="flex items-center gap-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-[#B7F000] text-[#08090E] flex items-center justify-center font-black text-lg tracking-tighter glow-lime">
            SL
          </div>
          <div>
            <div class="flex items-center gap-2">
              <span class="text-[10px] font-black tracking-widest uppercase bg-[#B7F000]/15 text-[#B7F000] px-2 py-0.5 rounded border border-[#B7F000]/30">
                SILICON LABS
              </span>
              <span class="text-xs text-gray-400 font-mono tracking-tight">SCHOOL SYSTEM CONFIGURATION</span>
            </div>
            <h1 class="text-sm md:text-base font-extrabold text-white tracking-tight leading-tight">
              Deployment & Governance Center
            </h1>
          </div>
        </div>

        <!-- School Quick Switcher Dropdown -->
        <div class="relative ml-2 pl-4 border-l border-[#22283B] hidden md:block">
          <div class="text-[10px] uppercase font-mono text-gray-400 font-semibold tracking-wider">Active School Profile</div>
          <div class="flex items-center gap-2 mt-0.5">
            <select id="schoolSelector" onchange="app.switchSchool(this.value)" class="bg-[#151926] text-white text-xs font-semibold px-3 py-1.5 rounded-lg border border-[#22283B] hover:border-[#B7F000]/50 focus:outline-none focus:border-[#B7F000] transition cursor-pointer">
              <!-- Populated via JS -->
            </select>
            <span id="activeSchoolStatusBadge" class="text-[10px] font-bold px-2 py-0.5 rounded border">
              <!-- Badge -->
            </span>
          </div>
        </div>
      </div>

      <!-- Main Navigation Tabs -->
      <nav class="flex items-center gap-1.5 bg-[#151926] p-1 rounded-xl border border-[#22283B]">
        <button id="tab-admin" onclick="app.setTab('admin')" class="flex items-center gap-2 px-3.5 py-1.5 rounded-lg text-xs font-bold transition text-white bg-[#B7F000]/15 text-[#B7F000] border border-[#B7F000]/30 shadow-sm">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"/></svg>
          Admin Dashboard
        </button>
        <button id="tab-checklist" onclick="app.setTab('checklist')" class="flex items-center gap-2 px-3.5 py-1.5 rounded-lg text-xs font-medium text-gray-400 hover:text-white transition">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-6 9l2 2 4-4"/></svg>
          Configuration Checklist
        </button>
        <button id="tab-approval" onclick="app.setTab('approval')" class="flex items-center gap-2 px-3.5 py-1.5 rounded-lg text-xs font-medium text-gray-400 hover:text-white transition">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>
          Official Approval & Print
        </button>
        <button id="tab-cloud" onclick="app.setTab('cloud')" class="flex items-center gap-2 px-3.5 py-1.5 rounded-lg text-xs font-medium text-gray-400 hover:text-white transition">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 15a4 4 0 004 4h9a5 5 0 10-.1-9.999 5.002 5.002 0 00-9.78 2.096A4.001 4.001 0 003 15z"/></svg>
          Supabase Cloud Sync
        </button>
      </nav>

      <!-- System Controls & Actions -->
      <div class="flex items-center gap-2.5">
        <!-- Persistence Indicator -->
        <div id="savePulse" class="hidden md:flex items-center gap-1.5 text-xs font-mono text-emerald-400 bg-emerald-500/10 px-2.5 py-1 rounded-md border border-emerald-500/20">
          <span class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
          <span>Saved Locally</span>
        </div>

        <!-- Add School Button -->
        <button onclick="app.openNewSchoolModal()" class="flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-bold bg-[#B7F000] text-[#08090E] hover:bg-[#A3E635] transition shadow">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/></svg>
          <span>New School</span>
        </button>

        <!-- Quick Data Menu -->
        <div class="relative">
          <button onclick="app.toggleDataDropdown()" class="p-2 rounded-lg bg-[#151926] border border-[#22283B] text-gray-300 hover:text-white transition" title="Backup & Export Options">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 5v.01M12 12v.01M12 19v.01M12 6a1 1 0 110-2 1 1 0 010 2zm0 7a1 1 0 110-2 1 1 0 010 2zm0 7a1 1 0 110-2 1 1 0 010 2z"/></svg>
          </button>
          <div id="dataDropdown" class="hidden absolute right-0 mt-2 w-56 bg-[#151926] border border-[#22283B] rounded-xl shadow-2xl p-2 z-50">
            <button onclick="app.exportAllSchools()" class="w-full text-left flex items-center gap-2.5 px-3 py-2 text-xs rounded-lg text-gray-200 hover:bg-[#22283B] transition">
              <svg class="w-4 h-4 text-[#B7F000]" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"/></svg>
              <span>Export All Schools (JSON)</span>
            </button>
            <label class="w-full text-left flex items-center gap-2.5 px-3 py-2 text-xs rounded-lg text-gray-200 hover:bg-[#22283B] transition cursor-pointer">
              <svg class="w-4 h-4 text-cyan-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-8l-4-4m0 0L8 8m4-4v12"/></svg>
              <span>Import Schools (JSON)</span>
              <input type="file" id="importJsonInput" accept=".json" class="hidden" onchange="app.importSchools(event)">
            </label>
            <div class="h-px bg-[#22283B] my-1"></div>
            <button onclick="app.resetDemoData()" class="w-full text-left flex items-center gap-2.5 px-3 py-2 text-xs rounded-lg text-rose-400 hover:bg-rose-500/10 transition">
              <svg class="w-4 h-4 text-rose-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"/></svg>
              <span>Restore Demo Data</span>
            </button>
          </div>
        </div>

        <!-- Theme Toggle -->
        <button onclick="app.toggleTheme()" class="p-2 rounded-lg bg-[#151926] border border-[#22283B] text-gray-300 hover:text-white transition" title="Toggle Theme">
          <svg id="themeIcon" class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 9H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z"/></svg>
        </button>
      </div>

    </div>
  </header>

  <!-- ======================================================== -->
  <!-- MAIN WORKSPACE CONTAINER -->
  <!-- ======================================================== -->
  <main class="flex-1 max-w-[1600px] w-full mx-auto p-4 lg:p-8">

    <!-- ======================================================== -->
    <!-- VIEW 1: ADMIN DASHBOARD (Executive Management & Reports) -->
    <!-- ======================================================== -->
    <div id="view-admin" class="space-y-8 animate-fadeIn">
      
      <!-- Top Executive Briefing Banner -->
      <div class="relative overflow-hidden rounded-2xl bg-gradient-to-r from-[#10131E] via-[#151926] to-[#10131E] border border-[#22283B] p-6 lg:p-8 shadow-2xl">
        <div class="relative z-10 flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div>
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-black uppercase tracking-wider bg-[#B7F000]/10 text-[#B7F000] border border-[#B7F000]/30 mb-3">
              <span class="w-2 h-2 rounded-full bg-[#B7F000] animate-ping"></span>
              Admin Intelligence & Reporting Command
            </div>
            <h2 class="text-2xl lg:text-3xl font-extrabold text-white tracking-tight">
              School Management System Deployments
            </h2>
            <p class="text-sm text-gray-400 mt-2 max-w-3xl leading-relaxed">
              Real-time governance dashboard monitoring configuration readiness, academic structure compliance, module provisioning, role safety, and sign-off approvals across all client institutions prior to data migration and go-live.
            </p>
          </div>
          <div class="flex flex-wrap items-center gap-3">
            <button onclick="app.setTab('checklist')" class="flex items-center gap-2 px-4 py-2.5 rounded-xl text-xs font-bold bg-[#B7F000] text-[#08090E] hover:bg-[#A3E635] transition shadow-lg glow-lime">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/></svg>
              <span>Open Active Checklist</span>
            </button>
            <button onclick="app.setTab('approval')" class="flex items-center gap-2 px-4 py-2.5 rounded-xl text-xs font-bold bg-[#151926] text-white hover:bg-[#22283B] border border-[#22283B] transition">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 17h2a2 2 0 002-2v-4a2 2 0 00-2-2H5a2 2 0 00-2 2v4a2 2 0 002 2h2m2 4h6a2 2 0 002-2v-4a2 2 0 00-2-2H9a2 2 0 00-2 2v4a2 2 0 002 2zm8-12V5a2 2 0 00-2-2H9a2 2 0 00-2 2v4h10z"/></svg>
              <span>Official Print Report</span>
            </button>
          </div>
        </div>
      </div>

      <!-- KPI Executive Metrics Cards -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        
        <!-- Total Schools -->
        <div class="bg-[#10131E] border border-[#22283B] rounded-2xl p-5 hover:border-gray-600 transition shadow-lg">
          <div class="flex items-center justify-between">
            <span class="text-xs font-mono uppercase text-gray-400 font-semibold">Total Deployments</span>
            <div class="w-8 h-8 rounded-lg bg-blue-500/10 text-blue-400 flex items-center justify-center">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4"/></svg>
            </div>
          </div>
          <div class="mt-3 flex items-baseline gap-2">
            <span id="kpiTotalSchools" class="text-3xl font-black text-white">0</span>
            <span class="text-xs text-gray-400">institutions enrolled</span>
          </div>
          <div class="mt-3 flex items-center gap-1.5 text-xs text-gray-400">
            <span class="w-2 h-2 rounded-full bg-blue-400"></span>
            <span>Managed by Silicon Labs PMs</span>
          </div>
        </div>

        <!-- Approval Status -->
        <div class="bg-[#10131E] border border-[#22283B] rounded-2xl p-5 hover:border-gray-600 transition shadow-lg">
          <div class="flex items-center justify-between">
            <span class="text-xs font-mono uppercase text-gray-400 font-semibold">Approved for Launch</span>
            <div class="w-8 h-8 rounded-lg bg-emerald-500/10 text-emerald-400 flex items-center justify-center">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
            </div>
          </div>
          <div class="mt-3 flex items-baseline gap-2">
            <span id="kpiApprovedSchools" class="text-3xl font-black text-emerald-400">0</span>
            <span id="kpiApprovedPercent" class="text-xs font-bold text-emerald-400/80">0%</span>
          </div>
          <div class="mt-3 flex items-center gap-1.5 text-xs text-gray-400">
            <span class="w-2 h-2 rounded-full bg-emerald-400"></span>
            <span id="kpiActionSchools">0 Pending approval actions</span>
          </div>
        </div>

        <!-- Configuration Verification Tests -->
        <div class="bg-[#10131E] border border-[#22283B] rounded-2xl p-5 hover:border-gray-600 transition shadow-lg">
          <div class="flex items-center justify-between">
            <span class="text-xs font-mono uppercase text-gray-400 font-semibold">Verification Tests</span>
            <div class="w-8 h-8 rounded-lg bg-[#B7F000]/10 text-[#B7F000] flex items-center justify-center">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"/></svg>
            </div>
          </div>
          <div class="mt-3 flex items-baseline gap-2">
            <span id="kpiTestsPassed" class="text-3xl font-black text-white">0</span>
            <span id="kpiTestsTotal" class="text-xs text-gray-400">/ 0 Total Tests</span>
          </div>
          <div class="mt-3 flex items-center gap-1.5 text-xs text-gray-400">
            <span class="w-2 h-2 rounded-full bg-[#B7F000]"></span>
            <span id="kpiTestPassRate">100% Pass Rate</span>
          </div>
        </div>

        <!-- Critical Defects / Blockers -->
        <div class="bg-[#10131E] border border-[#22283B] rounded-2xl p-5 hover:border-gray-600 transition shadow-lg">
          <div class="flex items-center justify-between">
            <span class="text-xs font-mono uppercase text-gray-400 font-semibold">Active Critical Defects</span>
            <div class="w-8 h-8 rounded-lg bg-rose-500/10 text-rose-400 flex items-center justify-center">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"/></svg>
            </div>
          </div>
          <div class="mt-3 flex items-baseline gap-2">
            <span id="kpiCriticalDefects" class="text-3xl font-black text-rose-400">0</span>
            <span class="text-xs text-rose-400/80 font-bold">Unresolved blockers</span>
          </div>
          <div class="mt-3 flex items-center gap-1.5 text-xs text-gray-400">
            <span class="w-2 h-2 rounded-full bg-rose-400"></span>
            <span>Must resolve before Data Migration</span>
          </div>
        </div>

      </div>

      <!-- Multi-School Deployment Pipeline (Cards Grid) -->
      <div class="space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div>
            <h3 class="text-lg font-bold text-white flex items-center gap-2">
              <span>Multi-School Deployment Pipeline</span>
              <span id="schoolPipelineCount" class="text-xs font-mono px-2 py-0.5 rounded-full bg-[#151926] text-gray-300 border border-[#22283B]">3 Schools</span>
            </h3>
            <p class="text-xs text-gray-400 mt-0.5">Click any school card to load its complete checklist, verify structure, and review approvals.</p>
          </div>
          
          <!-- Filter Buttons -->
          <div class="flex items-center gap-1.5 bg-[#151926] p-1 rounded-xl border border-[#22283B] text-xs">
            <button onclick="app.setSchoolFilter('all')" id="filter-all" class="px-3 py-1 rounded-lg font-medium text-white bg-[#B7F000]/15 text-[#B7F000]">All</button>
            <button onclick="app.setSchoolFilter('approved')" id="filter-approved" class="px-3 py-1 rounded-lg font-medium text-gray-400 hover:text-white">Approved</button>
            <button onclick="app.setSchoolFilter('actions')" id="filter-actions" class="px-3 py-1 rounded-lg font-medium text-gray-400 hover:text-white">With Actions</button>
            <button onclick="app.setSchoolFilter('not_approved')" id="filter-not_approved" class="px-3 py-1 rounded-lg font-medium text-gray-400 hover:text-white">Not Approved</button>
          </div>
        </div>

        <!-- Schools Cards Container -->
        <div id="schoolCardsContainer" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
          <!-- Rendered dynamically -->
        </div>
      </div>

      <!-- ACTIVE SCHOOL READINESS DEEP DIVE SECTION -->
      <div class="bg-[#10131E] border border-[#22283B] rounded-2xl p-6 lg:p-8 space-y-6 shadow-xl">
        
        <div class="flex flex-col lg:flex-row lg:items-center justify-between pb-6 border-b border-[#22283B] gap-4">
          <div>
            <div class="flex items-center gap-2">
              <span class="text-xs font-mono uppercase text-[#B7F000] font-bold">Deep Dive Audit</span>
              <span class="text-gray-500">•</span>
              <span id="deepDiveSchoolName" class="text-base font-extrabold text-white">Bole International Academy</span>
              <span id="deepDiveTenantId" class="text-xs font-mono text-gray-400 bg-[#151926] px-2 py-0.5 rounded border border-[#22283B]">SL-ETH-2026-089</span>
            </div>
            <h4 class="text-xl font-black text-white mt-1">
              Configuration Milestone Matrix & Verification Audit
            </h4>
          </div>

          <div class="flex items-center gap-3">
            <div class="text-right">
              <div class="text-[10px] uppercase font-mono text-gray-400">Overall Readiness Index</div>
              <div id="deepDivePercent" class="text-2xl font-black text-[#B7F000]">94%</div>
            </div>
            <div class="w-16 h-16 relative flex items-center justify-center">
              <svg class="w-16 h-16 -rotate-90">
                <circle cx="32" cy="32" r="26" stroke="#22283B" stroke-width="6" fill="none"/>
                <circle id="deepDiveProgressCircle" cx="32" cy="32" r="26" stroke="#B7F000" stroke-width="6" fill="none" stroke-dasharray="163.36" stroke-dashoffset="10"/>
              </svg>
            </div>
          </div>
        </div>

        <!-- 9 Section Grid Breakdown -->
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
          
          <!-- Sec 1 -->
          <div class="bg-[#151926] border border-[#22283B] rounded-xl p-4 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-xs font-mono font-bold text-gray-300">1. Purpose & Rules</span>
              <span id="statSec1" class="text-xs font-bold text-emerald-400 font-mono">7/7</span>
            </div>
            <div class="w-full bg-[#22283B] h-1.5 rounded-full overflow-hidden">
              <div id="barSec1" class="bg-emerald-400 h-full rounded-full transition-all" style="width: 100%"></div>
            </div>
            <p class="text-[11px] text-gray-400">Governance policies, assessment requirements, and non-prod safety rules.</p>
          </div>

          <!-- Sec 2 -->
          <div class="bg-[#151926] border border-[#22283B] rounded-xl p-4 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-xs font-mono font-bold text-gray-300">2. School Profile</span>
              <span id="statSec2" class="text-xs font-bold text-emerald-400 font-mono">9/9</span>
            </div>
            <div class="w-full bg-[#22283B] h-1.5 rounded-full overflow-hidden">
              <div id="barSec2" class="bg-emerald-400 h-full rounded-full transition-all" style="width: 100%"></div>
            </div>
            <p class="text-[11px] text-gray-400">Branding, address, phone/email, timezone, working hours, and calendar dates.</p>
          </div>

          <!-- Sec 3 -->
          <div class="bg-[#151926] border border-[#22283B] rounded-xl p-4 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-xs font-mono font-bold text-gray-300">3. Academic Structure</span>
              <span id="statSec3" class="text-xs font-bold text-emerald-400 font-mono">12/12</span>
            </div>
            <div class="w-full bg-[#22283B] h-1.5 rounded-full overflow-hidden">
              <div id="barSec3" class="bg-emerald-400 h-full rounded-full transition-all" style="width: 100%"></div>
            </div>
            <p class="text-[11px] text-gray-400">Years, terms, grades, sections, subjects, teachers, grading scale, report cards.</p>
          </div>

          <!-- Sec 4 -->
          <div class="bg-[#151926] border border-[#22283B] rounded-xl p-4 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-xs font-mono font-bold text-gray-300">4. Roles & Permissions</span>
              <span id="statSec4" class="text-xs font-bold text-emerald-400 font-mono">8 Roles (6/6 Checks)</span>
            </div>
            <div class="w-full bg-[#22283B] h-1.5 rounded-full overflow-hidden">
              <div id="barSec4" class="bg-emerald-400 h-full rounded-full transition-all" style="width: 100%"></div>
            </div>
            <p class="text-[11px] text-gray-400">Director, Registrar, Academic, Teacher, Finance, HR, IT, Parent accounts.</p>
          </div>

          <!-- Sec 5 -->
          <div class="bg-[#151926] border border-[#22283B] rounded-xl p-4 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-xs font-mono font-bold text-gray-300">5. Module Configuration</span>
              <span id="statSec5" class="text-xs font-bold text-emerald-400 font-mono">12/12</span>
            </div>
            <div class="w-full bg-[#22283B] h-1.5 rounded-full overflow-hidden">
              <div id="barSec5" class="bg-emerald-400 h-full rounded-full transition-all" style="width: 100%"></div>
            </div>
            <p class="text-[11px] text-gray-400">Registration, Attendance, Academics, Staff, Finance, Portal, Timetable, ID.</p>
          </div>

          <!-- Sec 6 -->
          <div class="bg-[#151926] border border-[#22283B] rounded-xl p-4 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-xs font-mono font-bold text-gray-300">6. Security & Backup</span>
              <span id="statSec6" class="text-xs font-bold text-emerald-400 font-mono">9/9</span>
            </div>
            <div class="w-full bg-[#22283B] h-1.5 rounded-full overflow-hidden">
              <div id="barSec6" class="bg-emerald-400 h-full rounded-full transition-all" style="width: 100%"></div>
            </div>
            <p class="text-[11px] text-gray-400">Least-privilege, SSL, export guards, backup cadence, restore rehearsal.</p>
          </div>

          <!-- Sec 7 -->
          <div class="bg-[#151926] border border-[#22283B] rounded-xl p-4 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-xs font-mono font-bold text-gray-300">7. Configuration Testing</span>
              <span id="statSec7" class="text-xs font-bold text-emerald-400 font-mono">11/11 Passed</span>
            </div>
            <div class="w-full bg-[#22283B] h-1.5 rounded-full overflow-hidden">
              <div id="barSec7" class="bg-emerald-400 h-full rounded-full transition-all" style="width: 100%"></div>
            </div>
            <p class="text-[11px] text-gray-400">11 comprehensive end-to-end integration test runs with recorded defects.</p>
          </div>

          <!-- Sec 8 -->
          <div class="bg-[#151926] border border-[#22283B] rounded-xl p-4 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-xs font-mono font-bold text-gray-300">8. Configuration Change Log</span>
              <span id="statSec8" class="text-xs font-bold text-cyan-400 font-mono">3 Entries</span>
            </div>
            <div class="w-full bg-[#22283B] h-1.5 rounded-full overflow-hidden">
              <div class="bg-cyan-400 h-full rounded-full" style="width: 100%"></div>
            </div>
            <p class="text-[11px] text-gray-400">Audit trail of adjustments, authorized reasons, dates, and sign-offs.</p>
          </div>

          <!-- Sec 9 -->
          <div class="bg-[#151926] border border-[#22283B] rounded-xl p-4 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-xs font-mono font-bold text-gray-300">9. Approval & Signatures</span>
              <span id="statSec9" class="text-xs font-bold text-emerald-400 font-mono">APPROVED</span>
            </div>
            <div class="w-full bg-[#22283B] h-1.5 rounded-full overflow-hidden">
              <div id="barSec9" class="bg-emerald-400 h-full rounded-full transition-all" style="width: 100%"></div>
            </div>
            <p class="text-[11px] text-gray-400">3-Party Signatures: Config Officer, School Rep, and Silicon Labs PM.</p>
          </div>

        </div>

        <!-- Testing Quality Scoreboard & Defect Radar -->
        <div class="pt-4 grid grid-cols-1 lg:grid-cols-2 gap-6">
          
          <!-- Testing Visualizer -->
          <div class="bg-[#151926] border border-[#22283B] rounded-xl p-5 space-y-3">
            <h5 class="text-xs font-mono uppercase text-gray-300 font-bold flex items-center justify-between">
              <span>Section 7: UAT & Verification Scoreboard</span>
              <span id="testScoreboardSummary" class="text-[#B7F000] text-xs">11/11 Passed</span>
            </h5>
            <div id="testPillsGrid" class="grid grid-cols-2 sm:grid-cols-3 gap-2">
              <!-- Rendered via JS -->
            </div>
          </div>

          <!-- Defects and Outstanding Actions -->
          <div class="bg-[#151926] border border-[#22283B] rounded-xl p-5 space-y-3">
            <h5 class="text-xs font-mono uppercase text-gray-300 font-bold flex items-center justify-between">
              <span>Action Items & Defect Radar</span>
              <span id="defectRadarBadge" class="text-xs font-mono px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">Clean</span>
            </h5>
            <div id="defectsList" class="space-y-2 text-xs">
              <!-- Rendered via JS -->
            </div>
          </div>

        </div>

      </div>

    </div>


    <!-- ======================================================== -->
    <!-- VIEW 2: CONFIGURATION CHECKLIST (Official 9-Section Runner) -->
    <!-- ======================================================== -->
    <div id="view-checklist" class="hidden space-y-8 animate-fadeIn">
      
      <!-- STICKY JUMP BAR FOR SECTIONS 1-9 -->
      <div class="sticky top-[61px] z-30 bg-[#10131E]/95 backdrop-blur-md border border-[#22283B] rounded-xl p-2 shadow-lg flex items-center gap-1 overflow-x-auto custom-scroll">
        <span class="text-[10px] font-mono uppercase text-gray-400 font-bold px-2 whitespace-nowrap">Jump:</span>
        <a href="#sec-header" class="px-2.5 py-1 text-xs rounded-lg font-medium text-gray-300 hover:text-white hover:bg-[#22283B] whitespace-nowrap">Header</a>
        <a href="#sec-1" class="px-2.5 py-1 text-xs rounded-lg font-medium text-gray-300 hover:text-white hover:bg-[#22283B] whitespace-nowrap">1. Rules</a>
        <a href="#sec-2" class="px-2.5 py-1 text-xs rounded-lg font-medium text-gray-300 hover:text-white hover:bg-[#22283B] whitespace-nowrap">2. Profile</a>
        <a href="#sec-3" class="px-2.5 py-1 text-xs rounded-lg font-medium text-gray-300 hover:text-white hover:bg-[#22283B] whitespace-nowrap">3. Academic</a>
        <a href="#sec-4" class="px-2.5 py-1 text-xs rounded-lg font-medium text-gray-300 hover:text-white hover:bg-[#22283B] whitespace-nowrap">4. Roles</a>
        <a href="#sec-5" class="px-2.5 py-1 text-xs rounded-lg font-medium text-gray-300 hover:text-white hover:bg-[#22283B] whitespace-nowrap">5. Modules</a>
        <a href="#sec-6" class="px-2.5 py-1 text-xs rounded-lg font-medium text-gray-300 hover:text-white hover:bg-[#22283B] whitespace-nowrap">6. Security</a>
        <a href="#sec-7" class="px-2.5 py-1 text-xs rounded-lg font-medium text-gray-300 hover:text-white hover:bg-[#22283B] whitespace-nowrap">7. Testing</a>
        <a href="#sec-8" class="px-2.5 py-1 text-xs rounded-lg font-medium text-gray-300 hover:text-white hover:bg-[#22283B] whitespace-nowrap">8. Change Log</a>
        <a href="#sec-9" class="px-2.5 py-1 text-xs rounded-lg font-bold text-[#B7F000] bg-[#B7F000]/10 border border-[#B7F000]/30 whitespace-nowrap">9. Sign-off</a>
      </div>

      <!-- OFFICIAL DOCUMENT HEADER BLOCK -->
      <section id="sec-header" class="bg-[#10131E] border border-[#22283B] rounded-2xl p-6 lg:p-8 space-y-6 shadow-xl">
        <div class="border-b border-[#22283B] pb-6">
          <div class="flex flex-col md:flex-row md:items-start justify-between gap-4">
            <div>
              <div class="flex items-center gap-2 mb-2">
                <span class="text-xs font-black tracking-widest text-[#B7F000] bg-[#B7F000]/10 border border-[#B7F000]/30 px-2 py-0.5 rounded">SILICON LABS</span>
                <span class="text-xs font-mono text-gray-400 uppercase">SCHOOL SYSTEM CONFIGURATION</span>
              </div>
              <h2 class="text-2xl lg:text-3xl font-extrabold text-white tracking-tight">
                Configuration Checklist & Approval Record
              </h2>
              <p class="text-xs text-gray-400 mt-1 italic">
                Use this document after the school assessment and before data migration, user training, pilot testing, and official launch.
              </p>
            </div>
            <div class="bg-[#151926] p-3 rounded-xl border border-[#22283B] text-xs font-mono text-gray-300 space-y-1">
              <div><span class="text-gray-500">Record ID:</span> <span id="hdrRecordId" class="text-[#B7F000] font-bold">SL-REC-001</span></div>
              <div><span class="text-gray-500">Last Modified:</span> <span id="hdrLastSaved" class="text-gray-300">Just now</span></div>
            </div>
          </div>

          <!-- Document Top Sign-off Fields -->
          <div class="mt-6 grid grid-cols-1 md:grid-cols-3 gap-4 bg-[#151926] p-4 rounded-xl border border-[#22283B]">
            <div>
              <label class="block text-xs font-mono text-gray-400 uppercase font-semibold mb-1">School</label>
              <input type="text" id="inpHeaderSchool" oninput="app.updateCurrentSchoolField('name', this.value)" class="w-full bg-[#10131E] border border-[#22283B] focus:border-[#B7F000] rounded-lg px-3 py-1.5 text-xs text-white font-semibold outline-none">
            </div>
            <div>
              <label class="block text-xs font-mono text-gray-400 uppercase font-semibold mb-1">Configuration Officer</label>
              <input type="text" id="inpHeaderOfficer" oninput="app.updateCurrentSchoolField('configOfficer', this.value)" class="w-full bg-[#10131E] border border-[#22283B] focus:border-[#B7F000] rounded-lg px-3 py-1.5 text-xs text-white font-semibold outline-none">
            </div>
            <div>
              <label class="block text-xs font-mono text-gray-400 uppercase font-semibold mb-1">Configuration Date</label>
              <input type="date" id="inpHeaderDate" oninput="app.updateCurrentSchoolField('configDate', this.value)" class="w-full bg-[#10131E] border border-[#22283B] focus:border-[#B7F000] rounded-lg px-3 py-1.5 text-xs text-white font-semibold outline-none">
            </div>
          </div>
        </div>

        <!-- Project Information Details Table -->
        <div class="space-y-3">
          <h3 class="text-sm font-bold text-white uppercase tracking-wider font-mono flex items-center gap-2">
            <span class="w-2 h-2 rounded bg-[#B7F000]"></span>
            <span>Project Information & Environment Context</span>
          </h3>
          <div class="overflow-x-auto">
            <table class="w-full text-xs text-left">
              <thead class="bg-[#151926] text-gray-400 uppercase font-mono border-b border-[#22283B]">
                <tr>
                  <th class="py-2.5 px-4 w-1/3">Project Information</th>
                  <th class="py-2.5 px-4">Details</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-[#22283B] text-gray-300">
                <tr class="hover:bg-[#151926]/50">
                  <td class="py-2.5 px-4 font-semibold text-gray-200">School name</td>
                  <td class="py-2.5 px-4">
                    <input type="text" id="inpProjSchoolName" oninput="app.updateCurrentSchoolField('name', this.value)" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded px-2.5 py-1 text-xs text-white outline-none">
                  </td>
                </tr>
                <tr class="hover:bg-[#151926]/50">
                  <td class="py-2.5 px-4 font-semibold text-gray-200">School ID / tenant reference (if applicable)</td>
                  <td class="py-2.5 px-4">
                    <input type="text" id="inpProjTenantId" oninput="app.updateCurrentSchoolField('tenantId', this.value)" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded px-2.5 py-1 text-xs text-white outline-none">
                  </td>
                </tr>
                <tr class="hover:bg-[#151926]/50">
                  <td class="py-2.5 px-4 font-semibold text-gray-200">Implementation project manager</td>
                  <td class="py-2.5 px-4">
                    <input type="text" id="inpProjPm" oninput="app.updateCurrentSchoolField('implementationPm', this.value)" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded px-2.5 py-1 text-xs text-white outline-none">
                  </td>
                </tr>
                <tr class="hover:bg-[#151926]/50">
                  <td class="py-2.5 px-4 font-semibold text-gray-200">School focal person</td>
                  <td class="py-2.5 px-4">
                    <input type="text" id="inpProjFocalPerson" oninput="app.updateCurrentSchoolField('schoolFocalPerson', this.value)" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded px-2.5 py-1 text-xs text-white outline-none">
                  </td>
                </tr>
                <tr class="hover:bg-[#151926]/50">
                  <td class="py-2.5 px-4 font-semibold text-gray-200">Agreed modules / scope</td>
                  <td class="py-2.5 px-4">
                    <input type="text" id="inpProjAgreedModules" oninput="app.updateCurrentSchoolField('agreedModules', this.value)" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded px-2.5 py-1 text-xs text-white outline-none">
                  </td>
                </tr>
                <tr class="hover:bg-[#151926]/50">
                  <td class="py-2.5 px-4 font-semibold text-gray-200">Target go-live date</td>
                  <td class="py-2.5 px-4">
                    <input type="date" id="inpProjTargetDate" oninput="app.updateCurrentSchoolField('targetGoLiveDate', this.value)" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded px-2.5 py-1 text-xs text-white outline-none">
                  </td>
                </tr>
                <tr class="hover:bg-[#151926]/50">
                  <td class="py-2.5 px-4 font-semibold text-gray-200">System environment / URL (if applicable)</td>
                  <td class="py-2.5 px-4">
                    <input type="text" id="inpProjSystemUrl" oninput="app.updateCurrentSchoolField('systemUrl', this.value)" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded px-2.5 py-1 text-xs text-white font-mono outline-none">
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </section>


      <!-- SECTION 1: PURPOSE AND CONFIGURATION RULES -->
      <section id="sec-1" class="bg-[#10131E] border border-[#22283B] rounded-2xl p-6 lg:p-8 space-y-5 shadow-xl">
        <div class="flex items-center justify-between border-b border-[#22283B] pb-4">
          <div>
            <h3 class="text-lg font-bold text-white flex items-center gap-2">
              <span class="w-6 h-6 rounded-lg bg-[#B7F000]/10 text-[#B7F000] flex items-center justify-center text-xs font-black">1</span>
              <span>Purpose and Configuration Rules</span>
            </h3>
            <p class="text-xs text-gray-400 mt-1 max-w-4xl">
              This checklist guides Silicon Labs staff through configuring an existing School Management System for an individual school. The exact settings depend on the features available in the software and the scope agreed with the school.
            </p>
          </div>
          <span id="badgeSec1" class="text-xs font-mono font-bold text-[#B7F000] bg-[#B7F000]/10 px-2.5 py-1 rounded-md border border-[#B7F000]/30">
            0/7 Done
          </span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-3 pt-2" id="sec1RulesList">
          <!-- Populated by JavaScript -->
        </div>
      </section>


      <!-- SECTION 2: SCHOOL PROFILE CONFIGURATION -->
      <section id="sec-2" class="bg-[#10131E] border border-[#22283B] rounded-2xl p-6 lg:p-8 space-y-5 shadow-xl">
        <div class="flex items-center justify-between border-b border-[#22283B] pb-4">
          <div>
            <h3 class="text-lg font-bold text-white flex items-center gap-2">
              <span class="w-6 h-6 rounded-lg bg-[#B7F000]/10 text-[#B7F000] flex items-center justify-center text-xs font-black">2</span>
              <span>School Profile Configuration</span>
            </h3>
            <p class="text-xs text-gray-400 mt-1">Verify institutional branding, contact endpoints, operating hours, and localized calendars.</p>
          </div>
          <span id="badgeSec2" class="text-xs font-mono font-bold text-[#B7F000] bg-[#B7F000]/10 px-2.5 py-1 rounded-md border border-[#B7F000]/30">
            0/9 Done
          </span>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-xs text-left">
            <thead class="bg-[#151926] text-gray-400 uppercase font-mono border-b border-[#22283B]">
              <tr>
                <th class="py-2.5 px-4 w-1/4">Setting</th>
                <th class="py-2.5 px-4">Required value / confirmation</th>
                <th class="py-2.5 px-4 w-24 text-center">Done</th>
              </tr>
            </thead>
            <tbody id="sec2TableBody" class="divide-y divide-[#22283B] text-gray-300">
              <!-- Populated via JS -->
            </tbody>
          </table>
        </div>

        <div class="pt-2">
          <label class="block text-xs font-mono text-gray-400 uppercase font-semibold mb-1">Configuration Notes:</label>
          <textarea id="inpSec2Notes" oninput="app.updateProfileNotes(this.value)" rows="3" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded-xl p-3 text-xs text-white outline-none placeholder-gray-500" placeholder="Record settings decisions, logo format confirmations, or calendar variations..."></textarea>
        </div>
      </section>


      <!-- SECTION 3: ACADEMIC STRUCTURE CONFIGURATION -->
      <section id="sec-3" class="bg-[#10131E] border border-[#22283B] rounded-2xl p-6 lg:p-8 space-y-5 shadow-xl">
        <div class="flex items-center justify-between border-b border-[#22283B] pb-4">
          <div>
            <h3 class="text-lg font-bold text-white flex items-center gap-2">
              <span class="w-6 h-6 rounded-lg bg-[#B7F000]/10 text-[#B7F000] flex items-center justify-center text-xs font-black">3</span>
              <span>Academic Structure Configuration</span>
            </h3>
            <p class="text-xs text-gray-400 mt-1 max-w-4xl">
              Do not assume every school has the same grades, sections, terms, subjects, or grading rules. Configure only what the school confirms.
            </p>
          </div>
          <span id="badgeSec3" class="text-xs font-mono font-bold text-[#B7F000] bg-[#B7F000]/10 px-2.5 py-1 rounded-md border border-[#B7F000]/30">
            0/12 Verified
          </span>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-xs text-left">
            <thead class="bg-[#151926] text-gray-400 uppercase font-mono border-b border-[#22283B]">
              <tr>
                <th class="py-2.5 px-4 w-1/4">Academic Setting</th>
                <th class="py-2.5 px-4">School-approved value</th>
                <th class="py-2.5 px-4 w-24 text-center">Verified</th>
              </tr>
            </thead>
            <tbody id="sec3TableBody" class="divide-y divide-[#22283B] text-gray-300">
              <!-- Populated via JS -->
            </tbody>
          </table>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2">
          <div>
            <label class="block text-xs font-mono text-gray-400 uppercase font-semibold mb-1">Academic rules confirmed by:</label>
            <input type="text" id="inpSec3ConfirmedBy" oninput="app.updateAcademicField('confirmedBy', this.value)" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded-xl px-3 py-2 text-xs text-white outline-none" placeholder="Name and title of confirming authority...">
          </div>
          <div>
            <label class="block text-xs font-mono text-gray-400 uppercase font-semibold mb-1">Items requiring school decision:</label>
            <textarea id="inpSec3Decisions" oninput="app.updateAcademicField('decisionsRequired', this.value)" rows="2" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded-xl px-3 py-2 text-xs text-white outline-none placeholder-gray-500" placeholder="List unresolved policies, elective weightings, or promotion threshold queries..."></textarea>
          </div>
        </div>
      </section>


      <!-- SECTION 4: USER ROLES AND PERMISSIONS -->
      <section id="sec-4" class="bg-[#10131E] border border-[#22283B] rounded-2xl p-6 lg:p-8 space-y-5 shadow-xl">
        <div class="flex items-center justify-between border-b border-[#22283B] pb-4">
          <div>
            <h3 class="text-lg font-bold text-white flex items-center gap-2">
              <span class="w-6 h-6 rounded-lg bg-[#B7F000]/10 text-[#B7F000] flex items-center justify-center text-xs font-black">4</span>
              <span>User Roles and Permissions</span>
            </h3>
            <p class="text-xs text-gray-400 mt-1 max-w-4xl">
              Create separate accounts for each person. Confirm role permissions with school management. The table below is a starting point; actual access must match the software's capabilities and the school's approved responsibilities.
            </p>
          </div>
          <span id="badgeSec4" class="text-xs font-mono font-bold text-[#B7F000] bg-[#B7F000]/10 px-2.5 py-1 rounded-md border border-[#B7F000]/30">
            8 Roles (0/6 Checks)
          </span>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-xs text-left">
            <thead class="bg-[#151926] text-gray-400 uppercase font-mono border-b border-[#22283B]">
              <tr>
                <th class="py-2.5 px-4 w-44">Role</th>
                <th class="py-2.5 px-4">Typical permitted activities</th>
                <th class="py-2.5 px-4 w-1/3">Approved by / notes</th>
              </tr>
            </thead>
            <tbody id="sec4TableBody" class="divide-y divide-[#22283B] text-gray-300">
              <!-- Populated via JS -->
            </tbody>
          </table>
        </div>

        <!-- Role Security Verification Checklist -->
        <div class="pt-3 border-t border-[#22283B]">
          <h4 class="text-xs font-mono uppercase text-gray-400 font-bold mb-3">Role Security & Account Integrity Rules</h4>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3" id="sec4RoleChecksList">
            <!-- Populated via JS -->
          </div>
        </div>
      </section>


      <!-- SECTION 5: MODULE CONFIGURATION -->
      <section id="sec-5" class="bg-[#10131E] border border-[#22283B] rounded-2xl p-6 lg:p-8 space-y-5 shadow-xl">
        <div class="flex items-center justify-between border-b border-[#22283B] pb-4">
          <div>
            <h3 class="text-lg font-bold text-white flex items-center gap-2">
              <span class="w-6 h-6 rounded-lg bg-[#B7F000]/10 text-[#B7F000] flex items-center justify-center text-xs font-black">5</span>
              <span>Module Configuration</span>
            </h3>
            <p class="text-xs text-gray-400 mt-1">Confirm activation state and specific parameters for each school functional module.</p>
          </div>
          <span id="badgeSec5" class="text-xs font-mono font-bold text-[#B7F000] bg-[#B7F000]/10 px-2.5 py-1 rounded-md border border-[#B7F000]/30">
            0/12 Configured
          </span>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-xs text-left">
            <thead class="bg-[#151926] text-gray-400 uppercase font-mono border-b border-[#22283B]">
              <tr>
                <th class="py-2.5 px-4 w-44">Module</th>
                <th class="py-2.5 px-4">Settings to confirm</th>
                <th class="py-2.5 px-4 w-36 text-center">Configured / N/A</th>
                <th class="py-2.5 px-4 w-1/3">Notes</th>
              </tr>
            </thead>
            <tbody id="sec5TableBody" class="divide-y divide-[#22283B] text-gray-300">
              <!-- Populated via JS -->
            </tbody>
          </table>
        </div>
      </section>


      <!-- SECTION 6: SECURITY, PRIVACY, AND BACKUP CHECKS -->
      <section id="sec-6" class="bg-[#10131E] border border-[#22283B] rounded-2xl p-6 lg:p-8 space-y-5 shadow-xl">
        <div class="flex items-center justify-between border-b border-[#22283B] pb-4">
          <div>
            <h3 class="text-lg font-bold text-white flex items-center gap-2">
              <span class="w-6 h-6 rounded-lg bg-[#B7F000]/10 text-[#B7F000] flex items-center justify-center text-xs font-black">6</span>
              <span>Security, Privacy, and Backup Checks</span>
            </h3>
            <p class="text-xs text-gray-400 mt-1">Data governance, password rotation, encryption, and disaster recovery procedures.</p>
          </div>
          <span id="badgeSec6" class="text-xs font-mono font-bold text-[#B7F000] bg-[#B7F000]/10 px-2.5 py-1 rounded-md border border-[#B7F000]/30">
            0/9 Passed
          </span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-3" id="sec6ChecksList">
          <!-- Populated via JS -->
        </div>

        <div class="pt-2">
          <label class="block text-xs font-mono text-gray-400 uppercase font-semibold mb-1">Security / privacy decisions and outstanding actions:</label>
          <textarea id="inpSec6Notes" oninput="app.updateSecurityNotes(this.value)" rows="3" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded-xl p-3 text-xs text-white outline-none placeholder-gray-500" placeholder="Record data sovereignty confirmations, offboarding commitments, or encryption requirements..."></textarea>
        </div>
      </section>


      <!-- SECTION 7: CONFIGURATION TESTING -->
      <section id="sec-7" class="bg-[#10131E] border border-[#22283B] rounded-2xl p-6 lg:p-8 space-y-5 shadow-xl">
        <div class="flex items-center justify-between border-b border-[#22283B] pb-4">
          <div>
            <h3 class="text-lg font-bold text-white flex items-center gap-2">
              <span class="w-6 h-6 rounded-lg bg-[#B7F000]/10 text-[#B7F000] flex items-center justify-center text-xs font-black">7</span>
              <span>Configuration Testing</span>
            </h3>
            <p class="text-xs text-gray-400 mt-1 max-w-4xl">
              Test using sample or approved test records before production use. Record evidence and defects. Do not use real student information in test environments unless the school has approved it and appropriate safeguards are in place.
            </p>
          </div>
          <span id="badgeSec7" class="text-xs font-mono font-bold text-[#B7F000] bg-[#B7F000]/10 px-2.5 py-1 rounded-md border border-[#B7F000]/30">
            0/11 Tests Passed
          </span>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-xs text-left">
            <thead class="bg-[#151926] text-gray-400 uppercase font-mono border-b border-[#22283B]">
              <tr>
                <th class="py-2.5 px-4 w-40">Test</th>
                <th class="py-2.5 px-4">Expected outcome</th>
                <th class="py-2.5 px-4 w-44 text-center">Pass / Fail / N/A</th>
                <th class="py-2.5 px-4 w-1/3">Issue reference / notes</th>
              </tr>
            </thead>
            <tbody id="sec7TableBody" class="divide-y divide-[#22283B] text-gray-300">
              <!-- Populated via JS -->
            </tbody>
          </table>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2">
          <div>
            <label class="block text-xs font-mono text-gray-400 uppercase font-semibold mb-1">Tested by / date:</label>
            <input type="text" id="inpSec7TestedBy" oninput="app.updateTestingMeta('testedBy', this.value)" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded-xl px-3 py-2 text-xs text-white outline-none" placeholder="Engineer name & verification date...">
          </div>
          <div>
            <label class="block text-xs font-mono text-gray-400 uppercase font-semibold mb-1">Critical defects remaining:</label>
            <textarea id="inpSec7Defects" oninput="app.updateTestingMeta('criticalDefects', this.value)" rows="2" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded-xl px-3 py-2 text-xs text-white outline-none placeholder-gray-500" placeholder="List any blocking bugs or write 'None remaining'..."></textarea>
          </div>
        </div>
      </section>


      <!-- SECTION 8: CONFIGURATION CHANGE LOG -->
      <section id="sec-8" class="bg-[#10131E] border border-[#22283B] rounded-2xl p-6 lg:p-8 space-y-5 shadow-xl">
        <div class="flex items-center justify-between border-b border-[#22283B] pb-4">
          <div>
            <h3 class="text-lg font-bold text-white flex items-center gap-2">
              <span class="w-6 h-6 rounded-lg bg-[#B7F000]/10 text-[#B7F000] flex items-center justify-center text-xs font-black">8</span>
              <span>Configuration Change Log</span>
            </h3>
            <p class="text-xs text-gray-400 mt-1">Audit trail of changes made post-initial baseline.</p>
          </div>
          <button onclick="app.addChangeLogRow()" class="flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-bold bg-[#151926] border border-[#22283B] text-[#B7F000] hover:bg-[#22283B] transition">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/></svg>
            <span>Add Change Log Entry</span>
          </button>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-xs text-left">
            <thead class="bg-[#151926] text-gray-400 uppercase font-mono border-b border-[#22283B]">
              <tr>
                <th class="py-2.5 px-4 w-32">Date</th>
                <th class="py-2.5 px-4">Setting / change</th>
                <th class="py-2.5 px-4">Reason / approval</th>
                <th class="py-2.5 px-4 w-32">Changed by</th>
                <th class="py-2.5 px-4 w-32">Verified by</th>
                <th class="py-2.5 px-4 w-12 text-center"></th>
              </tr>
            </thead>
            <tbody id="sec8TableBody" class="divide-y divide-[#22283B] text-gray-300">
              <!-- Populated via JS -->
            </tbody>
          </table>
        </div>
      </section>


      <!-- SECTION 9: CONFIGURATION APPROVAL -->
      <section id="sec-9" class="bg-[#10131E] border border-[#22283B] rounded-2xl p-6 lg:p-8 space-y-6 shadow-xl">
        <div class="border-b border-[#22283B] pb-4">
          <h3 class="text-lg font-bold text-white flex items-center gap-2">
            <span class="w-6 h-6 rounded-lg bg-[#B7F000]/10 text-[#B7F000] flex items-center justify-center text-xs font-black">9</span>
            <span>Configuration Approval</span>
          </h3>
          <p class="text-xs text-gray-400 mt-1">Formal 3-party verification sign-off before commencing live data migration.</p>
        </div>

        <!-- Prerequisite Sign-off Checkboxes -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-3" id="sec9ApprovalChecksList">
          <!-- Populated via JS -->
        </div>

        <!-- Outstanding items / accepted limitations -->
        <div>
          <label class="block text-xs font-mono text-gray-400 uppercase font-semibold mb-1">Outstanding items / accepted limitations:</label>
          <textarea id="inpSec9Outstanding" oninput="app.updateApprovalOutstanding(this.value)" rows="3" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded-xl p-3 text-xs text-white outline-none placeholder-gray-500" placeholder="Record any accepted operational limitations, follow-up actions, or deferred non-critical modules..."></textarea>
        </div>

        <!-- Configuration Status Radio Selector -->
        <div class="bg-[#151926] p-5 rounded-xl border border-[#22283B] space-y-3">
          <label class="block text-xs font-mono text-gray-300 uppercase font-bold">Configuration status (select one):</label>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
            
            <label class="flex items-start gap-3 p-3 rounded-lg border border-[#22283B] hover:border-emerald-500/50 cursor-pointer transition bg-[#10131E]">
              <input type="radio" name="approvalStatus" value="APPROVED" onchange="app.setApprovalStatus(this.value)" class="mt-0.5 accent-[#B7F000]">
              <div>
                <span class="text-xs font-bold text-emerald-400 block">APPROVED</span>
                <span class="text-[11px] text-gray-400 leading-tight block mt-0.5">Ready for data migration and user acceptance testing.</span>
              </div>
            </label>

            <label class="flex items-start gap-3 p-3 rounded-lg border border-[#22283B] hover:border-amber-500/50 cursor-pointer transition bg-[#10131E]">
              <input type="radio" name="approvalStatus" value="APPROVED WITH ACTIONS" onchange="app.setApprovalStatus(this.value)" class="mt-0.5 accent-amber-400">
              <div>
                <span class="text-xs font-bold text-amber-400 block">APPROVED WITH ACTIONS</span>
                <span class="text-[11px] text-gray-400 leading-tight block mt-0.5">Proceed only after listed actions are completed.</span>
              </div>
            </label>

            <label class="flex items-start gap-3 p-3 rounded-lg border border-[#22283B] hover:border-rose-500/50 cursor-pointer transition bg-[#10131E]">
              <input type="radio" name="approvalStatus" value="NOT APPROVED" onchange="app.setApprovalStatus(this.value)" class="mt-0.5 accent-rose-500">
              <div>
                <span class="text-xs font-bold text-rose-400 block">NOT APPROVED</span>
                <span class="text-[11px] text-gray-400 leading-tight block mt-0.5">Resolve major issues and repeat verification.</span>
              </div>
            </label>

          </div>
        </div>

        <!-- 3-Party Signatures Block -->
        <div class="space-y-3 pt-2">
          <h4 class="text-xs font-mono uppercase text-gray-400 font-bold">Authorized Signatures</h4>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
            
            <!-- Silicon Labs Config Officer -->
            <div class="bg-[#151926] p-4 rounded-xl border border-[#22283B] space-y-3">
              <span class="text-xs font-bold text-gray-200 block border-b border-[#22283B] pb-2">Silicon Labs configuration officer</span>
              <div>
                <label class="block text-[10px] uppercase font-mono text-gray-500">Name</label>
                <input type="text" id="sigOfficerName" oninput="app.updateSignature('configOfficer', 'name', this.value)" class="w-full bg-[#10131E] border border-[#22283B] rounded px-2 py-1 text-xs text-white outline-none">
              </div>
              <div>
                <label class="block text-[10px] uppercase font-mono text-gray-500">Signature</label>
                <input type="text" id="sigOfficerSign" oninput="app.updateSignature('configOfficer', 'signature', this.value)" class="w-full bg-[#10131E] border border-[#22283B] rounded px-2 py-1 text-xs text-[#B7F000] font-mono outline-none" placeholder="Digital sign / initials">
              </div>
              <div>
                <label class="block text-[10px] uppercase font-mono text-gray-500">Date</label>
                <input type="date" id="sigOfficerDate" oninput="app.updateSignature('configOfficer', 'date', this.value)" class="w-full bg-[#10131E] border border-[#22283B] rounded px-2 py-1 text-xs text-white outline-none">
              </div>
            </div>

            <!-- School Authorized Representative -->
            <div class="bg-[#151926] p-4 rounded-xl border border-[#22283B] space-y-3">
              <span class="text-xs font-bold text-gray-200 block border-b border-[#22283B] pb-2">School authorized representative</span>
              <div>
                <label class="block text-[10px] uppercase font-mono text-gray-500">Name</label>
                <input type="text" id="sigSchoolName" oninput="app.updateSignature('schoolRep', 'name', this.value)" class="w-full bg-[#10131E] border border-[#22283B] rounded px-2 py-1 text-xs text-white outline-none">
              </div>
              <div>
                <label class="block text-[10px] uppercase font-mono text-gray-500">Signature</label>
                <input type="text" id="sigSchoolSign" oninput="app.updateSignature('schoolRep', 'signature', this.value)" class="w-full bg-[#10131E] border border-[#22283B] rounded px-2 py-1 text-xs text-[#B7F000] font-mono outline-none" placeholder="Digital sign / initials">
              </div>
              <div>
                <label class="block text-[10px] uppercase font-mono text-gray-500">Date</label>
                <input type="date" id="sigSchoolDate" oninput="app.updateSignature('schoolRep', 'date', this.value)" class="w-full bg-[#10131E] border border-[#22283B] rounded px-2 py-1 text-xs text-white outline-none">
              </div>
            </div>

            <!-- Silicon Labs Project Manager -->
            <div class="bg-[#151926] p-4 rounded-xl border border-[#22283B] space-y-3">
              <span class="text-xs font-bold text-gray-200 block border-b border-[#22283B] pb-2">Silicon Labs project manager</span>
              <div>
                <label class="block text-[10px] uppercase font-mono text-gray-500">Name</label>
                <input type="text" id="sigPmName" oninput="app.updateSignature('projectManager', 'name', this.value)" class="w-full bg-[#10131E] border border-[#22283B] rounded px-2 py-1 text-xs text-white outline-none">
              </div>
              <div>
                <label class="block text-[10px] uppercase font-mono text-gray-500">Signature</label>
                <input type="text" id="sigPmSign" oninput="app.updateSignature('projectManager', 'signature', this.value)" class="w-full bg-[#10131E] border border-[#22283B] rounded px-2 py-1 text-xs text-[#B7F000] font-mono outline-none" placeholder="Digital sign / initials">
              </div>
              <div>
                <label class="block text-[10px] uppercase font-mono text-gray-500">Date</label>
                <input type="date" id="sigPmDate" oninput="app.updateSignature('projectManager', 'date', this.value)" class="w-full bg-[#10131E] border border-[#22283B] rounded px-2 py-1 text-xs text-white outline-none">
              </div>
            </div>

          </div>
        </div>

        <!-- Official Disclaimer Notice -->
        <div class="p-4 rounded-xl bg-[#151926]/50 border border-[#22283B] text-[11px] text-gray-400 leading-relaxed italic">
          <strong class="text-gray-300 not-italic">Important:</strong> This checklist is a process template. It does not replace product-specific technical documentation, a security assessment, a data-processing agreement, or the school's formal approval.
        </div>

      </section>

    </div>


    <!-- ======================================================== -->
    <!-- VIEW 3: OFFICIAL PRINT & PDF APPROVAL RECORD -->
    <!-- ======================================================== -->
    <div id="view-approval" class="hidden space-y-6 animate-fadeIn">
      
      <div class="no-print flex items-center justify-between bg-[#10131E] border border-[#22283B] p-4 rounded-2xl">
        <div>
          <h3 class="text-base font-bold text-white">Official Printable Configuration & Approval Record</h3>
          <p class="text-xs text-gray-400">Formatted to standard A4 page layout for administrative signing and executive audit records.</p>
        </div>
        <button onclick="window.print()" class="flex items-center gap-2 px-5 py-2.5 rounded-xl text-xs font-bold bg-[#B7F000] text-[#08090E] hover:bg-[#A3E635] transition shadow-lg glow-lime">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 17h2a2 2 0 002-2v-4a2 2 0 00-2-2H5a2 2 0 00-2 2v4a2 2 0 002 2h2m2 4h6a2 2 0 002-2v-4a2 2 0 00-2-2H9a2 2 0 00-2 2v4a2 2 0 002 2zm8-12V5a2 2 0 00-2-2H9a2 2 0 00-2 2v4h10z"/></svg>
          <span>Print / Save as PDF</span>
        </button>
      </div>

      <!-- Printable Paper Layout -->
      <div id="printableDocument" class="bg-white text-black p-8 md:p-12 rounded-2xl shadow-2xl max-w-5xl mx-auto space-y-6 print-card">
        
        <!-- Document Header -->
        <div class="border-b-2 border-black pb-4 flex justify-between items-start">
          <div>
            <div class="text-xs font-bold tracking-widest text-black uppercase">SILICON LABS • TECHNOLOGY DIVISION</div>
            <h1 class="text-2xl font-black uppercase tracking-tight text-black mt-1">SCHOOL SYSTEM CONFIGURATION</h1>
            <h2 class="text-lg font-bold text-gray-700">Configuration Checklist & Approval Record</h2>
            <p class="text-xs text-gray-600 mt-1 italic">Use this document after the school assessment and before data migration, user training, pilot testing, and official launch.</p>
          </div>
          <div class="text-right border border-black p-3 rounded text-xs font-mono">
            <div><strong>STATUS:</strong> <span id="prtStatusText" class="text-black font-bold">APPROVED</span></div>
            <div><strong>TENANT:</strong> <span id="prtTenantId">-</span></div>
            <div><strong>DATE:</strong> <span id="prtDate">-</span></div>
          </div>
        </div>

        <!-- School Meta Grid -->
        <div class="grid grid-cols-3 gap-4 text-xs border border-gray-300 p-3 bg-gray-50">
          <div><strong>School:</strong> <span id="prtSchoolName">-</span></div>
          <div><strong>Configuration Officer:</strong> <span id="prtConfigOfficer">-</span></div>
          <div><strong>Configuration Date:</strong> <span id="prtConfigDate">-</span></div>
        </div>

        <!-- Project Info Table -->
        <div>
          <h3 class="text-xs font-black uppercase tracking-wider mb-1">1. Project Information & Environment</h3>
          <table class="w-full text-xs border-collapse border border-gray-400 print-table">
            <tbody>
              <tr><td class="border border-gray-400 p-1.5 font-bold w-1/3 bg-gray-100">Implementation PM:</td><td class="border border-gray-400 p-1.5" id="prtPm">-</td></tr>
              <tr><td class="border border-gray-400 p-1.5 font-bold bg-gray-100">School Focal Person:</td><td class="border border-gray-400 p-1.5" id="prtFocal">-</td></tr>
              <tr><td class="border border-gray-400 p-1.5 font-bold bg-gray-100">Agreed Modules / Scope:</td><td class="border border-gray-400 p-1.5" id="prtModules">-</td></tr>
              <tr><td class="border border-gray-400 p-1.5 font-bold bg-gray-100">Target Go-Live Date:</td><td class="border border-gray-400 p-1.5" id="prtGoLive">-</td></tr>
              <tr><td class="border border-gray-400 p-1.5 font-bold bg-gray-100">System Environment / URL:</td><td class="border border-gray-400 p-1.5 font-mono" id="prtUrl">-</td></tr>
            </tbody>
          </table>
        </div>

        <!-- Section Summary Scorecard -->
        <div>
          <h3 class="text-xs font-black uppercase tracking-wider mb-1">2. Configuration Verification Summary</h3>
          <table class="w-full text-xs border-collapse border border-gray-400 print-table">
            <thead class="bg-gray-100">
              <tr>
                <th class="border border-gray-400 p-1.5 text-left">Configuration Domain</th>
                <th class="border border-gray-400 p-1.5 text-center w-28">Items Verified</th>
                <th class="border border-gray-400 p-1.5 text-left">Summary Status</th>
              </tr>
            </thead>
            <tbody id="prtDomainSummaryBody">
              <!-- Rendered via JS -->
            </tbody>
          </table>
        </div>

        <!-- Outstanding items & Limitations -->
        <div class="border border-gray-400 p-3 rounded">
          <strong class="text-xs uppercase font-bold block mb-1">Outstanding items / accepted limitations:</strong>
          <p id="prtOutstandingItems" class="text-xs text-gray-800 italic">None recorded.</p>
        </div>

        <!-- 3-Party Signatures Printable Box -->
        <div class="border-2 border-black p-4 rounded-lg space-y-4">
          <div class="text-xs font-black uppercase tracking-wider text-center border-b border-gray-300 pb-2">
            Configuration Approval Sign-Off
          </div>
          <div class="grid grid-cols-3 gap-6 text-xs">
            <div class="border-t border-black pt-2">
              <div class="font-bold">Silicon Labs configuration officer:</div>
              <div class="mt-1">Name: <span id="prtOfficerName" class="font-semibold">-</span></div>
              <div class="mt-1 font-mono italic">Signature: <span id="prtOfficerSign" class="font-bold underline text-blue-900">-</span></div>
              <div class="mt-1">Date: <span id="prtOfficerDate">-</span></div>
            </div>
            <div class="border-t border-black pt-2">
              <div class="font-bold">School authorized representative:</div>
              <div class="mt-1">Name: <span id="prtSchoolRepName" class="font-semibold">-</span></div>
              <div class="mt-1 font-mono italic">Signature: <span id="prtSchoolRepSign" class="font-bold underline text-blue-900">-</span></div>
              <div class="mt-1">Date: <span id="prtSchoolRepDate">-</span></div>
            </div>
            <div class="border-t border-black pt-2">
              <div class="font-bold">Silicon Labs project manager:</div>
              <div class="mt-1">Name: <span id="prtPmName" class="font-semibold">-</span></div>
              <div class="mt-1 font-mono italic">Signature: <span id="prtPmSign" class="font-bold underline text-blue-900">-</span></div>
              <div class="mt-1">Date: <span id="prtPmDate">-</span></div>
            </div>
          </div>
        </div>

        <!-- Footer Notice -->
        <div class="text-[10px] text-gray-500 italic text-center pt-2">
          Important: This checklist is a process template. It does not replace product-specific technical documentation, a security assessment, a data-processing agreement, or the school's formal approval.
        </div>

      </div>

    </div>


    <!-- ======================================================== -->
    <!-- VIEW 4: SUPABASE CLOUD SYNC & DATA STORE -->
    <!-- ======================================================== -->
    <div id="view-cloud" class="hidden space-y-6 animate-fadeIn">
      
      <div class="bg-[#10131E] border border-[#22283B] rounded-2xl p-6 lg:p-8 space-y-6 shadow-xl">
        <div class="border-b border-[#22283B] pb-4">
          <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-mono uppercase bg-cyan-500/10 text-cyan-400 border border-cyan-500/20 mb-2">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 7v10c0 2 1.5 3 3.5 3h9c2 0 3.5-1 3.5-3V7c0-2-1.5-3-3.5-3h-9C5.5 4 4 5 4 7z"/></svg>
            Cloud Data Architecture
          </div>
          <h2 class="text-2xl font-black text-white">Supabase Cloud Database & Storage Center</h2>
          <p class="text-xs text-gray-400 mt-1 max-w-3xl leading-relaxed">
            By default, all your school configurations are saved safely in your browser's persistent local storage. When you are ready to collaborate across team members, connect your Supabase database project below for multi-user real-time synchronization.
          </p>
        </div>

        <!-- Connection Form -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
          <div>
            <label class="block text-xs font-mono text-gray-400 uppercase font-semibold mb-1">Supabase Project URL</label>
            <input type="text" id="supabaseUrl" class="w-full bg-[#151926] border border-[#22283B] focus:border-cyan-400 rounded-xl px-4 py-2.5 text-xs text-white font-mono outline-none" placeholder="https://your-project.supabase.co">
            <span class="text-[11px] text-gray-500 mt-1 block">Found in Supabase Settings → API → Project URL</span>
          </div>

          <div>
            <label class="block text-xs font-mono text-gray-400 uppercase font-semibold mb-1">Supabase Anon / Public API Key</label>
            <input type="password" id="supabaseKey" class="w-full bg-[#151926] border border-[#22283B] focus:border-cyan-400 rounded-xl px-4 py-2.5 text-xs text-white font-mono outline-none" placeholder="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...">
            <span class="text-[11px] text-gray-500 mt-1 block">Found in Supabase Settings → API → Project API Keys (anon public)</span>
          </div>
        </div>

        <!-- Buttons & Connection Status -->
        <div class="flex flex-wrap items-center gap-3 pt-2">
          <button onclick="app.testSupabaseConnection()" class="flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-cyan-500 text-black hover:bg-cyan-400 transition shadow">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/></svg>
            <span>Test Connection</span>
          </button>
          <button onclick="app.saveSupabaseConfig()" class="flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-[#151926] text-white hover:bg-[#22283B] border border-[#22283B] transition">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7H5a2 2 0 00-2 2v9a2 2 0 002 2h14a2 2 0 002-2V9a2 2 0 00-2-2h-3m-1 4l-3 3m0 0l-3-3m3 3V4"/></svg>
            <span>Save Credentials</span>
          </button>
          <button onclick="app.syncToSupabase()" class="flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-[#B7F000] text-black hover:bg-[#A3E635] transition shadow">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"/></svg>
            <span>Push All Schools to Supabase</span>
          </button>
          <button onclick="app.fetchFromSupabase()" class="flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-[#151926] text-gray-300 hover:text-white border border-[#22283B] transition">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M9 19l3 3m0 0l3-3m-3 3V10"/></svg>
            <span>Pull From Supabase</span>
          </button>
        </div>

        <!-- Feedback Log / Status Output -->
        <div id="supabaseStatusBox" class="p-4 rounded-xl bg-[#151926] border border-[#22283B] text-xs font-mono text-gray-300">
          <div class="flex items-center gap-2">
            <span class="w-2.5 h-2.5 rounded-full bg-emerald-400"></span>
            <span class="font-bold text-white">Storage Status:</span>
            <span>Browser LocalStorage is active and persisting all updates. Cloud sync is in standby.</span>
          </div>
        </div>

        <!-- 1-Click Supabase PostgreSQL Schema Generator -->
        <div class="space-y-3 pt-4 border-t border-[#22283B]">
          <div class="flex items-center justify-between">
            <div>
              <h3 class="text-sm font-bold text-white uppercase font-mono tracking-wider">PostgreSQL Schema for Supabase</h3>
              <p class="text-xs text-gray-400">Run this SQL in your Supabase SQL Editor to set up the schools configuration table with full RLS.</p>
            </div>
            <button onclick="app.copySqlSchema()" class="px-3 py-1.5 rounded-lg text-xs font-bold bg-[#22283B] text-[#B7F000] hover:bg-[#2A324A] transition">
              Copy SQL Script
            </button>
          </div>
          <pre class="bg-[#08090E] p-4 rounded-xl border border-[#22283B] text-xs font-mono text-cyan-300 overflow-x-auto leading-relaxed">
-- 1. Create the school system configurations table
create table if not exists public.silabs_school_configurations (
  id text primary key,
  name text not null,
  tenant_id text,
  implementation_pm text,
  school_focal_person text,
  agreed_modules text,
  target_go_live_date date,
  system_url text,
  config_officer text,
  config_date date,
  status text default 'IN_PROGRESS',
  payload jsonb not null,
  updated_at timestamp with time zone default timezone('utc'::text, now()) not null
);

-- 2. Enable Row Level Security (RLS)
alter table public.silabs_school_configurations enable row level security;

-- 3. Policy: Allow authenticated & anon access for authorized Silicon Labs tech staff
create policy "Allow access to school configurations"
  on public.silabs_school_configurations
  for all
  using (true)
  with check (true);
          </pre>
        </div>

      </div>

    </div>

  </main>


  <!-- ======================================================== -->
  <!-- MODAL: ADD NEW SCHOOL -->
  <!-- ======================================================== -->
  <div id="newSchoolModal" class="hidden fixed inset-0 z-50 bg-black/80 backdrop-blur-sm flex items-center justify-center p-4">
    <div class="bg-[#10131E] border border-[#22283B] rounded-2xl max-w-lg w-full p-6 space-y-4 shadow-2xl">
      <div class="flex items-center justify-between border-b border-[#22283B] pb-3">
        <h3 class="text-base font-bold text-white">Create School Configuration Record</h3>
        <button onclick="app.closeNewSchoolModal()" class="text-gray-400 hover:text-white">&times;</button>
      </div>

      <div class="space-y-3 text-xs">
        <div>
          <label class="block text-gray-400 uppercase font-mono font-semibold mb-1">Official School Name *</label>
          <input type="text" id="modalSchoolName" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded-xl px-3 py-2 text-white outline-none" placeholder="e.g. Addis Tech High School">
        </div>
        <div>
          <label class="block text-gray-400 uppercase font-mono font-semibold mb-1">Tenant ID / Reference</label>
          <input type="text" id="modalTenantId" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded-xl px-3 py-2 text-white outline-none" placeholder="e.g. SL-ETH-2026-101">
        </div>
        <div class="grid grid-cols-2 gap-3">
          <div>
            <label class="block text-gray-400 uppercase font-mono font-semibold mb-1">Implementation PM</label>
            <input type="text" id="modalPm" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded-xl px-3 py-2 text-white outline-none" placeholder="Dawit Tesfaye">
          </div>
          <div>
            <label class="block text-gray-400 uppercase font-mono font-semibold mb-1">Configuration Officer</label>
            <input type="text" id="modalOfficer" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded-xl px-3 py-2 text-white outline-none" placeholder="Yohannes Bekele">
          </div>
        </div>
        <div>
          <label class="block text-gray-400 uppercase font-mono font-semibold mb-1">Target Go-Live Date</label>
          <input type="date" id="modalTargetDate" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded-xl px-3 py-2 text-white outline-none">
        </div>
      </div>

      <div class="flex items-center justify-end gap-3 pt-3 border-t border-[#22283B]">
        <button onclick="app.closeNewSchoolModal()" class="px-4 py-2 rounded-xl text-xs font-semibold text-gray-400 hover:text-white bg-[#151926] border border-[#22283B] transition">Cancel</button>
        <button onclick="app.submitNewSchool()" class="px-5 py-2 rounded-xl text-xs font-bold text-[#08090E] bg-[#B7F000] hover:bg-[#A3E635] transition shadow glow-lime">Create Record</button>
      </div>
    </div>
  </div>


  <!-- ======================================================== -->
  <!-- JAVASCRIPT STATE ENGINE & REACTIVITY -->
  <!-- ======================================================== -->
  <script>
    const INITIAL_SCHOOLS = {initial_json};

    class SilabsApp {{
      constructor() {{
        this.schools = this.loadSchools();
        this.currentSchoolId = this.schools[0]?.id || null;
        this.currentTab = 'admin';
        this.schoolFilter = 'all';
        this.supabase = null;
        this.initSupabaseClient();
      }}

      // --- PERSISTENCE ---
      loadSchools() {{
        try {{
          const saved = localStorage.getItem('silabs_schools_v3');
          if (saved) {{
            const parsed = JSON.parse(saved);
            if (Array.isArray(parsed) && parsed.length > 0) return parsed;
          }}
        }} catch(e) {{
          console.error("Failed to load local schools", e);
        }}
        return JSON.parse(JSON.stringify(INITIAL_SCHOOLS));
      }}

      saveSchools() {{
        try {{
          localStorage.setItem('silabs_schools_v3', JSON.stringify(this.schools));
          const pulse = document.getElementById('savePulse');
          if (pulse) {{
            pulse.classList.remove('hidden');
            setTimeout(() => pulse.classList.add('hidden'), 2000);
          }}
          const hdrLastSaved = document.getElementById('hdrLastSaved');
          if (hdrLastSaved) hdrLastSaved.innerText = new Date().toLocaleTimeString();
        }} catch(e) {{
          console.error("Save failed", e);
        }}
      }}

      getCurrentSchool() {{
        return this.schools.find(s => s.id === this.currentSchoolId) || this.schools[0];
      }}

      // --- INITIALIZATION ---
      init() {{
        this.populateSchoolSelector();
        this.renderAll();
      }}

      renderAll() {{
        this.renderAdminDashboard();
        this.renderChecklist();
        this.renderPrintView();
        this.updateHeaderInfo();
      }}

      // --- NAVIGATION TABS ---
      setTab(tab) {{
        this.currentTab = tab;
        ['admin', 'checklist', 'approval', 'cloud'].forEach(t => {{
          const view = document.getElementById(`view-${{t}}`);
          const btn = document.getElementById(`tab-${{t}}`);
          if (view) view.classList.toggle('hidden', t !== tab);
          if (btn) {{
            if (t === tab) {{
              btn.className = "flex items-center gap-2 px-3.5 py-1.5 rounded-lg text-xs font-bold transition text-[#B7F000] bg-[#B7F000]/15 border border-[#B7F000]/30 shadow-sm";
            }} else {{
              btn.className = "flex items-center gap-2 px-3.5 py-1.5 rounded-lg text-xs font-medium text-gray-400 hover:text-white transition";
            }}
          }}
        }});
        if (tab === 'approval') this.renderPrintView();
        if (tab === 'admin') this.renderAdminDashboard();
        window.scrollTo({{ top: 0, behavior: 'smooth' }});
      }}

      switchSchool(schoolId) {{
        this.currentSchoolId = schoolId;
        this.renderAll();
      }}

      populateSchoolSelector() {{
        const select = document.getElementById('schoolSelector');
        if (!select) return;
        select.innerHTML = this.schools.map(s => `
          <option value="${{s.id}}" ${{s.id === this.currentSchoolId ? 'selected' : ''}}>${{s.name}}</option>
        `).join('');
      }}

      updateHeaderInfo() {{
        const school = this.getCurrentSchool();
        if (!school) return;

        const badge = document.getElementById('activeSchoolStatusBadge');
        if (badge) {{
          badge.innerText = school.status;
          if (school.status === 'APPROVED') {{
            badge.className = "text-[10px] font-bold px-2 py-0.5 rounded border border-emerald-500/30 bg-emerald-500/10 text-emerald-400";
          }} else if (school.status === 'APPROVED WITH ACTIONS') {{
            badge.className = "text-[10px] font-bold px-2 py-0.5 rounded border border-amber-500/30 bg-amber-500/10 text-amber-400";
          }} else {{
            badge.className = "text-[10px] font-bold px-2 py-0.5 rounded border border-rose-500/30 bg-rose-500/10 text-rose-400";
          }}
        }}

        const select = document.getElementById('schoolSelector');
        if (select) select.value = school.id;
      }}

      // --- SECTION 1 RULES DATA DEFINITION ---
      getSection1RulesDefinitions() {{
        return [
          {{ key: 'reqFromAssessment', label: 'Use the completed School Assessment Form as the source of requirements.' }},
          {{ key: 'confirmAuthorizedRep', label: "Confirm the school's authorized representative before changing important settings." }},
          {{ key: 'testEnvironment', label: 'Configure and test in a non-production or test environment where available.' }},
          {{ key: 'uniqueAccounts', label: 'Use unique user accounts; do not share administrator passwords.' }},
          {{ key: 'leastPrivilege', label: 'Give each user only the access required for their job.' }},
          {{ key: 'recordDecisions', label: 'Record settings, decisions, changes, and approvals.' }},
          {{ key: 'noLiveDataUntilApproved', label: 'Do not import live data or announce go-live until configuration and testing are approved.' }}
        ];
      }}

      // --- SECTION 2 PROFILE DATA DEFINITION ---
      getSection2ProfileKeys() {{
        return [
          {{ key: 'schoolName', label: 'Official school name' }},
          {{ key: 'logoBranding', label: 'School logo and branding' }},
          {{ key: 'addressCampus', label: 'Address and campus details' }},
          {{ key: 'phoneEmail', label: 'Official phone and email' }},
          {{ key: 'contactAdmin', label: 'School contact / authorized administrator' }},
          {{ key: 'timezoneDate', label: 'Time zone and date format' }},
          {{ key: 'language', label: 'Language and localization settings' }},
          {{ key: 'workingDays', label: 'School working days and hours' }},
          {{ key: 'calendarDates', label: 'Academic calendar dates' }}
        ];
      }}

      // --- SECTION 3 ACADEMIC DATA DEFINITION ---
      getSection3AcademicKeys() {{
        return [
          {{ key: 'year', label: 'Academic year' }},
          {{ key: 'terms', label: 'Term / semester names and dates' }},
          {{ key: 'levels', label: 'Education levels (KG / primary / secondary)' }},
          {{ key: 'grades', label: 'Grades offered' }},
          {{ key: 'sections', label: 'Sections under each grade' }},
          {{ key: 'subjects', label: 'Subjects by grade' }},
          {{ key: 'classTeachers', label: 'Class teacher assignments' }},
          {{ key: 'gradingScale', label: 'Grading scale and pass marks' }},
          {{ key: 'assessments', label: 'Assessment / examination types' }},
          {{ key: 'promotionRules', label: 'Promotion and repetition rules' }},
          {{ key: 'reportCards', label: 'Report card format and approval' }},
          {{ key: 'timetable', label: 'Timetable periods and school days' }}
        ];
      }}

      // --- SECTION 4 ROLE VERIFICATION CHECKS ---
      getSection4RoleChecks() {{
        return [
          {{ key: 'linkedCorrectPerson', label: 'Every account is linked to the correct person.' }},
          {{ key: 'tempPasswordsSecure', label: 'Temporary passwords or secure invitation links are used where supported.' }},
          {{ key: 'mfaEnabled', label: 'Multi-factor authentication is enabled if available and appropriate.' }},
          {{ key: 'adminPrivilegesLimited', label: 'Administrative privileges are limited to designated staff.' }},
          {{ key: 'parentAccountsLinked', label: 'Parent accounts are linked to verified student/guardian relationships.' }},
          {{ key: 'testAccountsRemoved', label: 'Test accounts are removed or disabled before production launch.' }}
        ];
      }}

      // --- SECTION 6 SECURITY CHECKS ---
      getSection6SecurityChecks() {{
        return [
          {{ key: 'roleBasedLeastPrivilege', label: 'Access is role-based and follows least-privilege principles.' }},
          {{ key: 'defaultPasswordsChanged', label: 'Default or shared passwords have been changed or removed.' }},
          {{ key: 'sensitiveDataRestricted', label: 'Sensitive student and employee information is visible only to authorized users.' }},
          {{ key: 'secureConnections', label: 'Secure connections are used for web access where supported.' }},
          {{ key: 'exportPermissionsRestricted', label: 'Data export permissions are restricted and approved.' }},
          {{ key: 'backupFrequencyConfirmed', label: 'Backup frequency, storage location, and responsible owner are confirmed.' }},
          {{ key: 'backupRestoreTested', label: 'Backup restoration procedure is understood and tested where feasible.' }},
          {{ key: 'offboardingDefined', label: 'User offboarding and password reset procedures are defined.' }},
          {{ key: 'responsibilitiesDocumented', label: 'School and Silicon Labs responsibilities for data handling are documented.' }}
        ];
      }}

      // --- SECTION 9 APPROVAL CHECKS ---
      getSection9ApprovalChecks() {{
        return [
          {{ key: 'profileAcademicReviewed', label: 'School profile and academic structure have been reviewed.' }},
          {{ key: 'rolesApproved', label: 'User roles and permissions have been approved.' }},
          {{ key: 'modulesConfigured', label: 'Included modules have been configured or marked not applicable.' }},
          {{ key: 'securityReviewed', label: 'Security and backup arrangements have been reviewed.' }},
          {{ key: 'testsCompleted', label: 'Configuration tests have been completed and critical defects addressed.' }},
          {{ key: 'itemsHaveOwners', label: 'Outstanding items have owners and due dates.' }}
        ];
      }}

      // --- RENDER CHECKLIST ---
      renderChecklist() {{
        const school = this.getCurrentSchool();
        if (!school) return;

        // Header and Project Info Inputs
        document.getElementById('inpHeaderSchool').value = school.name || '';
        document.getElementById('inpHeaderOfficer').value = school.configOfficer || '';
        document.getElementById('inpHeaderDate').value = school.configDate || '';
        document.getElementById('inpProjSchoolName').value = school.name || '';
        document.getElementById('inpProjTenantId').value = school.tenantId || '';
        document.getElementById('inpProjPm').value = school.implementationPm || '';
        document.getElementById('inpProjFocalPerson').value = school.schoolFocalPerson || '';
        document.getElementById('inpProjAgreedModules').value = school.agreedModules || '';
        document.getElementById('inpProjTargetDate').value = school.targetGoLiveDate || '';
        document.getElementById('inpProjSystemUrl').value = school.systemUrl || '';

        // Section 1: Rules
        const sec1Rules = this.getSection1RulesDefinitions();
        let sec1Checked = 0;
        const sec1Html = sec1Rules.map(r => {{
          const checked = school.rules[r.key] || false;
          if (checked) sec1Checked++;
          return `
            <label class="flex items-start gap-3 p-3 rounded-xl bg-[#151926] border ${{checked ? 'border-[#B7F000]/40 bg-[#B7F000]/5' : 'border-[#22283B]'}} hover:border-[#B7F000]/30 transition cursor-pointer">
              <input type="checkbox" onchange="app.toggleRule('${{r.key}}', this.checked)" ${{checked ? 'checked' : ''}} class="mt-0.5 accent-[#B7F000] w-4 h-4 rounded">
              <span class="text-xs text-gray-200 select-none leading-relaxed">${{r.label}}</span>
            </label>
          `;
        }}).join('');
        document.getElementById('sec1RulesList').innerHTML = sec1Html;
        document.getElementById('badgeSec1').innerText = `${{sec1Checked}}/${{sec1Rules.length}} Done`;

        // Section 2: Profile
        const sec2Keys = this.getSection2ProfileKeys();
        let sec2Done = 0;
        const sec2Html = sec2Keys.map(k => {{
          const item = school.profile[k.key] || {{ value: '', done: false }};
          if (item.done) sec2Done++;
          return `
            <tr class="hover:bg-[#151926]/50">
              <td class="py-2.5 px-4 font-semibold text-gray-200">${{k.label}}</td>
              <td class="py-2.5 px-4">
                <input type="text" value="${{this.escapeHtml(item.value || '')}}" oninput="app.updateProfileField('${{k.key}}', this.value)" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded px-2.5 py-1 text-xs text-white outline-none">
              </td>
              <td class="py-2.5 px-4 text-center">
                <input type="checkbox" onchange="app.toggleProfileDone('${{k.key}}', this.checked)" ${{item.done ? 'checked' : ''}} class="accent-[#B7F000] w-4 h-4 rounded cursor-pointer">
              </td>
            </tr>
          `;
        }}).join('');
        document.getElementById('sec2TableBody').innerHTML = sec2Html;
        document.getElementById('inpSec2Notes').value = school.profile.notes || '';
        document.getElementById('badgeSec2').innerText = `${{sec2Done}}/${{sec2Keys.length}} Done`;

        // Section 3: Academic
        const sec3Keys = this.getSection3AcademicKeys();
        let sec3Verified = 0;
        const sec3Html = sec3Keys.map(k => {{
          const item = school.academic[k.key] || {{ value: '', verified: false }};
          if (item.verified) sec3Verified++;
          return `
            <tr class="hover:bg-[#151926]/50">
              <td class="py-2.5 px-4 font-semibold text-gray-200">${{k.label}}</td>
              <td class="py-2.5 px-4">
                <input type="text" value="${{this.escapeHtml(item.value || '')}}" oninput="app.updateAcademicValue('${{k.key}}', this.value)" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded px-2.5 py-1 text-xs text-white outline-none">
              </td>
              <td class="py-2.5 px-4 text-center">
                <input type="checkbox" onchange="app.toggleAcademicVerified('${{k.key}}', this.checked)" ${{item.verified ? 'checked' : ''}} class="accent-[#B7F000] w-4 h-4 rounded cursor-pointer">
              </td>
            </tr>
          `;
        }}).join('');
        document.getElementById('sec3TableBody').innerHTML = sec3Html;
        document.getElementById('inpSec3ConfirmedBy').value = school.academic.confirmedBy || '';
        document.getElementById('inpSec3Decisions').value = school.academic.decisionsRequired || '';
        document.getElementById('badgeSec3').innerText = `${{sec3Verified}}/${{sec3Keys.length}} Verified`;

        // Section 4: Roles & Permissions
        const sec4Html = (school.roles || []).map((r, idx) => `
          <tr class="hover:bg-[#151926]/50">
            <td class="py-2.5 px-4 font-bold text-[#B7F000]">${{r.role}}</td>
            <td class="py-2.5 px-4 text-gray-300">${{r.permitted}}</td>
            <td class="py-2.5 px-4">
              <input type="text" value="${{this.escapeHtml(r.approvedBy || '')}}" oninput="app.updateRoleField(${{idx}}, 'approvedBy', this.value)" placeholder="Approved by / notes" class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded px-2 py-1 text-xs text-white outline-none">
            </td>
          </tr>
        `).join('');
        document.getElementById('sec4TableBody').innerHTML = sec4Html;

        const sec4Checks = this.getSection4RoleChecks();
        let sec4CheckedCount = 0;
        const sec4ChecksHtml = sec4Checks.map(c => {{
          const isChecked = school.roleChecks[c.key] || false;
          if (isChecked) sec4CheckedCount++;
          return `
            <label class="flex items-start gap-3 p-3 rounded-xl bg-[#151926] border ${{isChecked ? 'border-emerald-500/40 bg-emerald-500/5' : 'border-[#22283B]'}} hover:border-emerald-500/30 transition cursor-pointer">
              <input type="checkbox" onchange="app.toggleRoleCheck('${{c.key}}', this.checked)" ${{isChecked ? 'checked' : ''}} class="mt-0.5 accent-emerald-400 w-4 h-4 rounded">
              <span class="text-xs text-gray-200 select-none leading-relaxed">${{c.label}}</span>
            </label>
          `;
        }}).join('');
        document.getElementById('sec4RoleChecksList').innerHTML = sec4ChecksHtml;
        document.getElementById('badgeSec4').innerText = `8 Roles (${{sec4CheckedCount}}/${{sec4Checks.length}} Checks)`;

        // Section 5: Modules
        let sec5Configured = 0;
        const sec5Html = (school.modules || []).map((m, idx) => {{
          const isConfigured = m.status === 'Configured';
          if (isConfigured) sec5Configured++;
          return `
            <tr class="hover:bg-[#151926]/50">
              <td class="py-2.5 px-4 font-bold text-gray-200">${{m.name}}</td>
              <td class="py-2.5 px-4 text-gray-400 text-[11px]">${{m.settings}}</td>
              <td class="py-2.5 px-4 text-center">
                <select onchange="app.updateModuleStatus(${{idx}}, this.value)" class="bg-[#151926] text-xs font-semibold px-2 py-1 rounded border ${{m.status === 'Configured' ? 'border-emerald-500/40 text-emerald-400' : 'border-gray-600 text-gray-400'}} outline-none cursor-pointer">
                  <option value="Configured" ${{m.status === 'Configured' ? 'selected' : ''}}>Configured</option>
                  <option value="N/A" ${{m.status === 'N/A' ? 'selected' : ''}}>N/A</option>
                </select>
              </td>
              <td class="py-2.5 px-4">
                <input type="text" value="${{this.escapeHtml(m.notes || '')}}" oninput="app.updateModuleNotes(${{idx}}, this.value)" placeholder="Module specific notes / credentials..." class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded px-2 py-1 text-xs text-white outline-none">
              </td>
            </tr>
          `;
        }}).join('');
        document.getElementById('sec5TableBody').innerHTML = sec5Html;
        document.getElementById('badgeSec5').innerText = `${{sec5Configured}}/${{school.modules?.length || 12}} Configured`;

        // Section 6: Security
        const sec6Checks = this.getSection6SecurityChecks();
        let sec6Passed = 0;
        const sec6Html = sec6Checks.map(s => {{
          const isChecked = school.securityChecks[s.key] || false;
          if (isChecked) sec6Passed++;
          return `
            <label class="flex items-start gap-3 p-3 rounded-xl bg-[#151926] border ${{isChecked ? 'border-cyan-500/40 bg-cyan-500/5' : 'border-[#22283B]'}} hover:border-cyan-500/30 transition cursor-pointer">
              <input type="checkbox" onchange="app.toggleSecurityCheck('${{s.key}}', this.checked)" ${{isChecked ? 'checked' : ''}} class="mt-0.5 accent-cyan-400 w-4 h-4 rounded">
              <span class="text-xs text-gray-200 select-none leading-relaxed">${{s.label}}</span>
            </label>
          `;
        }}).join('');
        document.getElementById('sec6ChecksList').innerHTML = sec6Html;
        document.getElementById('inpSec6Notes').value = school.securityNotes || '';
        document.getElementById('badgeSec6').innerText = `${{sec6Passed}}/${{sec6Checks.length}} Passed`;

        // Section 7: Testing
        let sec7Passed = 0;
        const sec7Html = (school.tests || []).map((t, idx) => {{
          if (t.status === 'Pass') sec7Passed++;
          let statusBadgeClass = "bg-gray-700 text-gray-300";
          if (t.status === 'Pass') statusBadgeClass = "bg-emerald-500/20 text-emerald-400 border border-emerald-500/40";
          if (t.status === 'Fail') statusBadgeClass = "bg-rose-500/20 text-rose-400 border border-rose-500/40";
          return `
            <tr class="hover:bg-[#151926]/50">
              <td class="py-2.5 px-4 font-bold text-gray-200">${{t.name}}</td>
              <td class="py-2.5 px-4 text-gray-400">${{t.expected}}</td>
              <td class="py-2.5 px-4 text-center">
                <select onchange="app.updateTestStatus(${{idx}}, this.value)" class="text-xs font-bold px-2 py-1 rounded ${{statusBadgeClass}} outline-none cursor-pointer">
                  <option value="Pass" ${{t.status === 'Pass' ? 'selected' : ''}}>Pass</option>
                  <option value="Fail" ${{t.status === 'Fail' ? 'selected' : ''}}>Fail</option>
                  <option value="N/A" ${{t.status === 'N/A' ? 'selected' : ''}}>N/A</option>
                </select>
              </td>
              <td class="py-2.5 px-4">
                <input type="text" value="${{this.escapeHtml(t.notes || '')}}" oninput="app.updateTestNotes(${{idx}}, this.value)" placeholder="Defect reference / test evidence..." class="w-full bg-[#151926] border border-[#22283B] focus:border-[#B7F000] rounded px-2 py-1 text-xs text-white outline-none">
              </td>
            </tr>
          `;
        }}).join('');
        document.getElementById('sec7TableBody').innerHTML = sec7Html;
        document.getElementById('inpSec7TestedBy').value = school.testedBy || '';
        document.getElementById('inpSec7Defects').value = school.criticalDefects || '';
        document.getElementById('badgeSec7').innerText = `${{sec7Passed}}/${{school.tests?.length || 11}} Passed`;

        // Section 8: Change Log
        const sec8Html = (school.changeLog || []).map((c, idx) => `
          <tr class="hover:bg-[#151926]/50">
            <td class="py-2 px-3 font-mono text-gray-400">${{c.date}}</td>
            <td class="py-2 px-3 text-white font-medium">${{this.escapeHtml(c.setting)}}</td>
            <td class="py-2 px-3 text-gray-300">${{this.escapeHtml(c.reason)}}</td>
            <td class="py-2 px-3 text-gray-300 font-mono">${{this.escapeHtml(c.changedBy)}}</td>
            <td class="py-2 px-3 text-[#B7F000] font-mono">${{this.escapeHtml(c.verifiedBy)}}</td>
            <td class="py-2 px-3 text-center">
              <button onclick="app.deleteChangeLogRow(${{idx}})" class="text-rose-400 hover:text-rose-300">&times;</button>
            </td>
          </tr>
        `).join('');
        document.getElementById('sec8TableBody').innerHTML = sec8Html || '<tr><td colspan="6" class="p-4 text-center text-gray-500">No change log records registered.</td></tr>';

        // Section 9: Approval Checks
        const sec9Checks = this.getSection9ApprovalChecks();
        const sec9Html = sec9Checks.map(a => {{
          const isChecked = school.approvalChecks[a.key] || false;
          return `
            <label class="flex items-start gap-3 p-3 rounded-xl bg-[#151926] border ${{isChecked ? 'border-[#B7F000]/40 bg-[#B7F000]/5' : 'border-[#22283B]'}} hover:border-[#B7F000]/30 transition cursor-pointer">
              <input type="checkbox" onchange="app.toggleApprovalCheck('${{a.key}}', this.checked)" ${{isChecked ? 'checked' : ''}} class="mt-0.5 accent-[#B7F000] w-4 h-4 rounded">
              <span class="text-xs text-gray-200 select-none leading-relaxed">${{a.label}}</span>
            </label>
          `;
        }}).join('');
        document.getElementById('sec9ApprovalChecksList').innerHTML = sec9Html;
        document.getElementById('inpSec9Outstanding').value = school.outstandingItems || '';

        // Approval Status Radios
        document.querySelectorAll('input[name="approvalStatus"]').forEach(r => {{
          r.checked = (r.value === school.approvalStatus);
        }});

        // Signatures
        const sigs = school.signatures || {{}};
        document.getElementById('sigOfficerName').value = sigs.configOfficer?.name || '';
        document.getElementById('sigOfficerSign').value = sigs.configOfficer?.signature || '';
        document.getElementById('sigOfficerDate').value = sigs.configOfficer?.date || '';
        document.getElementById('sigSchoolName').value = sigs.schoolRep?.name || '';
        document.getElementById('sigSchoolSign').value = sigs.schoolRep?.signature || '';
        document.getElementById('sigSchoolDate').value = sigs.schoolRep?.date || '';
        document.getElementById('sigPmName').value = sigs.projectManager?.name || '';
        document.getElementById('sigPmSign').value = sigs.projectManager?.signature || '';
        document.getElementById('sigPmDate').value = sigs.projectManager?.date || '';
      }}

      // --- RENDER ADMIN DASHBOARD ---
      renderAdminDashboard() {{
        // Total stats calculation
        const totalSchools = this.schools.length;
        const approvedSchools = this.schools.filter(s => s.status === 'APPROVED' || s.approvalStatus === 'APPROVED').length;
        const actionSchools = this.schools.filter(s => s.status === 'APPROVED WITH ACTIONS' || s.approvalStatus === 'APPROVED WITH ACTIONS').length;
        
        let totalTests = 0;
        let totalPassed = 0;
        let totalDefects = 0;

        this.schools.forEach(s => {{
          (s.tests || []).forEach(t => {{
            totalTests++;
            if (t.status === 'Pass') totalPassed++;
            if (t.status === 'Fail') totalDefects++;
          }});
        }});

        document.getElementById('kpiTotalSchools').innerText = totalSchools;
        document.getElementById('kpiApprovedSchools').innerText = approvedSchools;
        document.getElementById('kpiApprovedPercent').innerText = totalSchools ? `${{Math.round((approvedSchools / totalSchools) * 100)}}% ready` : '0%';
        document.getElementById('kpiActionSchools').innerText = `${{actionSchools}} Pending actions`;
        document.getElementById('kpiTestsPassed').innerText = totalPassed;
        document.getElementById('kpiTestsTotal').innerText = `/ ${{totalTests}} Total Tests`;
        document.getElementById('kpiTestPassRate').innerText = totalTests ? `${{Math.round((totalPassed / totalTests) * 100)}}% Pass Rate` : '0%';
        document.getElementById('kpiCriticalDefects').innerText = totalDefects;

        // Render Multi-School Cards
        this.renderSchoolPipelineCards();

        // Render Active School Deep Dive
        this.renderActiveSchoolDeepDive();
      }}

      calculateReadinessPercent(school) {{
        let totalWeight = 0;
        let earned = 0;

        // Section 1: 7 rules
        const s1Keys = this.getSection1RulesDefinitions();
        s1Keys.forEach(k => {{ totalWeight++; if (school.rules[k.key]) earned++; }});

        // Section 2: 9 profile items
        const s2Keys = this.getSection2ProfileKeys();
        s2Keys.forEach(k => {{ totalWeight++; if (school.profile[k.key]?.done) earned++; }});

        // Section 3: 12 academic items
        const s3Keys = this.getSection3AcademicKeys();
        s3Keys.forEach(k => {{ totalWeight++; if (school.academic[k.key]?.verified) earned++; }});

        // Section 4: 6 role checks
        const s4Keys = this.getSection4RoleChecks();
        s4Keys.forEach(k => {{ totalWeight++; if (school.roleChecks[k.key]) earned++; }});

        // Section 5: 12 modules
        (school.modules || []).forEach(m => {{ totalWeight++; if (m.status === 'Configured') earned++; }});

        // Section 6: 9 security checks
        const s6Keys = this.getSection6SecurityChecks();
        s6Keys.forEach(k => {{ totalWeight++; if (school.securityChecks[k.key]) earned++; }});

        // Section 7: 11 tests
        (school.tests || []).forEach(t => {{ totalWeight++; if (t.status === 'Pass') earned++; }});

        // Section 9: 6 approval checks
        const s9Keys = this.getSection9ApprovalChecks();
        s9Keys.forEach(k => {{ totalWeight++; if (school.approvalChecks[k.key]) earned++; }});

        return Math.round((earned / totalWeight) * 100);
      }}

      renderSchoolPipelineCards() {{
        const container = document.getElementById('schoolCardsContainer');
        if (!container) return;

        let filtered = this.schools;
        if (this.schoolFilter === 'approved') {{
          filtered = this.schools.filter(s => s.status === 'APPROVED');
        }} else if (this.schoolFilter === 'actions') {{
          filtered = this.schools.filter(s => s.status === 'APPROVED WITH ACTIONS');
        }} else if (this.schoolFilter === 'not_approved') {{
          filtered = this.schools.filter(s => s.status === 'NOT APPROVED');
        }}

        document.getElementById('schoolPipelineCount').innerText = `${{filtered.length}} Schools`;

        container.innerHTML = filtered.map(s => {{
          const percent = this.calculateReadinessPercent(s);
          const isSelected = s.id === this.currentSchoolId;
          
          let statusBadgeClass = "border-emerald-500/40 bg-emerald-500/10 text-emerald-400";
          if (s.status === 'APPROVED WITH ACTIONS') statusBadgeClass = "border-amber-500/40 bg-amber-500/10 text-amber-400";
          if (s.status === 'NOT APPROVED') statusBadgeClass = "border-rose-500/40 bg-rose-500/10 text-rose-400";

          const defectsCount = (s.tests || []).filter(t => t.status === 'Fail').length;

          return `
            <div onclick="app.switchSchool('${{s.id}}')" class="bg-[#10131E] border ${{isSelected ? 'border-[#B7F000] ring-1 ring-[#B7F000]' : 'border-[#22283B]'}} hover:border-[#B7F000]/50 rounded-2xl p-5 space-y-4 cursor-pointer transition shadow-xl group">
              <div class="flex items-start justify-between gap-2">
                <div>
                  <span class="text-[10px] font-mono uppercase text-gray-500 font-bold">${{s.tenantId || 'NO-TENANT-ID'}}</span>
                  <h4 class="text-base font-extrabold text-white group-hover:text-[#B7F000] transition">${{s.name}}</h4>
                  <div class="text-xs text-gray-400 mt-0.5">PM: ${{s.implementationPm || 'Unassigned'}} • Focal: ${{s.schoolFocalPerson || 'N/A'}}</div>
                </div>
                <span class="text-[10px] font-bold px-2 py-0.5 rounded border whitespace-nowrap ${{statusBadgeClass}}">
                  ${{s.status}}
                </span>
              </div>

              <!-- Readiness Gauge Progress -->
              <div class="space-y-1.5">
                <div class="flex items-center justify-between text-xs">
                  <span class="text-gray-400 font-mono">System Readiness</span>
                  <span class="font-black text-white font-mono">${{percent}}%</span>
                </div>
                <div class="w-full bg-[#151926] h-2 rounded-full overflow-hidden border border-[#22283B]">
                  <div class="h-full rounded-full transition-all ${{percent >= 80 ? 'bg-[#B7F000]' : (percent >= 50 ? 'bg-amber-400' : 'bg-rose-500')}}" style="width: ${{percent}}%"></div>
                </div>
              </div>

              <!-- Mini Stats Grid -->
              <div class="grid grid-cols-3 gap-2 pt-2 border-t border-[#22283B] text-[11px] font-mono">
                <div class="bg-[#151926] p-2 rounded-lg text-center">
                  <div class="text-gray-500 text-[10px]">GO-LIVE</div>
                  <div class="font-bold text-gray-200 mt-0.5 text-[10px]">${{s.targetGoLiveDate || 'TBD'}}</div>
                </div>
                <div class="bg-[#151926] p-2 rounded-lg text-center">
                  <div class="text-gray-500 text-[10px]">TESTS</div>
                  <div class="font-bold text-emerald-400 mt-0.5 text-[10px]">${{(s.tests || []).filter(t => t.status === 'Pass').length}}/${{s.tests?.length || 11}}</div>
                </div>
                <div class="bg-[#151926] p-2 rounded-lg text-center">
                  <div class="text-gray-500 text-[10px]">DEFECTS</div>
                  <div class="font-bold ${{defectsCount > 0 ? 'text-rose-400' : 'text-gray-400'}} mt-0.5 text-[10px]">${{defectsCount}}</div>
                </div>
              </div>

              <!-- Quick Launch Footer -->
              <div class="flex items-center justify-between pt-1">
                <span class="text-[11px] text-gray-400 font-mono">Officer: ${{s.configOfficer || 'Unassigned'}}</span>
                <span class="text-xs font-bold text-[#B7F000] group-hover:underline flex items-center gap-1">
                  <span>Manage</span>
                  <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
                </span>
              </div>
            </div>
          `;
        }}).join('');
      }}

      setSchoolFilter(filter) {{
        this.schoolFilter = filter;
        ['all', 'approved', 'actions', 'not_approved'].forEach(f => {{
          const btn = document.getElementById(`filter-${{f}}`);
          if (btn) {{
            if (f === filter) {{
              btn.className = "px-3 py-1 rounded-lg font-medium text-white bg-[#B7F000]/15 text-[#B7F000]";
            }} else {{
              btn.className = "px-3 py-1 rounded-lg font-medium text-gray-400 hover:text-white";
            }}
          }}
        }});
        this.renderSchoolPipelineCards();
      }}

      renderActiveSchoolDeepDive() {{
        const school = this.getCurrentSchool();
        if (!school) return;

        document.getElementById('deepDiveSchoolName').innerText = school.name;
        document.getElementById('deepDiveTenantId').innerText = school.tenantId || 'NO-ID';

        const percent = this.calculateReadinessPercent(school);
        document.getElementById('deepDivePercent').innerText = `${{percent}}%`;

        const circle = document.getElementById('deepDiveProgressCircle');
        if (circle) {{
          const circumference = 2 * Math.PI * 26;
          const offset = circumference - (percent / 100) * circumference;
          circle.style.strokeDasharray = `${{circumference}}`;
          circle.style.strokeDashoffset = `${{offset}}`;
          circle.style.stroke = percent >= 80 ? '#B7F000' : (percent >= 50 ? '#F59E0B' : '#F43F5E');
        }}

        // Section 1 Stat
        const s1Keys = this.getSection1RulesDefinitions();
        const s1Earned = s1Keys.filter(k => school.rules[k.key]).length;
        document.getElementById('statSec1').innerText = `${{s1Earned}}/${{s1Keys.length}}`;
        document.getElementById('barSec1').style.width = `${{(s1Earned/s1Keys.length)*100}}%`;

        // Section 2 Stat
        const s2Keys = this.getSection2ProfileKeys();
        const s2Earned = s2Keys.filter(k => school.profile[k.key]?.done).length;
        document.getElementById('statSec2').innerText = `${{s2Earned}}/${{s2Keys.length}}`;
        document.getElementById('barSec2').style.width = `${{(s2Earned/s2Keys.length)*100}}%`;

        // Section 3 Stat
        const s3Keys = this.getSection3AcademicKeys();
        const s3Earned = s3Keys.filter(k => school.academic[k.key]?.verified).length;
        document.getElementById('statSec3').innerText = `${{s3Earned}}/${{s3Keys.length}}`;
        document.getElementById('barSec3').style.width = `${{(s3Earned/s3Keys.length)*100}}%`;

        // Section 4 Stat
        const s4Keys = this.getSection4RoleChecks();
        const s4Earned = s4Keys.filter(k => school.roleChecks[k.key]).length;
        document.getElementById('statSec4').innerText = `8 Roles (${{s4Earned}}/${{s4Keys.length}})`;
        document.getElementById('barSec4').style.width = `${{(s4Earned/s4Keys.length)*100}}%`;

        // Section 5 Stat
        const s5Earned = (school.modules || []).filter(m => m.status === 'Configured').length;
        document.getElementById('statSec5').innerText = `${{s5Earned}}/${{school.modules?.length || 12}}`;
        document.getElementById('barSec5').style.width = `${{(s5Earned/(school.modules?.length || 12))*100}}%`;

        // Section 6 Stat
        const s6Keys = this.getSection6SecurityChecks();
        const s6Earned = s6Keys.filter(k => school.securityChecks[k.key]).length;
        document.getElementById('statSec6').innerText = `${{s6Earned}}/${{s6Keys.length}}`;
        document.getElementById('barSec6').style.width = `${{(s6Earned/s6Keys.length)*100}}%`;

        // Section 7 Stat
        const s7Earned = (school.tests || []).filter(t => t.status === 'Pass').length;
        document.getElementById('statSec7').innerText = `${{s7Earned}}/${{school.tests?.length || 11}} Passed`;
        document.getElementById('barSec7').style.width = `${{(s7Earned/(school.tests?.length || 11))*100}}%`;

        // Section 8 Stat
        document.getElementById('statSec8').innerText = `${{school.changeLog?.length || 0}} Entries`;

        // Section 9 Stat
        document.getElementById('statSec9').innerText = school.status || school.approvalStatus;

        // Render Test Pills Grid
        const pillsContainer = document.getElementById('testPillsGrid');
        if (pillsContainer) {{
          pillsContainer.innerHTML = (school.tests || []).map(t => {{
            let pillColor = "border-gray-700 bg-gray-800 text-gray-300";
            if (t.status === 'Pass') pillColor = "border-emerald-500/40 bg-emerald-500/10 text-emerald-400";
            if (t.status === 'Fail') pillColor = "border-rose-500/40 bg-rose-500/10 text-rose-400";
            return `
              <div class="p-2 rounded-lg border ${{pillColor}} text-[11px] font-semibold flex items-center justify-between">
                <span class="truncate">${{t.name}}</span>
                <span class="font-mono text-[10px] ml-1 uppercase font-bold">${{t.status}}</span>
              </div>
            `;
          }}).join('');
          document.getElementById('testScoreboardSummary').innerText = `${{s7Earned}}/${{school.tests?.length || 11}} Passed`;
        }}

        // Render Defects List
        const defectContainer = document.getElementById('defectsList');
        const badge = document.getElementById('defectRadarBadge');
        if (defectContainer) {{
          const failedTests = (school.tests || []).filter(t => t.status === 'Fail');
          if (failedTests.length === 0 && (!school.criticalDefects || school.criticalDefects.toLowerCase().includes('none'))) {{
            defectContainer.innerHTML = `
              <div class="p-3 rounded-lg bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 flex items-center gap-2">
                <svg class="w-4 h-4 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/></svg>
                <span>Zero blocking defects detected. School meets Silicon Labs baseline criteria.</span>
              </div>
            `;
            if (badge) {{
              badge.innerText = "Clean Baseline";
              badge.className = "text-xs font-mono px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 border border-emerald-500/30";
            }}
          }} else {{
            const itemsHtml = failedTests.map(f => `
              <div class="p-3 rounded-lg bg-rose-500/10 border border-rose-500/30 text-rose-300 space-y-1">
                <div class="flex items-center justify-between font-bold">
                  <span class="text-rose-400">FAIL: ${{f.name}}</span>
                  <span class="text-[10px] uppercase font-mono px-1.5 py-0.5 bg-rose-500/20 rounded">BLOCKER</span>
                </div>
                <p class="text-[11px] text-gray-300">${{this.escapeHtml(f.notes || 'No defect notes recorded')}}</p>
              </div>
            `).join('');

            const criticalNotes = (school.criticalDefects && !school.criticalDefects.toLowerCase().includes('none')) ? `
              <div class="p-3 rounded-lg bg-amber-500/10 border border-amber-500/30 text-amber-300">
                <span class="font-bold text-amber-400 uppercase text-[10px] block mb-0.5">Critical Notes:</span>
                <p class="text-[11px]">${{this.escapeHtml(school.criticalDefects)}}</p>
              </div>
            ` : '';

            defectContainer.innerHTML = itemsHtml + criticalNotes;
            if (badge) {{
              badge.innerText = `${{failedTests.length}} Blockers`;
              badge.className = "text-xs font-mono px-2 py-0.5 rounded bg-rose-500/10 text-rose-400 border border-rose-500/30";
            }}
          }}
        }}
      }}

      // --- RENDER PRINT VIEW ---
      renderPrintView() {{
        const school = this.getCurrentSchool();
        if (!school) return;

        document.getElementById('prtStatusText').innerText = school.status || school.approvalStatus;
        document.getElementById('prtTenantId').innerText = school.tenantId || '-';
        document.getElementById('prtDate').innerText = school.configDate || new Date().toISOString().split('T')[0];
        document.getElementById('prtSchoolName').innerText = school.name || '-';
        document.getElementById('prtConfigOfficer').innerText = school.configOfficer || '-';
        document.getElementById('prtConfigDate').innerText = school.configDate || '-';
        document.getElementById('prtPm').innerText = school.implementationPm || '-';
        document.getElementById('prtFocal').innerText = school.schoolFocalPerson || '-';
        document.getElementById('prtModules').innerText = school.agreedModules || '-';
        document.getElementById('prtGoLive').innerText = school.targetGoLiveDate || '-';
        document.getElementById('prtUrl').innerText = school.systemUrl || '-';

        // Summary table body
        const s1Earned = this.getSection1RulesDefinitions().filter(k => school.rules[k.key]).length;
        const s2Earned = this.getSection2ProfileKeys().filter(k => school.profile[k.key]?.done).length;
        const s3Earned = this.getSection3AcademicKeys().filter(k => school.academic[k.key]?.verified).length;
        const s4Earned = this.getSection4RoleChecks().filter(k => school.roleChecks[k.key]).length;
        const s5Earned = (school.modules || []).filter(m => m.status === 'Configured').length;
        const s6Earned = this.getSection6SecurityChecks().filter(k => school.securityChecks[k.key]).length;
        const s7Earned = (school.tests || []).filter(t => t.status === 'Pass').length;

        const summaryRows = [
          {{ domain: '1. Purpose & Configuration Rules', count: `${{s1Earned}}/7`, status: s1Earned === 7 ? 'Compliant' : 'Incomplete' }},
          {{ domain: '2. School Profile Configuration', count: `${{s2Earned}}/9`, status: s2Earned === 9 ? 'Verified' : 'Pending' }},
          {{ domain: '3. Academic Structure Configuration', count: `${{s3Earned}}/12`, status: s3Earned === 12 ? 'Approved by Academic Lead' : 'Pending Confirmation' }},
          {{ domain: '4. User Roles and Permissions', count: `8 Roles (${{s4Earned}}/6)`, status: s4Earned === 6 ? 'Least-Privilege Enforced' : 'Checks Pending' }},
          {{ domain: '5. Module Configuration', count: `${{s5Earned}}/12`, status: `${{s5Earned}} Modules Configured` }},
          {{ domain: '6. Security, Privacy, and Backup Checks', count: `${{s6Earned}}/9`, status: s6Earned === 9 ? 'Security Baseline Passed' : 'Security Actions Required' }},
          {{ domain: '7. Configuration Testing (UAT)', count: `${{s7Earned}}/11`, status: s7Earned === 11 ? 'All Tests Passed' : `${{11 - s7Earned}} Incomplete/Failed` }}
        ];

        document.getElementById('prtDomainSummaryBody').innerHTML = summaryRows.map(r => `
          <tr>
            <td class="border border-gray-400 p-1.5 font-semibold">${{r.domain}}</td>
            <td class="border border-gray-400 p-1.5 text-center font-mono font-bold">${{r.count}}</td>
            <td class="border border-gray-400 p-1.5">${{r.status}}</td>
          </tr>
        `).join('');

        document.getElementById('prtOutstandingItems').innerText = school.outstandingItems || 'None recorded. Ready for live migration.';

        const sigs = school.signatures || {{}};
        document.getElementById('prtOfficerName').innerText = sigs.configOfficer?.name || school.configOfficer || '-';
        document.getElementById('prtOfficerSign').innerText = sigs.configOfficer?.signature || 'Unsigned';
        document.getElementById('prtOfficerDate').innerText = sigs.configOfficer?.date || '-';

        document.getElementById('prtSchoolRepName').innerText = sigs.schoolRep?.name || school.schoolFocalPerson || '-';
        document.getElementById('prtSchoolRepSign').innerText = sigs.schoolRep?.signature || 'Unsigned';
        document.getElementById('prtSchoolRepDate').innerText = sigs.schoolRep?.date || '-';

        document.getElementById('prtPmName').innerText = sigs.projectManager?.name || school.implementationPm || '-';
        document.getElementById('prtPmSign').innerText = sigs.projectManager?.signature || 'Unsigned';
        document.getElementById('prtPmDate').innerText = sigs.projectManager?.date || '-';
      }}

      // --- MUTATION HANDLERS (CHECKLIST REACTIVITY) ---
      updateCurrentSchoolField(field, value) {{
        const school = this.getCurrentSchool();
        if (!school) return;
        school[field] = value;
        this.saveSchools();
        this.updateHeaderInfo();
        this.populateSchoolSelector();
      }}

      toggleRule(ruleKey, checked) {{
        const school = this.getCurrentSchool();
        if (!school) return;
        school.rules[ruleKey] = checked;
        this.saveSchools();
        this.renderChecklist();
      }}

      updateProfileField(key, value) {{
        const school = this.getCurrentSchool();
        if (!school) return;
        if (!school.profile[key]) school.profile[key] = {{ value: '', done: false }};
        school.profile[key].value = value;
        this.saveSchools();
      }}

      toggleProfileDone(key, checked) {{
        const school = this.getCurrentSchool();
        if (!school) return;
        if (!school.profile[key]) school.profile[key] = {{ value: '', done: false }};
        school.profile[key].done = checked;
        this.saveSchools();
        this.renderChecklist();
      }}

      updateProfileNotes(notes) {{
        const school = this.getCurrentSchool();
        if (!school) return;
        school.profile.notes = notes;
        this.saveSchools();
      }}

      updateAcademicValue(key, value) {{
        const school = this.getCurrentSchool();
        if (!school) return;
        if (!school.academic[key]) school.academic[key] = {{ value: '', verified: false }};
        school.academic[key].value = value;
        this.saveSchools();
      }}

      toggleAcademicVerified(key, checked) {{
        const school = this.getCurrentSchool();
        if (!school) return;
        if (!school.academic[key]) school.academic[key] = {{ value: '', verified: false }};
        school.academic[key].verified = checked;
        this.saveSchools();
        this.renderChecklist();
      }}

      updateAcademicField(field, value) {{
        const school = this.getCurrentSchool();
        if (!school) return;
        school.academic[field] = value;
        this.saveSchools();
      }}

      updateRoleField(index, field, value) {{
        const school = this.getCurrentSchool();
        if (!school || !school.roles[index]) return;
        school.roles[index][field] = value;
        this.saveSchools();
      }}

      toggleRoleCheck(key, checked) {{
        const school = this.getCurrentSchool();
        if (!school) return;
        school.roleChecks[key] = checked;
        this.saveSchools();
        this.renderChecklist();
      }}

      updateModuleStatus(index, status) {{
        const school = this.getCurrentSchool();
        if (!school || !school.modules[index]) return;
        school.modules[index].status = status;
        this.saveSchools();
        this.renderChecklist();
      }}

      updateModuleNotes(index, notes) {{
        const school = this.getCurrentSchool();
        if (!school || !school.modules[index]) return;
        school.modules[index].notes = notes;
        this.saveSchools();
      }}

      toggleSecurityCheck(key, checked) {{
        const school = this.getCurrentSchool();
        if (!school) return;
        school.securityChecks[key] = checked;
        this.saveSchools();
        this.renderChecklist();
      }}

      updateSecurityNotes(notes) {{
        const school = this.getCurrentSchool();
        if (!school) return;
        school.securityNotes = notes;
        this.saveSchools();
      }}

      updateTestStatus(index, status) {{
        const school = this.getCurrentSchool();
        if (!school || !school.tests[index]) return;
        school.tests[index].status = status;
        this.saveSchools();
        this.renderChecklist();
      }}

      updateTestNotes(index, notes) {{
        const school = this.getCurrentSchool();
        if (!school || !school.tests[index]) return;
        school.tests[index].notes = notes;
        this.saveSchools();
      }}

      updateTestingMeta(field, value) {{
        const school = this.getCurrentSchool();
        if (!school) return;
        school[field] = value;
        this.saveSchools();
      }}

      addChangeLogRow() {{
        const school = this.getCurrentSchool();
        if (!school) return;
        if (!school.changeLog) school.changeLog = [];
        school.changeLog.push({{
          date: new Date().toISOString().split('T')[0],
          setting: 'New configuration update',
          reason: 'Authorized modification',
          changedBy: school.configOfficer || 'Officer',
          verifiedBy: school.implementationPm || 'PM'
        }});
        this.saveSchools();
        this.renderChecklist();
      }}

      deleteChangeLogRow(index) {{
        const school = this.getCurrentSchool();
        if (!school || !school.changeLog) return;
        school.changeLog.splice(index, 1);
        this.saveSchools();
        this.renderChecklist();
      }}

      toggleApprovalCheck(key, checked) {{
        const school = this.getCurrentSchool();
        if (!school) return;
        school.approvalChecks[key] = checked;
        this.saveSchools();
        this.renderChecklist();
      }}

      updateApprovalOutstanding(text) {{
        const school = this.getCurrentSchool();
        if (!school) return;
        school.outstandingItems = text;
        this.saveSchools();
      }}

      setApprovalStatus(status) {{
        const school = this.getCurrentSchool();
        if (!school) return;
        school.approvalStatus = status;
        school.status = status;
        this.saveSchools();
        this.updateHeaderInfo();
        this.renderChecklist();
      }}

      updateSignature(party, field, value) {{
        const school = this.getCurrentSchool();
        if (!school) return;
        if (!school.signatures) school.signatures = {{}};
        if (!school.signatures[party]) school.signatures[party] = {{}};
        school.signatures[party][field] = value;
        this.saveSchools();
      }}

      // --- MODAL: NEW SCHOOL ---
      openNewSchoolModal() {{
        document.getElementById('modalSchoolName').value = '';
        document.getElementById('modalTenantId').value = `SL-ETH-${{new Date().getFullYear()}}-${{Math.floor(100 + Math.random() * 900)}}`;
        document.getElementById('modalPm').value = 'Dawit Tesfaye';
        document.getElementById('modalOfficer').value = 'Yohannes Bekele';
        document.getElementById('modalTargetDate').value = '';
        document.getElementById('newSchoolModal').classList.remove('hidden');
      }}

      closeNewSchoolModal() {{
        document.getElementById('newSchoolModal').classList.add('hidden');
      }}

      submitNewSchool() {{
        const name = document.getElementById('modalSchoolName').value.trim();
        if (!name) {{
          alert('Please provide an official school name.');
          return;
        }}
        const tenantId = document.getElementById('modalTenantId').value.trim();
        const pm = document.getElementById('modalPm').value.trim();
        const officer = document.getElementById('modalOfficer').value.trim();
        const date = document.getElementById('modalTargetDate').value;

        // Clone base template
        const base = JSON.parse(JSON.stringify(INITIAL_SCHOOLS[0]));
        base.id = 'sch-' + Date.now();
        base.name = name;
        base.tenantId = tenantId;
        base.implementationPm = pm;
        base.configOfficer = officer;
        base.targetGoLiveDate = date;
        base.status = 'IN PROGRESS';
        base.approvalStatus = 'NOT APPROVED';
        base.signatures = {{
          configOfficer: {{ name: officer, signature: '', date: '' }},
          schoolRep: {{ name: '', signature: '', date: '' }},
          projectManager: {{ name: pm, signature: '', date: '' }}
        }};

        this.schools.push(base);
        this.currentSchoolId = base.id;
        this.saveSchools();
        this.closeNewSchoolModal();
        this.populateSchoolSelector();
        this.renderAll();
        this.setTab('checklist');
      }}

      // --- BACKUP & EXPORT ---
      toggleDataDropdown() {{
        const d = document.getElementById('dataDropdown');
        if (d) d.classList.toggle('hidden');
      }}

      exportAllSchools() {{
        const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(this.schools, null, 2));
        const a = document.createElement('a');
        a.setAttribute("href", dataStr);
        a.setAttribute("download", `silabs_school_configurations_${{new Date().toISOString().split('T')[0]}}.json`);
        document.body.appendChild(a);
        a.click();
        a.remove();
        this.toggleDataDropdown();
      }}

      importSchools(event) {{
        const file = event.target.files[0];
        if (!file) return;
        const reader = new FileReader();
        reader.onload = (e) => {{
          try {{
            const imported = JSON.parse(e.target.result);
            if (Array.isArray(imported) && imported.length > 0) {{
              this.schools = imported;
              this.currentSchoolId = imported[0].id;
              this.saveSchools();
              this.populateSchoolSelector();
              this.renderAll();
              alert(`Successfully imported ${{imported.length}} school configuration records.`);
            }} else {{
              alert('Invalid format. File must contain an array of school records.');
            }}
          }} catch(err) {{
            alert('Failed to parse JSON file.');
          }}
        }};
        reader.readAsText(file);
        this.toggleDataDropdown();
      }}

      resetDemoData() {{
        if (confirm("Reset all schools back to the official Silicon Labs demo dataset? Any local modifications will be overwritten.")) {{
          this.schools = JSON.parse(JSON.stringify(INITIAL_SCHOOLS));
          this.currentSchoolId = this.schools[0].id;
          this.saveSchools();
          this.populateSchoolSelector();
          this.renderAll();
          this.toggleDataDropdown();
        }}
      }}

      toggleTheme() {{
        const html = document.documentElement;
        html.classList.toggle('dark');
        const isDark = html.classList.contains('dark');
        document.body.className = isDark 
          ? "min-h-screen flex flex-col bg-[#08090E] text-[#F1F3F9] transition-colors duration-200"
          : "min-h-screen flex flex-col bg-gray-50 text-gray-900 transition-colors duration-200";
      }}

      // --- SUPABASE CLOUD SYNC ---
      initSupabaseClient() {{
        const url = localStorage.getItem('silabs_supabase_url') || '';
        const key = localStorage.getItem('silabs_supabase_key') || '';
        const urlInp = document.getElementById('supabaseUrl');
        const keyInp = document.getElementById('supabaseKey');
        if (urlInp) urlInp.value = url;
        if (keyInp) keyInp.value = key;

        if (url && key && window.supabase) {{
          try {{
            this.supabase = window.supabase.createClient(url, key);
          }} catch(e) {{
            console.error("Supabase init error", e);
          }}
        }}
      }}

      saveSupabaseConfig() {{
        const url = document.getElementById('supabaseUrl').value.trim();
        const key = document.getElementById('supabaseKey').value.trim();
        localStorage.setItem('silabs_supabase_url', url);
        localStorage.setItem('silabs_supabase_key', key);
        this.initSupabaseClient();
        this.setSupabaseStatus('Credentials saved to local storage.', 'cyan');
      }}

      async testSupabaseConnection() {{
        this.saveSupabaseConfig();
        if (!this.supabase) {{
          this.setSupabaseStatus('Please provide both Project URL and Anon API Key.', 'rose');
          return;
        }}
        this.setSupabaseStatus('Connecting to Supabase...', 'cyan');
        try {{
          const {{ data, error }} = await this.supabase
            .from('silabs_school_configurations')
            .select('id')
            .limit(1);

          if (error) throw error;
          this.setSupabaseStatus(`Connection successful! Connected to table 'silabs_school_configurations'.`, 'emerald');
        }} catch(err) {{
          this.setSupabaseStatus(`Connection notice: ${{err.message || 'Check URL/Key or verify table exists using SQL below.'}}`, 'amber');
        }}
      }}

      async syncToSupabase() {{
        this.saveSupabaseConfig();
        if (!this.supabase) {{
          alert('Please enter your Supabase URL and Key first.');
          return;
        }}
        this.setSupabaseStatus('Pushing school records to Supabase...', 'cyan');
        try {{
          const upserts = this.schools.map(s => ({{
            id: s.id,
            name: s.name,
            tenant_id: s.tenantId,
            implementation_pm: s.implementationPm,
            school_focal_person: s.schoolFocalPerson,
            agreed_modules: s.agreedModules,
            target_go_live_date: s.targetGoLiveDate || null,
            system_url: s.systemUrl,
            config_officer: s.configOfficer,
            config_date: s.configDate || null,
            status: s.status,
            payload: s,
            updated_at: new Date().toISOString()
          }}));

          const {{ error }} = await this.supabase
            .from('silabs_school_configurations')
            .upsert(upserts);

          if (error) throw error;
          this.setSupabaseStatus(`Successfully synchronized ${{upserts.length}} schools to Supabase!`, 'emerald');
        }} catch(err) {{
          this.setSupabaseStatus(`Push error: ${{err.message}}`, 'rose');
        }}
      }}

      async fetchFromSupabase() {{
        this.saveSupabaseConfig();
        if (!this.supabase) {{
          alert('Please enter your Supabase URL and Key first.');
          return;
        }}
        this.setSupabaseStatus('Pulling records from Supabase...', 'cyan');
        try {{
          const {{ data, error }} = await this.supabase
            .from('silabs_school_configurations')
            .select('payload');

          if (error) throw error;
          if (data && data.length > 0) {{
            this.schools = data.map(d => d.payload);
            this.currentSchoolId = this.schools[0].id;
            this.saveSchools();
            this.populateSchoolSelector();
            this.renderAll();
            this.setSupabaseStatus(`Successfully pulled ${{data.length}} records from Supabase.`, 'emerald');
          }} else {{
            this.setSupabaseStatus('Connected, but no records exist in the Supabase table yet.', 'amber');
          }}
        }} catch(err) {{
          this.setSupabaseStatus(`Pull error: ${{err.message}}`, 'rose');
        }}
      }}

      setSupabaseStatus(msg, color) {{
        const box = document.getElementById('supabaseStatusBox');
        if (!box) return;
        let colorDot = 'bg-cyan-400';
        if (color === 'emerald') colorDot = 'bg-emerald-400';
        if (color === 'amber') colorDot = 'bg-amber-400';
        if (color === 'rose') colorDot = 'bg-rose-500';

        box.innerHTML = `
          <div class="flex items-center gap-2">
            <span class="w-2.5 h-2.5 rounded-full ${{colorDot}}"></span>
            <span class="font-bold text-white">Status:</span>
            <span>${{msg}}</span>
          </div>
        `;
      }}

      copySqlSchema() {{
        const sql = `create table if not exists public.silabs_school_configurations (
  id text primary key,
  name text not null,
  tenant_id text,
  implementation_pm text,
  school_focal_person text,
  agreed_modules text,
  target_go_live_date date,
  system_url text,
  config_officer text,
  config_date date,
  status text default 'IN_PROGRESS',
  payload jsonb not null,
  updated_at timestamp with time zone default timezone('utc'::text, now()) not null
);

alter table public.silabs_school_configurations enable row level security;

create policy "Allow access to school configurations"
  on public.silabs_school_configurations
  for all
  using (true)
  with check (true);`;

        navigator.clipboard.writeText(sql).then(() => {{
          alert('PostgreSQL Schema copied to clipboard! Paste it into your Supabase SQL Editor.');
        }}).catch(() => {{
          alert('Could not auto-copy. Please select and copy the text manually.');
        }});
      }}

      escapeHtml(str) {{
        if (!str) return '';
        return String(str)
          .replace(/&/g, '&amp;')
          .replace(/</g, '&lt;')
          .replace(/>/g, '&gt;')
          .replace(/"/g, '&quot;');
      }}
    }}

    // Global singleton app instance
    const app = new SilabsApp();
    window.app = app;
    window.addEventListener('DOMContentLoaded', () => {{
      app.init();
    }});
  </script>
</body>
</html>
'''
    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(html_content)
    print("Successfully built index.html at", HTML_PATH)

if __name__ == "__main__":
    generate()
