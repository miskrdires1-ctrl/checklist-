# -*- coding: utf-8 -*-
"""
Full professional app generator for Silicon Labs School System Configuration & Admin Dashboard.
"""
import json
import os
from data_module import DEFAULT_SCHOOLS

INDEX_PATH = r"C:\Users\miskr\.gemini\antigravity\scratch\silabs-tech-checklist\index.html"

def generate_pro_html():
    schools_json = json.dumps(DEFAULT_SCHOOLS)
    
    html = f'''<!DOCTYPE html>
<html lang="en" class="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Silicon Labs | School Management System Deployment & Governance Portal</title>
  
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
            slate: {{
              850: '#151C2E',
              900: '#0B0F19',
              950: '#070A10'
            }},
            brand: {{
              blue: '#2563EB',
              blueHover: '#1D4ED8',
              emerald: '#10B981',
              emeraldHover: '#059669',
              amber: '#F59E0B',
              rose: '#EF4444'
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
    .custom-scroll::-webkit-scrollbar {{
      width: 5px;
      height: 5px;
    }}
    .custom-scroll::-webkit-scrollbar-thumb {{
      background: #334155;
      border-radius: 4px;
    }}
    .custom-scroll::-webkit-scrollbar-thumb:hover {{
      background: #475569;
    }}
    .signature-canvas {{
      touch-action: none;
      cursor: crosshair;
    }}
    @media print {{
      .no-print {{ display: none !important; }}
      .print-only {{ display: block !important; }}
      body {{
        background: #ffffff !important;
        color: #000000 !important;
      }}
      .print-card {{
        border: 1px solid #94a3b8 !important;
        background: #ffffff !important;
        color: #000000 !important;
        box-shadow: none !important;
        page-break-inside: avoid;
      }}
      .print-table th, .print-table td {{
        border: 1px solid #cbd5e1 !important;
        color: #0f172a !important;
        padding: 6px 10px !important;
      }}
    }}
    .print-only {{ display: none; }}
  </style>
</head>
<body class="min-h-screen flex bg-slate-950 text-slate-100 transition-colors duration-200">

  <!-- ======================================================== -->
  <!-- LEFT ENTERPRISE NAVIGATION SIDEBAR -->
  <!-- ======================================================== -->
  <aside class="no-print w-72 bg-slate-900 border-r border-slate-800 flex flex-col shrink-0 min-h-screen z-40">
    
    <!-- Brand Crest -->
    <div class="p-5 border-b border-slate-800">
      <div class="flex items-center gap-3">
        <div class="w-9 h-9 rounded-xl bg-blue-600 text-white flex items-center justify-center font-black text-sm tracking-tighter shadow-md shadow-blue-500/20">
          SL
        </div>
        <div>
          <div class="flex items-center gap-1.5">
            <span class="text-[11px] font-black tracking-widest uppercase text-blue-400">SILICON LABS</span>
            <span class="text-[9px] font-mono px-1.5 py-0.2 rounded bg-slate-800 text-slate-400 border border-slate-700">ENTERPRISE</span>
          </div>
          <div class="text-xs font-bold text-white tracking-tight mt-0.5">School SMS Deployment</div>
        </div>
      </div>
    </div>

    <!-- Institutional Tenant Selector -->
    <div class="p-4 border-b border-slate-800 bg-slate-900/50">
      <div class="text-[10px] uppercase font-mono text-slate-400 font-semibold tracking-wider mb-1.5 flex items-center justify-between">
        <span>Active Institution</span>
        <span id="sidebarStatusDot" class="w-2 h-2 rounded-full bg-emerald-400"></span>
      </div>
      <div class="relative">
        <select id="schoolSelector" onchange="app.switchSchool(this.value)" class="w-full bg-slate-850 text-slate-100 text-xs font-semibold px-3 py-2 rounded-xl border border-slate-700 hover:border-slate-600 focus:outline-none focus:border-blue-500 transition cursor-pointer">
          <!-- Populated by JavaScript -->
        </select>
      </div>
      <div class="mt-2 flex items-center justify-between text-[11px] font-mono text-slate-400">
        <span id="sidebarTenantCode">SL-ETH-2026-089</span>
        <span id="sidebarStatusText" class="px-2 py-0.5 rounded text-[10px] font-bold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
          APPROVED
        </span>
      </div>
    </div>

    <!-- Main Navigation Menu -->
    <nav class="flex-1 p-3 space-y-1 custom-scroll overflow-y-auto">
      
      <div class="px-3 pt-2 pb-1 text-[10px] font-mono uppercase tracking-wider text-slate-500 font-bold">
        Management & Reports
      </div>

      <button id="nav-admin" onclick="app.setTab('admin')" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl text-xs font-bold transition text-white bg-blue-600 shadow-sm shadow-blue-600/30">
        <div class="flex items-center gap-2.5">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"/></svg>
          <span>Executive Dashboard</span>
        </div>
        <span id="navSchoolsCountBadge" class="text-[10px] font-mono px-1.5 py-0.5 rounded bg-blue-700/60 text-white">3</span>
      </button>

      <button id="nav-checklist" onclick="app.setTab('checklist')" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl text-xs font-medium text-slate-300 hover:text-white hover:bg-slate-800 transition">
        <div class="flex items-center gap-2.5">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-6 9l2 2 4-4"/></svg>
          <span>Configuration Checklist</span>
        </div>
        <span id="navReadinessBadge" class="text-[10px] font-mono px-1.5 py-0.5 rounded bg-emerald-500/10 text-emerald-400 font-bold border border-emerald-500/20">94%</span>
      </button>

      <button id="nav-approval" onclick="app.setTab('approval')" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl text-xs font-medium text-slate-300 hover:text-white hover:bg-slate-800 transition">
        <div class="flex items-center gap-2.5">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>
          <span>Official Approval Certificate</span>
        </div>
      </button>

      <button id="nav-cloud" onclick="app.setTab('cloud')" class="w-full flex items-center justify-between px-3 py-2.5 rounded-xl text-xs font-medium text-slate-300 hover:text-white hover:bg-slate-800 transition">
        <div class="flex items-center gap-2.5">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 15a4 4 0 004 4h9a5 5 0 10-.1-9.999 5.002 5.002 0 00-9.78 2.096A4.001 4.001 0 003 15z"/></svg>
          <span>Cloud Database (Supabase)</span>
        </div>
        <span class="w-2 h-2 rounded-full bg-emerald-400"></span>
      </button>

      <!-- Checklist Stepped Sections Navigator -->
      <div class="pt-4 pb-1">
        <div class="px-3 text-[10px] font-mono uppercase tracking-wider text-slate-500 font-bold flex items-center justify-between">
          <span>Checklist Sections</span>
          <span class="text-[10px] text-slate-400 font-mono">1 to 9</span>
        </div>
        <div class="mt-2 space-y-0.5 text-xs text-slate-400" id="sidebarSectionNav">
          <!-- Populated by JavaScript -->
        </div>
      </div>

    </nav>

    <!-- Bottom Operator Badge -->
    <div class="p-4 border-t border-slate-800 bg-slate-900/60">
      <div class="flex items-center justify-between">
        <div class="flex items-center gap-2.5">
          <div class="w-8 h-8 rounded-full bg-slate-800 text-slate-200 border border-slate-700 flex items-center justify-center font-bold text-xs">
            DT
          </div>
          <div>
            <div class="text-xs font-bold text-slate-200">Dawit Tesfaye</div>
            <div class="text-[10px] text-slate-400 font-mono">Lead PM • Silicon Labs</div>
          </div>
        </div>
        <div id="saveIndicatorDot" class="w-2 h-2 rounded-full bg-emerald-400" title="Auto-saved to local storage"></div>
      </div>
    </div>

  </aside>


  <!-- ======================================================== -->
  <!-- MAIN WORKSPACE VIEWPORT -->
  <!-- ======================================================== -->
  <div class="flex-1 flex flex-col min-w-0 min-h-screen bg-slate-950">
    
    <!-- Top Global Header -->
    <header class="no-print sticky top-0 z-30 bg-slate-900/95 backdrop-blur-md border-b border-slate-800 px-6 py-3 transition shadow-sm">
      <div class="flex items-center justify-between gap-4">
        
        <!-- Breadcrumbs & Document Stage -->
        <div class="flex items-center gap-2 text-xs">
          <span class="text-slate-400">Silicon Labs SMS</span>
          <span class="text-slate-600">/</span>
          <span class="text-slate-400">Institutional Deployments</span>
          <span class="text-slate-600">/</span>
          <span id="topBreadcrumbSchoolName" class="font-bold text-slate-100">Bole International Academy</span>
        </div>

        <!-- Global Header Actions -->
        <div class="flex items-center gap-2.5">
          
          <!-- Auto-save Pill -->
          <div id="topSaveBadge" class="hidden sm:flex items-center gap-1.5 px-2.5 py-1 rounded-md text-[11px] font-mono bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
            <span class="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-pulse"></span>
            <span>Saved Locally</span>
          </div>

          <!-- Add School Button -->
          <button onclick="app.openNewSchoolModal()" class="flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-blue-600 text-white hover:bg-blue-500 transition shadow-sm">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/></svg>
            <span>New School</span>
          </button>

          <!-- Export JSON Button -->
          <button onclick="app.exportAllSchools()" class="p-1.5 rounded-lg bg-slate-850 border border-slate-700 text-slate-300 hover:text-white hover:bg-slate-800 transition" title="Export Backup JSON">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"/></svg>
          </button>

          <!-- Theme Toggle Button -->
          <button onclick="app.toggleTheme()" class="p-1.5 rounded-lg bg-slate-850 border border-slate-700 text-slate-300 hover:text-white hover:bg-slate-800 transition" title="Toggle Light/Dark Theme">
            <svg id="themeIcon" class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 9H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z"/></svg>
          </button>

        </div>

      </div>
    </header>

    <!-- Main Content Stage -->
    <main class="flex-1 p-6 lg:p-8 max-w-[1500px] w-full mx-auto">
      
      <!-- ======================================================== -->
      <!-- VIEW 1: EXECUTIVE ADMIN DASHBOARD -->
      <!-- ======================================================== -->
      <div id="view-admin" class="space-y-8 animate-fadeIn">
        
        <!-- Executive Greeting & Action Banner -->
        <div class="flex flex-col md:flex-row md:items-center justify-between pb-6 border-b border-slate-800 gap-4">
          <div>
            <div class="flex items-center gap-2 mb-1">
              <span class="text-xs font-mono uppercase tracking-wider text-blue-400 font-bold">Executive Command & Control</span>
              <span class="text-slate-600">•</span>
              <span class="text-xs text-slate-400 font-mono">Q4 Deployment Cycle</span>
            </div>
            <h1 class="text-2xl lg:text-3xl font-extrabold text-white tracking-tight">
              Institutional Deployments & Readiness Overview
            </h1>
            <p class="text-xs text-slate-400 mt-1 max-w-3xl">
              Enterprise governance dashboard monitoring configuration completion, academic compliance, role security, and formal sign-offs across all client school instances prior to live data migration.
            </p>
          </div>
          <div class="flex items-center gap-2.5">
            <button onclick="app.setTab('checklist')" class="flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-blue-600 text-white hover:bg-blue-500 transition shadow-sm">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"/></svg>
              <span>Open Selected Checklist</span>
            </button>
            <button onclick="app.setTab('approval')" class="flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-semibold bg-slate-850 text-slate-200 hover:text-white border border-slate-700 transition">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 17h2a2 2 0 002-2v-4a2 2 0 00-2-2H5a2 2 0 00-2 2v4a2 2 0 002 2h2m2 4h6a2 2 0 002-2v-4a2 2 0 00-2-2H9a2 2 0 00-2 2v4a2 2 0 002 2zm8-12V5a2 2 0 00-2-2H9a2 2 0 00-2 2v4h10z"/></svg>
              <span>Print Official Record</span>
            </button>
          </div>
        </div>

        <!-- 4 Hero KPI Metric Cards -->
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          
          <!-- Total Institutions -->
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 hover:border-slate-700 transition shadow-sm">
            <div class="flex items-center justify-between text-slate-400">
              <span class="text-xs font-mono uppercase font-semibold">Total Deployments</span>
              <div class="w-8 h-8 rounded-lg bg-blue-500/10 text-blue-400 flex items-center justify-center">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4"/></svg>
              </div>
            </div>
            <div class="mt-3 flex items-baseline gap-2">
              <span id="kpiTotalSchools" class="text-3xl font-extrabold text-white">3</span>
              <span class="text-xs text-slate-400 font-medium">institutions</span>
            </div>
            <div class="mt-3 flex items-center gap-1.5 text-xs text-slate-400">
              <span class="w-2 h-2 rounded-full bg-blue-500"></span>
              <span>Active Silicon Labs accounts</span>
            </div>
          </div>

          <!-- Approved for Launch -->
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 hover:border-slate-700 transition shadow-sm">
            <div class="flex items-center justify-between text-slate-400">
              <span class="text-xs font-mono uppercase font-semibold">Approved for Launch</span>
              <div class="w-8 h-8 rounded-lg bg-emerald-500/10 text-emerald-400 flex items-center justify-center">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
              </div>
            </div>
            <div class="mt-3 flex items-baseline gap-2">
              <span id="kpiApprovedSchools" class="text-3xl font-extrabold text-emerald-400">1</span>
              <span id="kpiApprovedPercent" class="text-xs font-bold text-emerald-400/80">33% Ready</span>
            </div>
            <div class="mt-3 flex items-center gap-1.5 text-xs text-slate-400">
              <span class="w-2 h-2 rounded-full bg-amber-400"></span>
              <span id="kpiActionSchools">1 Approved with Actions</span>
            </div>
          </div>

          <!-- Verification Tests Passed -->
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 hover:border-slate-700 transition shadow-sm">
            <div class="flex items-center justify-between text-slate-400">
              <span class="text-xs font-mono uppercase font-semibold">Verification Pass Rate</span>
              <div class="w-8 h-8 rounded-lg bg-blue-500/10 text-blue-400 flex items-center justify-center">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"/></svg>
              </div>
            </div>
            <div class="mt-3 flex items-baseline gap-2">
              <span id="kpiTestsPassed" class="text-3xl font-extrabold text-white">23</span>
              <span id="kpiTestsTotal" class="text-xs text-slate-400">/ 33 Total Tests</span>
            </div>
            <div class="mt-3 flex items-center gap-1.5 text-xs text-slate-400">
              <span class="w-2 h-2 rounded-full bg-emerald-400"></span>
              <span id="kpiTestPassRate">70% Pass Rate</span>
            </div>
          </div>

          <!-- Critical Blockers -->
          <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 hover:border-slate-700 transition shadow-sm">
            <div class="flex items-center justify-between text-slate-400">
              <span class="text-xs font-mono uppercase font-semibold">Active Critical Defects</span>
              <div class="w-8 h-8 rounded-lg bg-rose-500/10 text-rose-400 flex items-center justify-center">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"/></svg>
              </div>
            </div>
            <div class="mt-3 flex items-baseline gap-2">
              <span id="kpiCriticalDefects" class="text-3xl font-extrabold text-rose-400">6</span>
              <span class="text-xs text-rose-400/80 font-bold">Unresolved Blockers</span>
            </div>
            <div class="mt-3 flex items-center gap-1.5 text-xs text-slate-400">
              <span class="w-2 h-2 rounded-full bg-rose-400"></span>
              <span>Must resolve prior to launch</span>
            </div>
          </div>

        </div>

        <!-- Multi-School Deployment Pipeline Table -->
        <div class="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-sm">
          
          <div class="p-5 border-b border-slate-800 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
            <div>
              <h2 class="text-base font-bold text-white flex items-center gap-2">
                <span>Multi-School Deployment Pipeline</span>
                <span id="pipelineCountPill" class="text-xs font-mono px-2 py-0.5 rounded-full bg-slate-800 text-slate-300 border border-slate-700">3 Institutions</span>
              </h2>
              <p class="text-xs text-slate-400 mt-0.5">Select any institution below to inspect its live configuration and audit readiness.</p>
            </div>

            <!-- Pipeline Filter Controls -->
            <div class="flex items-center gap-1 bg-slate-850 p-1 rounded-xl border border-slate-700 text-xs">
              <button onclick="app.setSchoolFilter('all')" id="filter-all" class="px-3 py-1 rounded-lg font-semibold text-white bg-blue-600 shadow-sm">All</button>
              <button onclick="app.setSchoolFilter('approved')" id="filter-approved" class="px-3 py-1 rounded-lg font-medium text-slate-400 hover:text-white">Approved</button>
              <button onclick="app.setSchoolFilter('actions')" id="filter-actions" class="px-3 py-1 rounded-lg font-medium text-slate-400 hover:text-white">With Actions</button>
              <button onclick="app.setSchoolFilter('not_approved')" id="filter-not_approved" class="px-3 py-1 rounded-lg font-medium text-slate-400 hover:text-white">Not Approved</button>
            </div>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full text-xs text-left">
              <thead class="bg-slate-850 text-slate-400 uppercase font-mono border-b border-slate-800">
                <tr>
                  <th class="py-3 px-5">Institution & Tenant</th>
                  <th class="py-3 px-5 w-44">Readiness Progress</th>
                  <th class="py-3 px-5 text-center">Status</th>
                  <th class="py-3 px-5 text-center">UAT Score</th>
                  <th class="py-3 px-5 text-center">Defects</th>
                  <th class="py-3 px-5">Target Go-Live</th>
                  <th class="py-3 px-5">Lead PM</th>
                  <th class="py-3 px-5 text-right">Actions</th>
                </tr>
              </thead>
              <tbody id="pipelineTableBody" class="divide-y divide-slate-800 text-slate-300">
                <!-- Rendered dynamically via JavaScript -->
              </tbody>
            </table>
          </div>

        </div>

        <!-- ACTIVE SCHOOL DEEP DIVE AUDIT PANEL -->
        <div class="bg-slate-900 border border-slate-800 rounded-2xl p-6 lg:p-8 space-y-6 shadow-sm">
          
          <div class="flex flex-col lg:flex-row lg:items-center justify-between pb-6 border-b border-slate-800 gap-4">
            <div>
              <div class="flex items-center gap-2 text-xs font-mono">
                <span class="text-blue-400 font-bold uppercase">Institutional Deep Dive</span>
                <span class="text-slate-600">•</span>
                <span id="deepDiveSchoolName" class="text-base font-extrabold text-white">Bole International Academy</span>
                <span id="deepDiveTenantId" class="text-slate-400 bg-slate-800 px-2 py-0.5 rounded border border-slate-700">SL-ETH-2026-089</span>
              </div>
              <h3 class="text-xl font-extrabold text-white mt-1">
                9-Domain Governance & Configuration Health Matrix
              </h3>
            </div>

            <div class="flex items-center gap-4">
              <div class="text-right">
                <div class="text-[10px] uppercase font-mono text-slate-400 font-bold">Overall Readiness Index</div>
                <div id="deepDivePercent" class="text-2xl font-black text-emerald-400 font-mono">94%</div>
              </div>
              <div class="w-14 h-14 relative flex items-center justify-center">
                <svg class="w-14 h-14 -rotate-90">
                  <circle cx="28" cy="28" r="22" stroke="#1e293b" stroke-width="5" fill="none"/>
                  <circle id="deepDiveProgressCircle" cx="28" cy="28" r="22" stroke="#10b981" stroke-width="5" fill="none" stroke-dasharray="138.23" stroke-dashoffset="8"/>
                </svg>
              </div>
            </div>
          </div>

          <!-- 9 Section Audit Cards Grid -->
          <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
            
            <!-- Sec 1 -->
            <div class="bg-slate-850 border border-slate-800 rounded-xl p-4 space-y-2 hover:border-slate-700 transition">
              <div class="flex items-center justify-between">
                <span class="text-xs font-mono font-bold text-slate-200">1. Purpose & Rules</span>
                <span id="statSec1" class="text-xs font-bold text-emerald-400 font-mono">7/7</span>
              </div>
              <div class="w-full bg-slate-800 h-1.5 rounded-full overflow-hidden">
                <div id="barSec1" class="bg-emerald-400 h-full rounded-full transition-all" style="width: 100%"></div>
              </div>
              <p class="text-[11px] text-slate-400">Governance policies, assessment requirements, non-prod safety rules.</p>
            </div>

            <!-- Sec 2 -->
            <div class="bg-slate-850 border border-slate-800 rounded-xl p-4 space-y-2 hover:border-slate-700 transition">
              <div class="flex items-center justify-between">
                <span class="text-xs font-mono font-bold text-slate-200">2. School Profile</span>
                <span id="statSec2" class="text-xs font-bold text-emerald-400 font-mono">9/9</span>
              </div>
              <div class="w-full bg-slate-800 h-1.5 rounded-full overflow-hidden">
                <div id="barSec2" class="bg-emerald-400 h-full rounded-full transition-all" style="width: 100%"></div>
              </div>
              <p class="text-[11px] text-slate-400">Branding, address, phone/email, timezone, working hours, and calendar dates.</p>
            </div>

            <!-- Sec 3 -->
            <div class="bg-slate-850 border border-slate-800 rounded-xl p-4 space-y-2 hover:border-slate-700 transition">
              <div class="flex items-center justify-between">
                <span class="text-xs font-mono font-bold text-slate-200">3. Academic Structure</span>
                <span id="statSec3" class="text-xs font-bold text-emerald-400 font-mono">12/12</span>
              </div>
              <div class="w-full bg-slate-800 h-1.5 rounded-full overflow-hidden">
                <div id="barSec3" class="bg-emerald-400 h-full rounded-full transition-all" style="width: 100%"></div>
              </div>
              <p class="text-[11px] text-slate-400">Years, terms, grades, sections, subjects, teachers, grading scale, report cards.</p>
            </div>

            <!-- Sec 4 -->
            <div class="bg-slate-850 border border-slate-800 rounded-xl p-4 space-y-2 hover:border-slate-700 transition">
              <div class="flex items-center justify-between">
                <span class="text-xs font-mono font-bold text-slate-200">4. Roles & Permissions</span>
                <span id="statSec4" class="text-xs font-bold text-emerald-400 font-mono">8 Roles (6/6)</span>
              </div>
              <div class="w-full bg-slate-800 h-1.5 rounded-full overflow-hidden">
                <div id="barSec4" class="bg-emerald-400 h-full rounded-full transition-all" style="width: 100%"></div>
              </div>
              <p class="text-[11px] text-slate-400">Director, Registrar, Academic, Teacher, Finance, HR, IT, Parent accounts.</p>
            </div>

            <!-- Sec 5 -->
            <div class="bg-slate-850 border border-slate-800 rounded-xl p-4 space-y-2 hover:border-slate-700 transition">
              <div class="flex items-center justify-between">
                <span class="text-xs font-mono font-bold text-slate-200">5. Module Configuration</span>
                <span id="statSec5" class="text-xs font-bold text-emerald-400 font-mono">12/12</span>
              </div>
              <div class="w-full bg-slate-800 h-1.5 rounded-full overflow-hidden">
                <div id="barSec5" class="bg-emerald-400 h-full rounded-full transition-all" style="width: 100%"></div>
              </div>
              <p class="text-[11px] text-slate-400">Registration, Attendance, Academics, Staff, Finance, Portal, Timetable, ID.</p>
            </div>

            <!-- Sec 6 -->
            <div class="bg-slate-850 border border-slate-800 rounded-xl p-4 space-y-2 hover:border-slate-700 transition">
              <div class="flex items-center justify-between">
                <span class="text-xs font-mono font-bold text-slate-200">6. Security & Backup</span>
                <span id="statSec6" class="text-xs font-bold text-emerald-400 font-mono">9/9</span>
              </div>
              <div class="w-full bg-slate-800 h-1.5 rounded-full overflow-hidden">
                <div id="barSec6" class="bg-emerald-400 h-full rounded-full transition-all" style="width: 100%"></div>
              </div>
              <p class="text-[11px] text-slate-400">Least-privilege, SSL, export guards, backup cadence, restore rehearsal.</p>
            </div>

            <!-- Sec 7 -->
            <div class="bg-slate-850 border border-slate-800 rounded-xl p-4 space-y-2 hover:border-slate-700 transition">
              <div class="flex items-center justify-between">
                <span class="text-xs font-mono font-bold text-slate-200">7. Configuration Testing</span>
                <span id="statSec7" class="text-xs font-bold text-emerald-400 font-mono">11/11 Passed</span>
              </div>
              <div class="w-full bg-slate-800 h-1.5 rounded-full overflow-hidden">
                <div id="barSec7" class="bg-emerald-400 h-full rounded-full transition-all" style="width: 100%"></div>
              </div>
              <p class="text-[11px] text-slate-400">11 comprehensive end-to-end integration test runs with recorded defects.</p>
            </div>

            <!-- Sec 8 -->
            <div class="bg-slate-850 border border-slate-800 rounded-xl p-4 space-y-2 hover:border-slate-700 transition">
              <div class="flex items-center justify-between">
                <span class="text-xs font-mono font-bold text-slate-200">8. Change Log</span>
                <span id="statSec8" class="text-xs font-bold text-blue-400 font-mono">3 Entries</span>
              </div>
              <div class="w-full bg-slate-800 h-1.5 rounded-full overflow-hidden">
                <div class="bg-blue-400 h-full rounded-full" style="width: 100%"></div>
              </div>
              <p class="text-[11px] text-slate-400">Audit trail of adjustments, authorized reasons, dates, and sign-offs.</p>
            </div>

            <!-- Sec 9 -->
            <div class="bg-slate-850 border border-slate-800 rounded-xl p-4 space-y-2 hover:border-slate-700 transition">
              <div class="flex items-center justify-between">
                <span class="text-xs font-mono font-bold text-slate-200">9. Approval & Signatures</span>
                <span id="statSec9" class="text-xs font-bold text-emerald-400 font-mono">APPROVED</span>
              </div>
              <div class="w-full bg-slate-800 h-1.5 rounded-full overflow-hidden">
                <div id="barSec9" class="bg-emerald-400 h-full rounded-full transition-all" style="width: 100%"></div>
              </div>
              <p class="text-[11px] text-slate-400">3-Party Signatures: Config Officer, School Rep, and Silicon Labs PM.</p>
            </div>

          </div>

          <!-- UAT Visualizer & Active Defect Radar -->
          <div class="pt-4 grid grid-cols-1 lg:grid-cols-2 gap-6">
            
            <!-- Testing Visualizer -->
            <div class="bg-slate-850 border border-slate-800 rounded-xl p-5 space-y-3">
              <div class="flex items-center justify-between">
                <h4 class="text-xs font-mono uppercase text-slate-300 font-bold">Section 7: UAT & Verification Scoreboard</h4>
                <span id="testScoreboardSummary" class="text-xs font-mono font-bold text-emerald-400">11/11 Passed</span>
              </div>
              <div id="testPillsGrid" class="grid grid-cols-2 sm:grid-cols-3 gap-2">
                <!-- Rendered dynamically -->
              </div>
            </div>

            <!-- Defect & Blocker Radar -->
            <div class="bg-slate-850 border border-slate-800 rounded-xl p-5 space-y-3">
              <div class="flex items-center justify-between">
                <h4 class="text-xs font-mono uppercase text-slate-300 font-bold">Action Items & Defect Queue</h4>
                <span id="defectRadarBadge" class="text-xs font-mono px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 border border-emerald-500/30">Clean</span>
              </div>
              <div id="defectsList" class="space-y-2.5 text-xs">
                <!-- Rendered dynamically -->
              </div>
            </div>

          </div>

        </div>

      </div>


      <!-- ======================================================== -->
      <!-- VIEW 2: CONFIGURATION CHECKLIST (Official 9-Section Runner) -->
      <!-- ======================================================== -->
      <div id="view-checklist" class="hidden space-y-8 animate-fadeIn">
        
        <!-- Sticky Section Navigation Pills -->
        <div class="sticky top-[57px] z-20 bg-slate-900/95 backdrop-blur-md border border-slate-800 rounded-xl p-2 shadow-sm flex items-center gap-1.5 overflow-x-auto custom-scroll">
          <span class="text-[10px] font-mono uppercase text-slate-400 font-bold px-2 whitespace-nowrap">Sections:</span>
          <a href="#sec-header" class="px-3 py-1.5 text-xs rounded-lg font-medium text-slate-300 hover:text-white hover:bg-slate-800 whitespace-nowrap">Project Info</a>
          <a href="#sec-1" class="px-3 py-1.5 text-xs rounded-lg font-medium text-slate-300 hover:text-white hover:bg-slate-800 whitespace-nowrap">1. Rules</a>
          <a href="#sec-2" class="px-3 py-1.5 text-xs rounded-lg font-medium text-slate-300 hover:text-white hover:bg-slate-800 whitespace-nowrap">2. Profile</a>
          <a href="#sec-3" class="px-3 py-1.5 text-xs rounded-lg font-medium text-slate-300 hover:text-white hover:bg-slate-800 whitespace-nowrap">3. Academic</a>
          <a href="#sec-4" class="px-3 py-1.5 text-xs rounded-lg font-medium text-slate-300 hover:text-white hover:bg-slate-800 whitespace-nowrap">4. Roles</a>
          <a href="#sec-5" class="px-3 py-1.5 text-xs rounded-lg font-medium text-slate-300 hover:text-white hover:bg-slate-800 whitespace-nowrap">5. Modules</a>
          <a href="#sec-6" class="px-3 py-1.5 text-xs rounded-lg font-medium text-slate-300 hover:text-white hover:bg-slate-800 whitespace-nowrap">6. Security</a>
          <a href="#sec-7" class="px-3 py-1.5 text-xs rounded-lg font-medium text-slate-300 hover:text-white hover:bg-slate-800 whitespace-nowrap">7. Testing</a>
          <a href="#sec-8" class="px-3 py-1.5 text-xs rounded-lg font-medium text-slate-300 hover:text-white hover:bg-slate-800 whitespace-nowrap">8. Change Log</a>
          <a href="#sec-9" class="px-3 py-1.5 text-xs rounded-lg font-bold text-blue-400 bg-blue-600/10 border border-blue-500/20 whitespace-nowrap">9. Sign-off</a>
        </div>

        <!-- DOCUMENT HEADER & PROJECT INFORMATION -->
        <section id="sec-header" class="bg-slate-900 border border-slate-800 rounded-2xl p-6 lg:p-8 space-y-6 shadow-sm">
          
          <div class="border-b border-slate-800 pb-6">
            <div class="flex flex-col md:flex-row md:items-start justify-between gap-4">
              <div>
                <div class="flex items-center gap-2 mb-2">
                  <span class="text-xs font-black tracking-widest text-blue-400 bg-blue-500/10 border border-blue-500/20 px-2.5 py-0.5 rounded">SILICON LABS</span>
                  <span class="text-xs font-mono text-slate-400 uppercase">SCHOOL SYSTEM CONFIGURATION</span>
                </div>
                <h2 class="text-2xl lg:text-3xl font-extrabold text-white tracking-tight">
                  Configuration Checklist & Approval Record
                </h2>
                <p class="text-xs text-slate-400 mt-1 italic max-w-3xl">
                  Use this document after the school assessment and before data migration, user training, pilot testing, and official launch.
                </p>
              </div>

              <!-- Status Badge -->
              <div class="bg-slate-850 p-3 rounded-xl border border-slate-800 text-xs font-mono text-slate-300 space-y-1">
                <div><span class="text-slate-500">Record ID:</span> <span id="hdrRecordId" class="text-blue-400 font-bold">SL-REC-001</span></div>
                <div><span class="text-slate-500">Last Synced:</span> <span id="hdrLastSaved" class="text-slate-300">Just now</span></div>
              </div>
            </div>

            <!-- Top Sign-off Header Fields -->
            <div class="mt-6 grid grid-cols-1 md:grid-cols-3 gap-4 bg-slate-850 p-4 rounded-xl border border-slate-800">
              <div>
                <label class="block text-xs font-mono text-slate-400 uppercase font-semibold mb-1">School</label>
                <input type="text" id="inpHeaderSchool" oninput="app.updateCurrentSchoolField('name', this.value)" class="w-full bg-slate-900 border border-slate-700 focus:border-blue-500 focus:ring-1 focus:ring-blue-500 rounded-lg px-3 py-1.5 text-xs text-white font-semibold outline-none transition">
              </div>
              <div>
                <label class="block text-xs font-mono text-slate-400 uppercase font-semibold mb-1">Configuration Officer</label>
                <input type="text" id="inpHeaderOfficer" oninput="app.updateCurrentSchoolField('configOfficer', this.value)" class="w-full bg-slate-900 border border-slate-700 focus:border-blue-500 focus:ring-1 focus:ring-blue-500 rounded-lg px-3 py-1.5 text-xs text-white font-semibold outline-none transition">
              </div>
              <div>
                <label class="block text-xs font-mono text-slate-400 uppercase font-semibold mb-1">Configuration Date</label>
                <input type="date" id="inpHeaderDate" oninput="app.updateCurrentSchoolField('configDate', this.value)" class="w-full bg-slate-900 border border-slate-700 focus:border-blue-500 focus:ring-1 focus:ring-blue-500 rounded-lg px-3 py-1.5 text-xs text-white font-semibold outline-none transition">
              </div>
            </div>
          </div>

          <!-- Project Information Table -->
          <div class="space-y-3">
            <h3 class="text-xs font-bold text-slate-200 uppercase tracking-wider font-mono flex items-center gap-2">
              <span class="w-2 h-2 rounded bg-blue-500"></span>
              <span>Project Information & Scope Details</span>
            </h3>
            
            <div class="overflow-x-auto rounded-xl border border-slate-800">
              <table class="w-full text-xs text-left">
                <thead class="bg-slate-850 text-slate-400 uppercase font-mono border-b border-slate-800">
                  <tr>
                    <th class="py-2.5 px-4 w-1/3">Project Information</th>
                    <th class="py-2.5 px-4">Details</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-800 text-slate-300">
                  <tr class="hover:bg-slate-850/50">
                    <td class="py-2.5 px-4 font-semibold text-slate-200">School name</td>
                    <td class="py-2.5 px-4">
                      <input type="text" id="inpProjSchoolName" oninput="app.updateCurrentSchoolField('name', this.value)" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded px-2.5 py-1 text-xs text-white outline-none">
                    </td>
                  </tr>
                  <tr class="hover:bg-slate-850/50">
                    <td class="py-2.5 px-4 font-semibold text-slate-200">School ID / tenant reference (if applicable)</td>
                    <td class="py-2.5 px-4">
                      <input type="text" id="inpProjTenantId" oninput="app.updateCurrentSchoolField('tenantId', this.value)" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded px-2.5 py-1 text-xs text-white outline-none">
                    </td>
                  </tr>
                  <tr class="hover:bg-slate-850/50">
                    <td class="py-2.5 px-4 font-semibold text-slate-200">Implementation project manager</td>
                    <td class="py-2.5 px-4">
                      <input type="text" id="inpProjPm" oninput="app.updateCurrentSchoolField('implementationPm', this.value)" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded px-2.5 py-1 text-xs text-white outline-none">
                    </td>
                  </tr>
                  <tr class="hover:bg-slate-850/50">
                    <td class="py-2.5 px-4 font-semibold text-slate-200">School focal person</td>
                    <td class="py-2.5 px-4">
                      <input type="text" id="inpProjFocalPerson" oninput="app.updateCurrentSchoolField('schoolFocalPerson', this.value)" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded px-2.5 py-1 text-xs text-white outline-none">
                    </td>
                  </tr>
                  <tr class="hover:bg-slate-850/50">
                    <td class="py-2.5 px-4 font-semibold text-slate-200">Agreed modules / scope</td>
                    <td class="py-2.5 px-4">
                      <input type="text" id="inpProjAgreedModules" oninput="app.updateCurrentSchoolField('agreedModules', this.value)" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded px-2.5 py-1 text-xs text-white outline-none">
                    </td>
                  </tr>
                  <tr class="hover:bg-slate-850/50">
                    <td class="py-2.5 px-4 font-semibold text-slate-200">Target go-live date</td>
                    <td class="py-2.5 px-4">
                      <input type="date" id="inpProjTargetDate" oninput="app.updateCurrentSchoolField('targetGoLiveDate', this.value)" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded px-2.5 py-1 text-xs text-white outline-none">
                    </td>
                  </tr>
                  <tr class="hover:bg-slate-850/50">
                    <td class="py-2.5 px-4 font-semibold text-slate-200">System environment / URL (if applicable)</td>
                    <td class="py-2.5 px-4">
                      <input type="text" id="inpProjSystemUrl" oninput="app.updateCurrentSchoolField('systemUrl', this.value)" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded px-2.5 py-1 text-xs text-white font-mono outline-none">
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>

          </div>

        </section>


        <!-- SECTION 1: PURPOSE AND CONFIGURATION RULES -->
        <section id="sec-1" class="bg-slate-900 border border-slate-800 rounded-2xl p-6 lg:p-8 space-y-5 shadow-sm">
          <div class="flex items-center justify-between border-b border-slate-800 pb-4">
            <div>
              <h3 class="text-base font-bold text-white flex items-center gap-2">
                <span class="w-6 h-6 rounded-lg bg-blue-500/10 text-blue-400 flex items-center justify-center text-xs font-black">1</span>
                <span>Purpose and Configuration Rules</span>
              </h3>
              <p class="text-xs text-slate-400 mt-1 max-w-4xl">
                This checklist guides Silicon Labs staff through configuring an existing School Management System for an individual school. The exact settings depend on the features available in the software and the scope agreed with the school.
              </p>
            </div>
            <span id="badgeSec1" class="text-xs font-mono font-bold text-emerald-400 bg-emerald-500/10 px-2.5 py-1 rounded-md border border-emerald-500/20">
              0/7 Done
            </span>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 gap-3 pt-2" id="sec1RulesList">
            <!-- Populated via JavaScript -->
          </div>
        </section>


        <!-- SECTION 2: SCHOOL PROFILE CONFIGURATION -->
        <section id="sec-2" class="bg-slate-900 border border-slate-800 rounded-2xl p-6 lg:p-8 space-y-5 shadow-sm">
          <div class="flex items-center justify-between border-b border-slate-800 pb-4">
            <div>
              <h3 class="text-base font-bold text-white flex items-center gap-2">
                <span class="w-6 h-6 rounded-lg bg-blue-500/10 text-blue-400 flex items-center justify-center text-xs font-black">2</span>
                <span>School Profile Configuration</span>
              </h3>
              <p class="text-xs text-slate-400 mt-1">Verify institutional branding, contact endpoints, operating hours, and localized calendars.</p>
            </div>
            <span id="badgeSec2" class="text-xs font-mono font-bold text-emerald-400 bg-emerald-500/10 px-2.5 py-1 rounded-md border border-emerald-500/20">
              0/9 Done
            </span>
          </div>

          <div class="overflow-x-auto rounded-xl border border-slate-800">
            <table class="w-full text-xs text-left">
              <thead class="bg-slate-850 text-slate-400 uppercase font-mono border-b border-slate-800">
                <tr>
                  <th class="py-2.5 px-4 w-1/4">Setting</th>
                  <th class="py-2.5 px-4">Required value / confirmation</th>
                  <th class="py-2.5 px-4 w-24 text-center">Done</th>
                </tr>
              </thead>
              <tbody id="sec2TableBody" class="divide-y divide-slate-800 text-slate-300">
                <!-- Populated via JavaScript -->
              </tbody>
            </table>
          </div>

          <div class="pt-2">
            <label class="block text-xs font-mono text-slate-400 uppercase font-semibold mb-1">Configuration notes:</label>
            <textarea id="inpSec2Notes" oninput="app.updateProfileNotes(this.value)" rows="3" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded-xl p-3 text-xs text-white outline-none placeholder-slate-500" placeholder="Record settings, decisions, changes, and approvals..."></textarea>
          </div>
        </section>


        <!-- SECTION 3: ACADEMIC STRUCTURE CONFIGURATION -->
        <section id="sec-3" class="bg-slate-900 border border-slate-800 rounded-2xl p-6 lg:p-8 space-y-5 shadow-sm">
          <div class="flex items-center justify-between border-b border-slate-800 pb-4">
            <div>
              <h3 class="text-base font-bold text-white flex items-center gap-2">
                <span class="w-6 h-6 rounded-lg bg-blue-500/10 text-blue-400 flex items-center justify-center text-xs font-black">3</span>
                <span>Academic Structure Configuration</span>
              </h3>
              <p class="text-xs text-slate-400 mt-1 max-w-4xl">
                Do not assume every school has the same grades, sections, terms, subjects, or grading rules. Configure only what the school confirms.
              </p>
            </div>
            <span id="badgeSec3" class="text-xs font-mono font-bold text-emerald-400 bg-emerald-500/10 px-2.5 py-1 rounded-md border border-emerald-500/20">
              0/12 Verified
            </span>
          </div>

          <div class="overflow-x-auto rounded-xl border border-slate-800">
            <table class="w-full text-xs text-left">
              <thead class="bg-slate-850 text-slate-400 uppercase font-mono border-b border-slate-800">
                <tr>
                  <th class="py-2.5 px-4 w-1/4">Academic setting</th>
                  <th class="py-2.5 px-4">School-approved value</th>
                  <th class="py-2.5 px-4 w-24 text-center">Verified</th>
                </tr>
              </thead>
              <tbody id="sec3TableBody" class="divide-y divide-slate-800 text-slate-300">
                <!-- Populated via JavaScript -->
              </tbody>
            </table>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2">
            <div>
              <label class="block text-xs font-mono text-slate-400 uppercase font-semibold mb-1">Academic rules confirmed by:</label>
              <input type="text" id="inpSec3ConfirmedBy" oninput="app.updateAcademicField('confirmedBy', this.value)" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded-xl px-3 py-2 text-xs text-white outline-none" placeholder="Name and title of academic director / headmaster...">
            </div>
            <div>
              <label class="block text-xs font-mono text-slate-400 uppercase font-semibold mb-1">Items requiring school decision:</label>
              <textarea id="inpSec3Decisions" oninput="app.updateAcademicField('decisionsRequired', this.value)" rows="2" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded-xl px-3 py-2 text-xs text-white outline-none placeholder-slate-500" placeholder="List unresolved elective weightings, pass mark disputes, or promotion edge cases..."></textarea>
            </div>
          </div>
        </section>


        <!-- SECTION 4: USER ROLES AND PERMISSIONS -->
        <section id="sec-4" class="bg-slate-900 border border-slate-800 rounded-2xl p-6 lg:p-8 space-y-5 shadow-sm">
          <div class="flex items-center justify-between border-b border-slate-800 pb-4">
            <div>
              <h3 class="text-base font-bold text-white flex items-center gap-2">
                <span class="w-6 h-6 rounded-lg bg-blue-500/10 text-blue-400 flex items-center justify-center text-xs font-black">4</span>
                <span>User Roles and Permissions</span>
              </h3>
              <p class="text-xs text-slate-400 mt-1 max-w-4xl">
                Create separate accounts for each person. Confirm role permissions with school management. The table below is a starting point; actual access must match the software's capabilities and the school's approved responsibilities.
              </p>
            </div>
            <span id="badgeSec4" class="text-xs font-mono font-bold text-emerald-400 bg-emerald-500/10 px-2.5 py-1 rounded-md border border-emerald-500/20">
              8 Roles (0/6 Checks)
            </span>
          </div>

          <div class="overflow-x-auto rounded-xl border border-slate-800">
            <table class="w-full text-xs text-left">
              <thead class="bg-slate-850 text-slate-400 uppercase font-mono border-b border-slate-800">
                <tr>
                  <th class="py-2.5 px-4 w-44">Role</th>
                  <th class="py-2.5 px-4">Typical permitted activities</th>
                  <th class="py-2.5 px-4 w-1/3">Approved by / notes</th>
                </tr>
              </thead>
              <tbody id="sec4TableBody" class="divide-y divide-slate-800 text-slate-300">
                <!-- Populated via JavaScript -->
              </tbody>
            </table>
          </div>

          <div class="pt-3 border-t border-slate-800">
            <h4 class="text-xs font-mono uppercase text-slate-400 font-bold mb-3">Role Integrity & Security Verification Checkpoints</h4>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3" id="sec4RoleChecksList">
              <!-- Populated via JavaScript -->
            </div>
          </div>
        </section>


        <!-- SECTION 5: MODULE CONFIGURATION -->
        <section id="sec-5" class="bg-slate-900 border border-slate-800 rounded-2xl p-6 lg:p-8 space-y-5 shadow-sm">
          <div class="flex items-center justify-between border-b border-slate-800 pb-4">
            <div>
              <h3 class="text-base font-bold text-white flex items-center gap-2">
                <span class="w-6 h-6 rounded-lg bg-blue-500/10 text-blue-400 flex items-center justify-center text-xs font-black">5</span>
                <span>Module Configuration</span>
              </h3>
              <p class="text-xs text-slate-400 mt-1">Confirm activation state and specific parameters for each school functional module.</p>
            </div>
            <span id="badgeSec5" class="text-xs font-mono font-bold text-emerald-400 bg-emerald-500/10 px-2.5 py-1 rounded-md border border-emerald-500/20">
              0/12 Configured
            </span>
          </div>

          <div class="overflow-x-auto rounded-xl border border-slate-800">
            <table class="w-full text-xs text-left">
              <thead class="bg-slate-850 text-slate-400 uppercase font-mono border-b border-slate-800">
                <tr>
                  <th class="py-2.5 px-4 w-44">Module</th>
                  <th class="py-2.5 px-4">Settings to confirm</th>
                  <th class="py-2.5 px-4 w-44 text-center">Configured / N/A</th>
                  <th class="py-2.5 px-4 w-1/3">Notes</th>
                </tr>
              </thead>
              <tbody id="sec5TableBody" class="divide-y divide-slate-800 text-slate-300">
                <!-- Populated via JavaScript -->
              </tbody>
            </table>
          </div>
        </section>


        <!-- SECTION 6: SECURITY, PRIVACY, AND BACKUP CHECKS -->
        <section id="sec-6" class="bg-slate-900 border border-slate-800 rounded-2xl p-6 lg:p-8 space-y-5 shadow-sm">
          <div class="flex items-center justify-between border-b border-slate-800 pb-4">
            <div>
              <h3 class="text-base font-bold text-white flex items-center gap-2">
                <span class="w-6 h-6 rounded-lg bg-blue-500/10 text-blue-400 flex items-center justify-center text-xs font-black">6</span>
                <span>Security, Privacy, and Backup Checks</span>
              </h3>
              <p class="text-xs text-slate-400 mt-1">Data governance, least privilege enforcement, encryption in transit, and disaster recovery verification.</p>
            </div>
            <span id="badgeSec6" class="text-xs font-mono font-bold text-emerald-400 bg-emerald-500/10 px-2.5 py-1 rounded-md border border-emerald-500/20">
              0/9 Passed
            </span>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 gap-3" id="sec6ChecksList">
            <!-- Populated via JavaScript -->
          </div>

          <div class="pt-2">
            <label class="block text-xs font-mono text-slate-400 uppercase font-semibold mb-1">Security / privacy decisions and outstanding actions:</label>
            <textarea id="inpSec6Notes" oninput="app.updateSecurityNotes(this.value)" rows="3" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded-xl p-3 text-xs text-white outline-none placeholder-slate-500" placeholder="Record data protection agreements, password rotation intervals, or backup storage location confirmations..."></textarea>
          </div>
        </section>


        <!-- SECTION 7: CONFIGURATION TESTING -->
        <section id="sec-7" class="bg-slate-900 border border-slate-800 rounded-2xl p-6 lg:p-8 space-y-5 shadow-sm">
          <div class="flex items-center justify-between border-b border-slate-800 pb-4">
            <div>
              <h3 class="text-base font-bold text-white flex items-center gap-2">
                <span class="w-6 h-6 rounded-lg bg-blue-500/10 text-blue-400 flex items-center justify-center text-xs font-black">7</span>
                <span>Configuration Testing</span>
              </h3>
              <p class="text-xs text-slate-400 mt-1 max-w-4xl">
                Test using sample or approved test records before production use. Record evidence and defects. Do not use real student information in test environments unless the school has approved it and appropriate safeguards are in place.
              </p>
            </div>
            <span id="badgeSec7" class="text-xs font-mono font-bold text-emerald-400 bg-emerald-500/10 px-2.5 py-1 rounded-md border border-emerald-500/20">
              0/11 Tests Passed
            </span>
          </div>

          <div class="overflow-x-auto rounded-xl border border-slate-800">
            <table class="w-full text-xs text-left">
              <thead class="bg-slate-850 text-slate-400 uppercase font-mono border-b border-slate-800">
                <tr>
                  <th class="py-2.5 px-4 w-40">Test</th>
                  <th class="py-2.5 px-4">Expected outcome</th>
                  <th class="py-2.5 px-4 w-52 text-center">Pass / Fail / N/A</th>
                  <th class="py-2.5 px-4 w-1/3">Issue reference / notes</th>
                </tr>
              </thead>
              <tbody id="sec7TableBody" class="divide-y divide-slate-800 text-slate-300">
                <!-- Populated via JavaScript -->
              </tbody>
            </table>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2">
            <div>
              <label class="block text-xs font-mono text-slate-400 uppercase font-semibold mb-1">Tested by / date:</label>
              <input type="text" id="inpSec7TestedBy" oninput="app.updateTestingMeta('testedBy', this.value)" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded-xl px-3 py-2 text-xs text-white outline-none" placeholder="Lead QA engineer and execution date...">
            </div>
            <div>
              <label class="block text-xs font-mono text-slate-400 uppercase font-semibold mb-1">Critical defects remaining:</label>
              <textarea id="inpSec7Defects" oninput="app.updateTestingMeta('criticalDefects', this.value)" rows="2" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded-xl px-3 py-2 text-xs text-white outline-none placeholder-slate-500" placeholder="List any open blocking defect tickets or write 'None remaining'..."></textarea>
            </div>
          </div>
        </section>


        <!-- SECTION 8: CONFIGURATION CHANGE LOG -->
        <section id="sec-8" class="bg-slate-900 border border-slate-800 rounded-2xl p-6 lg:p-8 space-y-5 shadow-sm">
          <div class="flex items-center justify-between border-b border-slate-800 pb-4">
            <div>
              <h3 class="text-base font-bold text-white flex items-center gap-2">
                <span class="w-6 h-6 rounded-lg bg-blue-500/10 text-blue-400 flex items-center justify-center text-xs font-black">8</span>
                <span>Configuration Change Log</span>
              </h3>
              <p class="text-xs text-slate-400 mt-1">Audit trail of configuration modifications made post-initial baseline.</p>
            </div>
            <button onclick="app.addChangeLogRow()" class="flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-bold bg-blue-600 text-white hover:bg-blue-500 transition shadow-sm">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/></svg>
              <span>Add Change Log Entry</span>
            </button>
          </div>

          <div class="overflow-x-auto rounded-xl border border-slate-800">
            <table class="w-full text-xs text-left">
              <thead class="bg-slate-850 text-slate-400 uppercase font-mono border-b border-slate-800">
                <tr>
                  <th class="py-2.5 px-4 w-32">Date</th>
                  <th class="py-2.5 px-4">Setting / change</th>
                  <th class="py-2.5 px-4">Reason / approval</th>
                  <th class="py-2.5 px-4 w-32">Changed by</th>
                  <th class="py-2.5 px-4 w-32">Verified by</th>
                  <th class="py-2.5 px-4 w-12 text-center"></th>
                </tr>
              </thead>
              <tbody id="sec8TableBody" class="divide-y divide-slate-800 text-slate-300">
                <!-- Populated via JavaScript -->
              </tbody>
            </table>
          </div>
        </section>


        <!-- SECTION 9: CONFIGURATION APPROVAL -->
        <section id="sec-9" class="bg-slate-900 border border-slate-800 rounded-2xl p-6 lg:p-8 space-y-6 shadow-sm">
          <div class="border-b border-slate-800 pb-4">
            <h3 class="text-base font-bold text-white flex items-center gap-2">
              <span class="w-6 h-6 rounded-lg bg-blue-500/10 text-blue-400 flex items-center justify-center text-xs font-black">9</span>
              <span>Configuration Approval</span>
            </h3>
            <p class="text-xs text-slate-400 mt-1">Formal verification and 3-party digital approval record before live data migration.</p>
          </div>

          <!-- Prerequisite Sign-off Checkboxes -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3" id="sec9ApprovalChecksList">
            <!-- Populated via JavaScript -->
          </div>

          <!-- Outstanding items / accepted limitations -->
          <div>
            <label class="block text-xs font-mono text-slate-400 uppercase font-semibold mb-1">Outstanding items / accepted limitations:</label>
            <textarea id="inpSec9Outstanding" oninput="app.updateApprovalOutstanding(this.value)" rows="3" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded-xl p-3 text-xs text-white outline-none placeholder-slate-500" placeholder="Record any accepted operational limitations, follow-up actions, or deferred non-critical modules..."></textarea>
          </div>

          <!-- Configuration Status Selection -->
          <div class="bg-slate-850 p-5 rounded-xl border border-slate-800 space-y-3">
            <label class="block text-xs font-mono text-slate-300 uppercase font-bold">Configuration status (select one):</label>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
              
              <label class="flex items-start gap-3 p-3.5 rounded-xl border border-slate-700 hover:border-emerald-500 cursor-pointer transition bg-slate-900">
                <input type="radio" name="approvalStatus" value="APPROVED" onchange="app.setApprovalStatus(this.value)" class="mt-0.5 accent-emerald-500">
                <div>
                  <span class="text-xs font-bold text-emerald-400 block">APPROVED</span>
                  <span class="text-[11px] text-slate-400 leading-tight block mt-0.5">Ready for data migration and user acceptance testing.</span>
                </div>
              </label>

              <label class="flex items-start gap-3 p-3.5 rounded-xl border border-slate-700 hover:border-amber-500 cursor-pointer transition bg-slate-900">
                <input type="radio" name="approvalStatus" value="APPROVED WITH ACTIONS" onchange="app.setApprovalStatus(this.value)" class="mt-0.5 accent-amber-500">
                <div>
                  <span class="text-xs font-bold text-amber-400 block">APPROVED WITH ACTIONS</span>
                  <span class="text-[11px] text-slate-400 leading-tight block mt-0.5">Proceed only after listed actions are completed.</span>
                </div>
              </label>

              <label class="flex items-start gap-3 p-3.5 rounded-xl border border-slate-700 hover:border-rose-500 cursor-pointer transition bg-slate-900">
                <input type="radio" name="approvalStatus" value="NOT APPROVED" onchange="app.setApprovalStatus(this.value)" class="mt-0.5 accent-rose-500">
                <div>
                  <span class="text-xs font-bold text-rose-400 block">NOT APPROVED</span>
                  <span class="text-[11px] text-slate-400 leading-tight block mt-0.5">Resolve major issues and repeat verification.</span>
                </div>
              </label>

            </div>
          </div>

          <!-- 3-PARTY INTERACTIVE SIGNATURE SUITE -->
          <div class="space-y-4 pt-2">
            <div class="flex items-center justify-between">
              <div>
                <h4 class="text-xs font-mono uppercase text-slate-300 font-bold">Authorized Digital Signatures</h4>
                <p class="text-[11px] text-slate-400">Sign with mouse, pen, or touch directly in the pads below.</p>
              </div>
              <span class="text-[11px] font-mono text-emerald-400 flex items-center gap-1.5 bg-emerald-500/10 px-2.5 py-1 rounded border border-emerald-500/20">
                <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z"/></svg>
                <span>Tamper-Resistant Sign-Off</span>
              </span>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-3 gap-5">
              
              <!-- Silicon Labs Config Officer -->
              <div class="bg-slate-850 p-4 rounded-xl border border-slate-800 space-y-3">
                <div class="flex items-center justify-between border-b border-slate-800 pb-2">
                  <span class="text-xs font-bold text-slate-200">Silicon Labs configuration officer</span>
                  <span class="text-[10px] font-mono text-blue-400 font-semibold">Party 1</span>
                </div>
                <div>
                  <label class="block text-[10px] uppercase font-mono text-slate-400">Name</label>
                  <input type="text" id="sigOfficerName" oninput="app.updateSignature('configOfficer', 'name', this.value)" class="w-full bg-slate-900 border border-slate-700 rounded px-2.5 py-1 text-xs text-white outline-none">
                </div>
                <div>
                  <div class="flex items-center justify-between mb-1">
                    <label class="text-[10px] uppercase font-mono text-slate-400">Digital Signature</label>
                    <button type="button" onclick="app.clearSignature('pad-officer')" class="text-[10px] text-slate-400 hover:text-rose-400">Clear</button>
                  </div>
                  <div class="relative bg-white rounded border border-slate-600 overflow-hidden">
                    <canvas id="pad-officer" width="280" height="90" class="signature-canvas w-full h-[90px]"></canvas>
                  </div>
                </div>
                <div>
                  <label class="block text-[10px] uppercase font-mono text-slate-400">Date</label>
                  <input type="date" id="sigOfficerDate" oninput="app.updateSignature('configOfficer', 'date', this.value)" class="w-full bg-slate-900 border border-slate-700 rounded px-2.5 py-1 text-xs text-white outline-none">
                </div>
              </div>

              <!-- School Authorized Representative -->
              <div class="bg-slate-850 p-4 rounded-xl border border-slate-800 space-y-3">
                <div class="flex items-center justify-between border-b border-slate-800 pb-2">
                  <span class="text-xs font-bold text-slate-200">School authorized representative</span>
                  <span class="text-[10px] font-mono text-emerald-400 font-semibold">Party 2</span>
                </div>
                <div>
                  <label class="block text-[10px] uppercase font-mono text-slate-400">Name</label>
                  <input type="text" id="sigSchoolName" oninput="app.updateSignature('schoolRep', 'name', this.value)" class="w-full bg-slate-900 border border-slate-700 rounded px-2.5 py-1 text-xs text-white outline-none">
                </div>
                <div>
                  <div class="flex items-center justify-between mb-1">
                    <label class="text-[10px] uppercase font-mono text-slate-400">Digital Signature</label>
                    <button type="button" onclick="app.clearSignature('pad-school')" class="text-[10px] text-slate-400 hover:text-rose-400">Clear</button>
                  </div>
                  <div class="relative bg-white rounded border border-slate-600 overflow-hidden">
                    <canvas id="pad-school" width="280" height="90" class="signature-canvas w-full h-[90px]"></canvas>
                  </div>
                </div>
                <div>
                  <label class="block text-[10px] uppercase font-mono text-slate-400">Date</label>
                  <input type="date" id="sigSchoolDate" oninput="app.updateSignature('schoolRep', 'date', this.value)" class="w-full bg-slate-900 border border-slate-700 rounded px-2.5 py-1 text-xs text-white outline-none">
                </div>
              </div>

              <!-- Silicon Labs Project Manager -->
              <div class="bg-slate-850 p-4 rounded-xl border border-slate-800 space-y-3">
                <div class="flex items-center justify-between border-b border-slate-800 pb-2">
                  <span class="text-xs font-bold text-slate-200">Silicon Labs project manager</span>
                  <span class="text-[10px] font-mono text-amber-400 font-semibold">Party 3</span>
                </div>
                <div>
                  <label class="block text-[10px] uppercase font-mono text-slate-400">Name</label>
                  <input type="text" id="sigPmName" oninput="app.updateSignature('projectManager', 'name', this.value)" class="w-full bg-slate-900 border border-slate-700 rounded px-2.5 py-1 text-xs text-white outline-none">
                </div>
                <div>
                  <div class="flex items-center justify-between mb-1">
                    <label class="text-[10px] uppercase font-mono text-slate-400">Digital Signature</label>
                    <button type="button" onclick="app.clearSignature('pad-pm')" class="text-[10px] text-slate-400 hover:text-rose-400">Clear</button>
                  </div>
                  <div class="relative bg-white rounded border border-slate-600 overflow-hidden">
                    <canvas id="pad-pm" width="280" height="90" class="signature-canvas w-full h-[90px]"></canvas>
                  </div>
                </div>
                <div>
                  <label class="block text-[10px] uppercase font-mono text-slate-400">Date</label>
                  <input type="date" id="sigPmDate" oninput="app.updateSignature('projectManager', 'date', this.value)" class="w-full bg-slate-900 border border-slate-700 rounded px-2.5 py-1 text-xs text-white outline-none">
                </div>
              </div>

            </div>
          </div>

          <!-- Official Legal Disclaimer -->
          <div class="p-4 rounded-xl bg-slate-850 border border-slate-800 text-[11px] text-slate-400 leading-relaxed italic">
            <strong class="text-slate-200 not-italic">Important Notice:</strong> This checklist is a process template. It does not replace product-specific technical documentation, a security assessment, a data-processing agreement, or the school's formal approval.
          </div>

        </section>

      </div>


      <!-- ======================================================== -->
      <!-- VIEW 3: OFFICIAL PRINT & PDF APPROVAL RECORD -->
      <!-- ======================================================== -->
      <div id="view-approval" class="hidden space-y-6 animate-fadeIn">
        
        <div class="no-print flex items-center justify-between bg-slate-900 border border-slate-800 p-4 rounded-2xl">
          <div>
            <h3 class="text-base font-bold text-white">Official Printable Configuration & Approval Record</h3>
            <p class="text-xs text-slate-400">Formatted to standard A4 layout for administrative signing and executive audit archiving.</p>
          </div>
          <button onclick="window.print()" class="flex items-center gap-2 px-5 py-2.5 rounded-xl text-xs font-bold bg-blue-600 text-white hover:bg-blue-500 transition shadow-sm">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 17h2a2 2 0 002-2v-4a2 2 0 00-2-2H5a2 2 0 00-2 2v4a2 2 0 002 2h2m2 4h6a2 2 0 002-2v-4a2 2 0 00-2-2H9a2 2 0 00-2 2v4a2 2 0 002 2zm8-12V5a2 2 0 00-2-2H9a2 2 0 00-2 2v4h10z"/></svg>
            <span>Print / Save as PDF</span>
          </button>
        </div>

        <!-- Printable Paper Layout -->
        <div id="printableDocument" class="bg-white text-slate-900 p-8 md:p-12 rounded-2xl shadow-xl max-w-5xl mx-auto space-y-6 print-card">
          
          <!-- Document Header -->
          <div class="border-b-2 border-slate-900 pb-4 flex justify-between items-start">
            <div>
              <div class="text-xs font-bold tracking-widest text-slate-700 uppercase">SILICON LABS • TECHNOLOGY DIVISION</div>
              <h1 class="text-2xl font-black uppercase tracking-tight text-slate-900 mt-1">SCHOOL SYSTEM CONFIGURATION</h1>
              <h2 class="text-base font-bold text-slate-700">Configuration Checklist & Approval Record</h2>
              <p class="text-xs text-slate-500 mt-1 italic">Use this document after the school assessment and before data migration, user training, pilot testing, and official launch.</p>
            </div>
            <div class="text-right border border-slate-900 p-3 rounded text-xs font-mono">
              <div><strong>STATUS:</strong> <span id="prtStatusText" class="text-slate-900 font-bold">APPROVED</span></div>
              <div><strong>TENANT:</strong> <span id="prtTenantId">-</span></div>
              <div><strong>DATE:</strong> <span id="prtDate">-</span></div>
            </div>
          </div>

          <!-- School Meta Grid -->
          <div class="grid grid-cols-3 gap-4 text-xs border border-slate-300 p-3 bg-slate-50">
            <div><strong>School:</strong> <span id="prtSchoolName">-</span></div>
            <div><strong>Configuration Officer:</strong> <span id="prtConfigOfficer">-</span></div>
            <div><strong>Configuration Date:</strong> <span id="prtConfigDate">-</span></div>
          </div>

          <!-- Project Info Table -->
          <div>
            <h3 class="text-xs font-black uppercase tracking-wider mb-1">1. Project Information & Environment</h3>
            <table class="w-full text-xs border-collapse border border-slate-400 print-table">
              <tbody>
                <tr><td class="border border-slate-400 p-1.5 font-bold w-1/3 bg-slate-100">Implementation PM:</td><td class="border border-slate-400 p-1.5" id="prtPm">-</td></tr>
                <tr><td class="border border-slate-400 p-1.5 font-bold bg-slate-100">School Focal Person:</td><td class="border border-slate-400 p-1.5" id="prtFocal">-</td></tr>
                <tr><td class="border border-slate-400 p-1.5 font-bold bg-slate-100">Agreed Modules / Scope:</td><td class="border border-slate-400 p-1.5" id="prtModules">-</td></tr>
                <tr><td class="border border-slate-400 p-1.5 font-bold bg-slate-100">Target Go-Live Date:</td><td class="border border-slate-400 p-1.5" id="prtGoLive">-</td></tr>
                <tr><td class="border border-slate-400 p-1.5 font-bold bg-slate-100">System Environment / URL:</td><td class="border border-slate-400 p-1.5 font-mono" id="prtUrl">-</td></tr>
              </tbody>
            </table>
          </div>

          <!-- Section Summary Scorecard -->
          <div>
            <h3 class="text-xs font-black uppercase tracking-wider mb-1">2. Configuration Verification Summary</h3>
            <table class="w-full text-xs border-collapse border border-slate-400 print-table">
              <thead class="bg-slate-100">
                <tr>
                  <th class="border border-slate-400 p-1.5 text-left">Configuration Domain</th>
                  <th class="border border-slate-400 p-1.5 text-center w-28">Items Verified</th>
                  <th class="border border-slate-400 p-1.5 text-left">Summary Status</th>
                </tr>
              </thead>
              <tbody id="prtDomainSummaryBody">
                <!-- Rendered dynamically via JavaScript -->
              </tbody>
            </table>
          </div>

          <!-- Outstanding items & Limitations -->
          <div class="border border-slate-400 p-3 rounded">
            <strong class="text-xs uppercase font-bold block mb-1">Outstanding items / accepted limitations:</strong>
            <p id="prtOutstandingItems" class="text-xs text-slate-800 italic">None recorded.</p>
          </div>

          <!-- 3-Party Signatures Printable Box -->
          <div class="border-2 border-slate-900 p-4 rounded-lg space-y-4">
            <div class="text-xs font-black uppercase tracking-wider text-center border-b border-slate-300 pb-2">
              Configuration Approval Sign-Off
            </div>
            <div class="grid grid-cols-3 gap-6 text-xs">
              <div class="border-t border-slate-900 pt-2">
                <div class="font-bold">Silicon Labs configuration officer:</div>
                <div class="mt-1">Name: <span id="prtOfficerName" class="font-semibold">-</span></div>
                <div class="mt-1 font-mono italic">Signature: <span id="prtOfficerSign" class="font-bold underline text-blue-900">-</span></div>
                <div class="mt-1">Date: <span id="prtOfficerDate">-</span></div>
              </div>
              <div class="border-t border-slate-900 pt-2">
                <div class="font-bold">School authorized representative:</div>
                <div class="mt-1">Name: <span id="prtSchoolRepName" class="font-semibold">-</span></div>
                <div class="mt-1 font-mono italic">Signature: <span id="prtSchoolRepSign" class="font-bold underline text-blue-900">-</span></div>
                <div class="mt-1">Date: <span id="prtSchoolRepDate">-</span></div>
              </div>
              <div class="border-t border-slate-900 pt-2">
                <div class="font-bold">Silicon Labs project manager:</div>
                <div class="mt-1">Name: <span id="prtPmName" class="font-semibold">-</span></div>
                <div class="mt-1 font-mono italic">Signature: <span id="prtPmSign" class="font-bold underline text-blue-900">-</span></div>
                <div class="mt-1">Date: <span id="prtPmDate">-</span></div>
              </div>
            </div>
          </div>

          <!-- Footer Notice -->
          <div class="text-[10px] text-slate-500 italic text-center pt-2">
            Important: This checklist is a process template. It does not replace product-specific technical documentation, a security assessment, a data-processing agreement, or the school's formal approval.
          </div>

        </div>

      </div>


      <!-- ======================================================== -->
      <!-- VIEW 4: SUPABASE CLOUD SYNC & DATA PERSISTENCE -->
      <!-- ======================================================== -->
      <div id="view-cloud" class="hidden space-y-6 animate-fadeIn">
        
        <div class="bg-slate-900 border border-slate-800 rounded-2xl p-6 lg:p-8 space-y-6 shadow-sm">
          <div class="border-b border-slate-800 pb-4">
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full text-xs font-mono uppercase bg-blue-500/10 text-blue-400 border border-blue-500/20 mb-2">
              <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 7v10c0 2 1.5 3 3.5 3h9c2 0 3.5-1 3.5-3V7c0-2-1.5-3-3.5-3h-9C5.5 4 4 5 4 7z"/></svg>
              Enterprise Data Management
            </div>
            <h2 class="text-2xl font-bold text-white">Supabase Cloud Database & Storage Center</h2>
            <p class="text-xs text-slate-400 mt-1 max-w-3xl leading-relaxed">
              All institutional configuration audits are automatically persisted in your local browser storage. Connect your Supabase project below to synchronize live records across multiple Silicon Labs engineers and school stakeholders.
            </p>
          </div>

          <!-- Connection Form -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
            <div>
              <label class="block text-xs font-mono text-slate-400 uppercase font-semibold mb-1">Supabase Project URL</label>
              <input type="text" id="supabaseUrl" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded-xl px-4 py-2.5 text-xs text-white font-mono outline-none" placeholder="https://your-project.supabase.co">
              <span class="text-[11px] text-slate-500 mt-1 block">Project Settings → API → Project URL</span>
            </div>

            <div>
              <label class="block text-xs font-mono text-slate-400 uppercase font-semibold mb-1">Supabase Anon Public API Key</label>
              <input type="password" id="supabaseKey" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded-xl px-4 py-2.5 text-xs text-white font-mono outline-none" placeholder="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...">
              <span class="text-[11px] text-slate-500 mt-1 block">Project Settings → API → Project API Keys (anon public)</span>
            </div>
          </div>

          <!-- Buttons & Connection Status -->
          <div class="flex flex-wrap items-center gap-3 pt-2">
            <button onclick="app.testSupabaseConnection()" class="flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-blue-600 text-white hover:bg-blue-500 transition shadow-sm">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/></svg>
              <span>Test Connection</span>
            </button>
            <button onclick="app.saveSupabaseConfig()" class="flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-semibold bg-slate-850 text-white hover:bg-slate-800 border border-slate-700 transition">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7H5a2 2 0 00-2 2v9a2 2 0 002 2h14a2 2 0 002-2V9a2 2 0 00-2-2h-3m-1 4l-3 3m0 0l-3-3m3 3V4"/></svg>
              <span>Save Credentials</span>
            </button>
            <button onclick="app.syncToSupabase()" class="flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-bold bg-emerald-600 text-white hover:bg-emerald-500 transition shadow-sm">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"/></svg>
              <span>Push All Schools to Supabase</span>
            </button>
            <button onclick="app.fetchFromSupabase()" class="flex items-center gap-2 px-4 py-2 rounded-xl text-xs font-semibold bg-slate-850 text-slate-300 hover:text-white border border-slate-700 transition">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M9 19l3 3m0 0l3-3m-3 3V10"/></svg>
              <span>Pull from Supabase</span>
            </button>
          </div>

          <!-- Status Box -->
          <div id="supabaseStatusBox" class="p-4 rounded-xl bg-slate-850 border border-slate-800 text-xs font-mono text-slate-300">
            <div class="flex items-center gap-2">
              <span class="w-2.5 h-2.5 rounded-full bg-emerald-400"></span>
              <span class="font-bold text-white">Storage Status:</span>
              <span>Browser LocalStorage is active and persisting all updates. Cloud sync is on standby.</span>
            </div>
          </div>

          <!-- PostgreSQL DDL Schema -->
          <div class="space-y-3 pt-4 border-t border-slate-800">
            <div class="flex items-center justify-between">
              <div>
                <h3 class="text-xs font-bold text-slate-200 uppercase font-mono tracking-wider">PostgreSQL Schema for Supabase</h3>
                <p class="text-xs text-slate-400">Run this SQL in your Supabase SQL Editor to initialize the schools configuration table with Row Level Security.</p>
              </div>
              <button onclick="app.copySqlSchema()" class="px-3 py-1.5 rounded-lg text-xs font-bold bg-slate-800 text-blue-400 hover:bg-slate-700 transition">
                Copy SQL Script
              </button>
            </div>
            <pre class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-blue-300 overflow-x-auto leading-relaxed">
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

alter table public.silabs_school_configurations enable row level security;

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
  </div>


  <!-- ======================================================== -->
  <!-- MODAL: ENROLL NEW INSTITUTION -->
  <!-- ======================================================== -->
  <div id="newSchoolModal" class="hidden fixed inset-0 z-50 bg-black/80 backdrop-blur-sm flex items-center justify-center p-4">
    <div class="bg-slate-900 border border-slate-800 rounded-2xl max-w-lg w-full p-6 space-y-4 shadow-2xl">
      <div class="flex items-center justify-between border-b border-slate-800 pb-3">
        <h3 class="text-base font-bold text-white">Enroll New Institution Record</h3>
        <button onclick="app.closeNewSchoolModal()" class="text-slate-400 hover:text-white text-lg">&times;</button>
      </div>

      <div class="space-y-3 text-xs">
        <div>
          <label class="block text-slate-400 uppercase font-mono font-semibold mb-1">Official School Name *</label>
          <input type="text" id="modalSchoolName" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded-xl px-3 py-2 text-white outline-none" placeholder="e.g. Addis Science & Technology Academy">
        </div>
        <div>
          <label class="block text-slate-400 uppercase font-mono font-semibold mb-1">Tenant ID / Reference</label>
          <input type="text" id="modalTenantId" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded-xl px-3 py-2 text-white outline-none" placeholder="e.g. SL-ETH-2026-104">
        </div>
        <div class="grid grid-cols-2 gap-3">
          <div>
            <label class="block text-slate-400 uppercase font-mono font-semibold mb-1">Implementation PM</label>
            <input type="text" id="modalPm" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded-xl px-3 py-2 text-white outline-none" placeholder="Dawit Tesfaye">
          </div>
          <div>
            <label class="block text-slate-400 uppercase font-mono font-semibold mb-1">Configuration Officer</label>
            <input type="text" id="modalOfficer" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded-xl px-3 py-2 text-white outline-none" placeholder="Yohannes Bekele">
          </div>
        </div>
        <div>
          <label class="block text-slate-400 uppercase font-mono font-semibold mb-1">Target Go-Live Date</label>
          <input type="date" id="modalTargetDate" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded-xl px-3 py-2 text-white outline-none">
        </div>
      </div>

      <div class="flex items-center justify-end gap-3 pt-3 border-t border-slate-800">
        <button onclick="app.closeNewSchoolModal()" class="px-4 py-2 rounded-xl text-xs font-semibold text-slate-400 hover:text-white bg-slate-850 border border-slate-700 transition">Cancel</button>
        <button onclick="app.submitNewSchool()" class="px-5 py-2 rounded-xl text-xs font-bold text-white bg-blue-600 hover:bg-blue-500 transition shadow-sm">Create Deployment Record</button>
      </div>
    </div>
  </div>


  <!-- ======================================================== -->
  <!-- JAVASCRIPT STATE ENGINE, REACTIVITY & SIGNATURE SUITE -->
  <!-- ======================================================== -->
  <script>
    const INITIAL_SCHOOLS = {schools_json};

    class SilabsEnterpriseApp {{
      constructor() {{
        this.schools = this.loadSchools();
        this.currentSchoolId = this.schools[0]?.id || null;
        this.currentTab = 'admin';
        this.schoolFilter = 'all';
        this.supabase = null;
        this.signaturePads = {{}};
      }}

      // --- PERSISTENCE ---
      loadSchools() {{
        try {{
          const saved = localStorage.getItem('silabs_enterprise_schools_v4');
          if (saved) {{
            const parsed = JSON.parse(saved);
            if (Array.isArray(parsed) && parsed.length > 0) return parsed;
          }}
        }} catch(e) {{
          console.error("Local persistence load error", e);
        }}
        return JSON.parse(JSON.stringify(INITIAL_SCHOOLS));
      }}

      saveSchools() {{
        try {{
          localStorage.setItem('silabs_enterprise_schools_v4', JSON.stringify(this.schools));
          const topBadge = document.getElementById('topSaveBadge');
          if (topBadge) {{
            topBadge.classList.remove('hidden');
            setTimeout(() => topBadge.classList.add('hidden'), 2500);
          }}
          const hdrLastSaved = document.getElementById('hdrLastSaved');
          if (hdrLastSaved) hdrLastSaved.innerText = new Date().toLocaleTimeString();
        }} catch(e) {{
          console.error("Save failure", e);
        }}
      }}

      getCurrentSchool() {{
        return this.schools.find(s => s.id === this.currentSchoolId) || this.schools[0];
      }}

      init() {{
        this.populateSchoolSelector();
        this.renderAll();
        this.initSignaturePads();
      }}

      renderAll() {{
        this.renderAdminDashboard();
        this.renderChecklist();
        this.renderPrintView();
        this.updateHeaderAndSidebar();
      }}

      // --- TABS & NAVIGATION ---
      setTab(tab) {{
        this.currentTab = tab;
        ['admin', 'checklist', 'approval', 'cloud'].forEach(t => {{
          const view = document.getElementById(`view-${{t}}`);
          const btn = document.getElementById(`nav-${{t}}`);
          if (view) view.classList.toggle('hidden', t !== tab);
          if (btn) {{
            if (t === tab) {{
              btn.className = "w-full flex items-center justify-between px-3 py-2.5 rounded-xl text-xs font-bold transition text-white bg-blue-600 shadow-sm shadow-blue-600/30";
            }} else {{
              btn.className = "w-full flex items-center justify-between px-3 py-2.5 rounded-xl text-xs font-medium text-slate-300 hover:text-white hover:bg-slate-800 transition";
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

      updateHeaderAndSidebar() {{
        const school = this.getCurrentSchool();
        if (!school) return;

        // Top Breadcrumb
        const breadcrumb = document.getElementById('topBreadcrumbSchoolName');
        if (breadcrumb) breadcrumb.innerText = school.name;

        // Sidebar Tenant Info
        const tenantEl = document.getElementById('sidebarTenantCode');
        if (tenantEl) tenantEl.innerText = school.tenantId || 'SL-TENANT-NONE';

        const statusEl = document.getElementById('sidebarStatusText');
        const dotEl = document.getElementById('sidebarStatusDot');
        if (statusEl) {{
          statusEl.innerText = school.status;
          if (school.status === 'APPROVED') {{
            statusEl.className = "px-2 py-0.5 rounded text-[10px] font-bold bg-emerald-500/10 text-emerald-400 border border-emerald-500/20";
            if (dotEl) dotEl.className = "w-2 h-2 rounded-full bg-emerald-400";
          }} else if (school.status === 'APPROVED WITH ACTIONS') {{
            statusEl.className = "px-2 py-0.5 rounded text-[10px] font-bold bg-amber-500/10 text-amber-400 border border-amber-500/20";
            if (dotEl) dotEl.className = "w-2 h-2 rounded-full bg-amber-400";
          }} else {{
            statusEl.className = "px-2 py-0.5 rounded text-[10px] font-bold bg-rose-500/10 text-rose-400 border border-rose-500/20";
            if (dotEl) dotEl.className = "w-2 h-2 rounded-full bg-rose-400";
          }}
        }}

        // Sidebar Nav Badge
        const readiness = this.calculateReadinessPercent(school);
        const readinessBadge = document.getElementById('navReadinessBadge');
        if (readinessBadge) readinessBadge.innerText = `${{readiness}}%`;

        const schoolsCountBadge = document.getElementById('navSchoolsCountBadge');
        if (schoolsCountBadge) schoolsCountBadge.innerText = this.schools.length;

        // Populate Sidebar Checklist Sections Tracker
        const sectionNav = document.getElementById('sidebarSectionNav');
        if (sectionNav) {{
          const sections = [
            {{ id: 'sec-1', label: '1. Purpose & Rules' }},
            {{ id: 'sec-2', label: '2. School Profile' }},
            {{ id: 'sec-3', label: '3. Academic Structure' }},
            {{ id: 'sec-4', label: '4. Roles & Permissions' }},
            {{ id: 'sec-5', label: '5. Modules' }},
            {{ id: 'sec-6', label: '6. Security & DR' }},
            {{ id: 'sec-7', label: '7. UAT Testing' }},
            {{ id: 'sec-8', label: '8. Change Log' }},
            {{ id: 'sec-9', label: '9. Formal Sign-off' }}
          ];

          sectionNav.innerHTML = sections.map(sec => `
            <a href="#${{sec.id}}" onclick="app.setTab('checklist')" class="flex items-center justify-between px-3 py-1.5 rounded-lg hover:bg-slate-800 hover:text-white transition group">
              <span class="truncate">${{sec.label}}</span>
              <svg class="w-3 h-3 text-slate-500 group-hover:text-blue-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
            </a>
          `).join('');
        }}
      }}

      // --- SECTION DATA DEFINITIONS ---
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

        // Header Project Inputs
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
          const isChecked = school.rules[r.key] || false;
          if (isChecked) sec1Checked++;
          return `
            <label class="flex items-start gap-3 p-3.5 rounded-xl bg-slate-850 border ${{isChecked ? 'border-emerald-500/40 bg-emerald-500/5' : 'border-slate-800'}} hover:border-slate-700 transition cursor-pointer">
              <input type="checkbox" onchange="app.toggleRule('${{r.key}}', this.checked)" ${{isChecked ? 'checked' : ''}} class="mt-0.5 accent-emerald-500 w-4 h-4 rounded">
              <span class="text-xs text-slate-200 select-none leading-relaxed">${{r.label}}</span>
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
            <tr class="hover:bg-slate-850/50">
              <td class="py-2.5 px-4 font-semibold text-slate-200">${{k.label}}</td>
              <td class="py-2.5 px-4">
                <input type="text" value="${{this.escapeHtml(item.value || '')}}" oninput="app.updateProfileField('${{k.key}}', this.value)" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded px-2.5 py-1 text-xs text-white outline-none">
              </td>
              <td class="py-2.5 px-4 text-center">
                <input type="checkbox" onchange="app.toggleProfileDone('${{k.key}}', this.checked)" ${{item.done ? 'checked' : ''}} class="accent-emerald-500 w-4 h-4 rounded cursor-pointer">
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
            <tr class="hover:bg-slate-850/50">
              <td class="py-2.5 px-4 font-semibold text-slate-200">${{k.label}}</td>
              <td class="py-2.5 px-4">
                <input type="text" value="${{this.escapeHtml(item.value || '')}}" oninput="app.updateAcademicValue('${{k.key}}', this.value)" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded px-2.5 py-1 text-xs text-white outline-none">
              </td>
              <td class="py-2.5 px-4 text-center">
                <input type="checkbox" onchange="app.toggleAcademicVerified('${{k.key}}', this.checked)" ${{item.verified ? 'checked' : ''}} class="accent-emerald-500 w-4 h-4 rounded cursor-pointer">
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
          <tr class="hover:bg-slate-850/50">
            <td class="py-2.5 px-4 font-bold text-blue-400">${{r.role}}</td>
            <td class="py-2.5 px-4 text-slate-300">${{r.permitted}}</td>
            <td class="py-2.5 px-4">
              <input type="text" value="${{this.escapeHtml(r.approvedBy || '')}}" oninput="app.updateRoleField(${{idx}}, 'approvedBy', this.value)" placeholder="Approved by / notes" class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded px-2.5 py-1 text-xs text-white outline-none">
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
            <label class="flex items-start gap-3 p-3.5 rounded-xl bg-slate-850 border ${{isChecked ? 'border-emerald-500/40 bg-emerald-500/5' : 'border-slate-800'}} hover:border-slate-700 transition cursor-pointer">
              <input type="checkbox" onchange="app.toggleRoleCheck('${{c.key}}', this.checked)" ${{isChecked ? 'checked' : ''}} class="mt-0.5 accent-emerald-500 w-4 h-4 rounded">
              <span class="text-xs text-slate-200 select-none leading-relaxed">${{c.label}}</span>
            </label>
          `;
        }}).join('');
        document.getElementById('sec4RoleChecksList').innerHTML = sec4ChecksHtml;
        document.getElementById('badgeSec4').innerText = `8 Roles (${{sec4CheckedCount}}/${{sec4Checks.length}} Checks)`;

        // Section 5: Modules (Interactive Segmented Button Controls)
        let sec5Configured = 0;
        const sec5Html = (school.modules || []).map((m, idx) => {{
          const isConfigured = m.status === 'Configured';
          if (isConfigured) sec5Configured++;
          return `
            <tr class="hover:bg-slate-850/50">
              <td class="py-3 px-4 font-bold text-slate-200">${{m.name}}</td>
              <td class="py-3 px-4 text-slate-400 text-[11px] leading-relaxed">${{m.settings}}</td>
              <td class="py-3 px-4 text-center">
                <div class="inline-flex rounded-lg bg-slate-800 p-0.5 border border-slate-700">
                  <button type="button" onclick="app.updateModuleStatus(${{idx}}, 'Configured')" class="px-2.5 py-1 rounded text-[11px] font-bold transition ${{m.status === 'Configured' ? 'bg-emerald-600 text-white shadow' : 'text-slate-400 hover:text-white'}}">
                    Configured
                  </button>
                  <button type="button" onclick="app.updateModuleStatus(${{idx}}, 'N/A')" class="px-2.5 py-1 rounded text-[11px] font-bold transition ${{m.status === 'N/A' ? 'bg-slate-700 text-slate-200 shadow' : 'text-slate-400 hover:text-white'}}">
                    N/A
                  </button>
                </div>
              </td>
              <td class="py-3 px-4">
                <input type="text" value="${{this.escapeHtml(m.notes || '')}}" oninput="app.updateModuleNotes(${{idx}}, this.value)" placeholder="Module specific parameters / integration credentials..." class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded px-2.5 py-1 text-xs text-white outline-none">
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
            <label class="flex items-start gap-3 p-3.5 rounded-xl bg-slate-850 border ${{isChecked ? 'border-emerald-500/40 bg-emerald-500/5' : 'border-slate-800'}} hover:border-slate-700 transition cursor-pointer">
              <input type="checkbox" onchange="app.toggleSecurityCheck('${{s.key}}', this.checked)" ${{isChecked ? 'checked' : ''}} class="mt-0.5 accent-emerald-500 w-4 h-4 rounded">
              <span class="text-xs text-slate-200 select-none leading-relaxed">${{s.label}}</span>
            </label>
          `;
        }}).join('');
        document.getElementById('sec6ChecksList').innerHTML = sec6Html;
        document.getElementById('inpSec6Notes').value = school.securityNotes || '';
        document.getElementById('badgeSec6').innerText = `${{sec6Passed}}/${{sec6Checks.length}} Passed`;

        // Section 7: Testing (Interactive 3-Way Segmented Control Buttons)
        let sec7Passed = 0;
        const sec7Html = (school.tests || []).map((t, idx) => {{
          if (t.status === 'Pass') sec7Passed++;
          return `
            <tr class="hover:bg-slate-850/50">
              <td class="py-3 px-4 font-bold text-slate-200">${{t.name}}</td>
              <td class="py-3 px-4 text-slate-400 text-[11px]">${{t.expected}}</td>
              <td class="py-3 px-4 text-center">
                <div class="inline-flex rounded-lg bg-slate-800 p-0.5 border border-slate-700">
                  <button type="button" onclick="app.updateTestStatus(${{idx}}, 'Pass')" class="px-2.5 py-1 rounded text-[11px] font-bold transition ${{t.status === 'Pass' ? 'bg-emerald-600 text-white shadow' : 'text-slate-400 hover:text-white'}}">
                    Pass
                  </button>
                  <button type="button" onclick="app.updateTestStatus(${{idx}}, 'Fail')" class="px-2.5 py-1 rounded text-[11px] font-bold transition ${{t.status === 'Fail' ? 'bg-rose-600 text-white shadow' : 'text-slate-400 hover:text-white'}}">
                    Fail
                  </button>
                  <button type="button" onclick="app.updateTestStatus(${{idx}}, 'N/A')" class="px-2.5 py-1 rounded text-[11px] font-bold transition ${{t.status === 'N/A' ? 'bg-slate-700 text-slate-200 shadow' : 'text-slate-400 hover:text-white'}}">
                    N/A
                  </button>
                </div>
              </td>
              <td class="py-3 px-4">
                <input type="text" value="${{this.escapeHtml(t.notes || '')}}" oninput="app.updateTestNotes(${{idx}}, this.value)" placeholder="Defect reference or test evidence log..." class="w-full bg-slate-850 border border-slate-700 focus:border-blue-500 rounded px-2.5 py-1 text-xs text-white outline-none">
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
          <tr class="hover:bg-slate-850/50">
            <td class="py-2.5 px-4 font-mono text-slate-400">${{c.date}}</td>
            <td class="py-2.5 px-4 text-white font-medium">${{this.escapeHtml(c.setting)}}</td>
            <td class="py-2.5 px-4 text-slate-300">${{this.escapeHtml(c.reason)}}</td>
            <td class="py-2.5 px-4 text-slate-300 font-mono">${{this.escapeHtml(c.changedBy)}}</td>
            <td class="py-2.5 px-4 text-blue-400 font-mono">${{this.escapeHtml(c.verifiedBy)}}</td>
            <td class="py-2.5 px-4 text-center">
              <button onclick="app.deleteChangeLogRow(${{idx}})" class="text-rose-400 hover:text-rose-300 font-bold">&times;</button>
            </td>
          </tr>
        `).join('');
        document.getElementById('sec8TableBody').innerHTML = sec8Html || '<tr><td colspan="6" class="p-4 text-center text-slate-500">No change log records registered.</td></tr>';

        // Section 9: Approval Checks
        const sec9Checks = this.getSection9ApprovalChecks();
        const sec9Html = sec9Checks.map(a => {{
          const isChecked = school.approvalChecks[a.key] || false;
          return `
            <label class="flex items-start gap-3 p-3.5 rounded-xl bg-slate-850 border ${{isChecked ? 'border-emerald-500/40 bg-emerald-500/5' : 'border-slate-800'}} hover:border-slate-700 transition cursor-pointer">
              <input type="checkbox" onchange="app.toggleApprovalCheck('${{a.key}}', this.checked)" ${{isChecked ? 'checked' : ''}} class="mt-0.5 accent-emerald-500 w-4 h-4 rounded">
              <span class="text-xs text-slate-200 select-none leading-relaxed">${{a.label}}</span>
            </label>
          `;
        }}).join('');
        document.getElementById('sec9ApprovalChecksList').innerHTML = sec9Html;
        document.getElementById('inpSec9Outstanding').value = school.outstandingItems || '';

        // Approval Status Radios
        document.querySelectorAll('input[name="approvalStatus"]').forEach(r => {{
          r.checked = (r.value === school.approvalStatus);
        }});

        // Signatures Names & Dates
        const sigs = school.signatures || {{}};
        document.getElementById('sigOfficerName').value = sigs.configOfficer?.name || '';
        document.getElementById('sigOfficerDate').value = sigs.configOfficer?.date || '';
        document.getElementById('sigSchoolName').value = sigs.schoolRep?.name || '';
        document.getElementById('sigSchoolDate').value = sigs.schoolRep?.date || '';
        document.getElementById('sigPmName').value = sigs.projectManager?.name || '';
        document.getElementById('sigPmDate').value = sigs.projectManager?.date || '';
      }}

      // --- RENDER ADMIN DASHBOARD ---
      renderAdminDashboard() {{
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
        document.getElementById('kpiApprovedPercent').innerText = totalSchools ? `${{Math.round((approvedSchools / totalSchools) * 100)}}% Ready` : '0%';
        document.getElementById('kpiActionSchools').innerText = `${{actionSchools}} Pending Actions`;
        document.getElementById('kpiTestsPassed').innerText = totalPassed;
        document.getElementById('kpiTestsTotal').innerText = `/ ${{totalTests}} Total Tests`;
        document.getElementById('kpiTestPassRate').innerText = totalTests ? `${{Math.round((totalPassed / totalTests) * 100)}}% Pass Rate` : '0%';
        document.getElementById('kpiCriticalDefects').innerText = totalDefects;

        this.renderPipelineTable();
        this.renderActiveSchoolDeepDive();
      }}

      calculateReadinessPercent(school) {{
        let totalWeight = 0;
        let earned = 0;

        const s1Keys = this.getSection1RulesDefinitions();
        s1Keys.forEach(k => {{ totalWeight++; if (school.rules[k.key]) earned++; }});

        const s2Keys = this.getSection2ProfileKeys();
        s2Keys.forEach(k => {{ totalWeight++; if (school.profile[k.key]?.done) earned++; }});

        const s3Keys = this.getSection3AcademicKeys();
        s3Keys.forEach(k => {{ totalWeight++; if (school.academic[k.key]?.verified) earned++; }});

        const s4Keys = this.getSection4RoleChecks();
        s4Keys.forEach(k => {{ totalWeight++; if (school.roleChecks[k.key]) earned++; }});

        (school.modules || []).forEach(m => {{ totalWeight++; if (m.status === 'Configured') earned++; }});

        const s6Keys = this.getSection6SecurityChecks();
        s6Keys.forEach(k => {{ totalWeight++; if (school.securityChecks[k.key]) earned++; }});

        (school.tests || []).forEach(t => {{ totalWeight++; if (t.status === 'Pass') earned++; }});

        const s9Keys = this.getSection9ApprovalChecks();
        s9Keys.forEach(k => {{ totalWeight++; if (school.approvalChecks[k.key]) earned++; }});

        return Math.round((earned / totalWeight) * 100);
      }}

      renderPipelineTable() {{
        const tbody = document.getElementById('pipelineTableBody');
        if (!tbody) return;

        let filtered = this.schools;
        if (this.schoolFilter === 'approved') {{
          filtered = this.schools.filter(s => s.status === 'APPROVED');
        }} else if (this.schoolFilter === 'actions') {{
          filtered = this.schools.filter(s => s.status === 'APPROVED WITH ACTIONS');
        }} else if (this.schoolFilter === 'not_approved') {{
          filtered = this.schools.filter(s => s.status === 'NOT APPROVED');
        }}

        document.getElementById('pipelineCountPill').innerText = `${{filtered.length}} Institutions`;

        tbody.innerHTML = filtered.map(s => {{
          const percent = this.calculateReadinessPercent(s);
          const isSelected = s.id === this.currentSchoolId;
          const passedCount = (s.tests || []).filter(t => t.status === 'Pass').length;
          const defectCount = (s.tests || []).filter(t => t.status === 'Fail').length;

          let statusClass = "bg-emerald-500/10 text-emerald-400 border-emerald-500/20";
          if (s.status === 'APPROVED WITH ACTIONS') statusClass = "bg-amber-500/10 text-amber-400 border-amber-500/20";
          if (s.status === 'NOT APPROVED') statusClass = "bg-rose-500/10 text-rose-400 border-rose-500/20";

          return `
            <tr class="hover:bg-slate-850/60 ${{isSelected ? 'bg-slate-850/40' : ''}} transition">
              <td class="py-3.5 px-5">
                <div class="font-extrabold text-white text-xs hover:text-blue-400 cursor-pointer" onclick="app.switchSchool('${{s.id}}')">${{s.name}}</div>
                <div class="text-[10px] font-mono text-slate-500">${{s.tenantId || 'NO-ID'}} • Focal: ${{s.schoolFocalPerson || 'N/A'}}</div>
              </td>
              <td class="py-3.5 px-5">
                <div class="flex items-center justify-between text-[11px] mb-1 font-mono">
                  <span class="text-slate-400">Readiness</span>
                  <span class="font-bold text-white">${{percent}}%</span>
                </div>
                <div class="w-full bg-slate-800 h-1.5 rounded-full overflow-hidden">
                  <div class="h-full rounded-full ${{percent >= 80 ? 'bg-emerald-500' : (percent >= 50 ? 'bg-amber-500' : 'bg-rose-500')}}" style="width: ${{percent}}%"></div>
                </div>
              </td>
              <td class="py-3.5 px-5 text-center">
                <span class="inline-block px-2.5 py-0.5 rounded text-[10px] font-bold border ${{statusClass}}">
                  ${{s.status}}
                </span>
              </td>
              <td class="py-3.5 px-5 text-center font-mono font-bold text-emerald-400">
                ${{passedCount}}/${{s.tests?.length || 11}}
              </td>
              <td class="py-3.5 px-5 text-center font-mono font-bold ${{defectCount > 0 ? 'text-rose-400' : 'text-slate-500'}}">
                ${{defectCount}}
              </td>
              <td class="py-3.5 px-5 font-mono text-slate-300">
                ${{s.targetGoLiveDate || 'TBD'}}
              </td>
              <td class="py-3.5 px-5 text-slate-300">
                ${{s.implementationPm || 'Unassigned'}}
              </td>
              <td class="py-3.5 px-5 text-right">
                <button onclick="app.switchSchool('${{s.id}}'); app.setTab('checklist')" class="px-3 py-1 rounded-lg text-[11px] font-bold text-white bg-blue-600 hover:bg-blue-500 transition shadow-sm">
                  Checklist
                </button>
              </td>
            </tr>
          `;
        }}).join('');
      }}

      setSchoolFilter(filter) {{
        this.schoolFilter = filter;
        ['all', 'approved', 'actions', 'not_approved'].forEach(f => {{
          const btn = document.getElementById(`filter-${{f}}`);
          if (btn) {{
            if (f === filter) {{
              btn.className = "px-3 py-1 rounded-lg font-semibold text-white bg-blue-600 shadow-sm";
            }} else {{
              btn.className = "px-3 py-1 rounded-lg font-medium text-slate-400 hover:text-white";
            }}
          }}
        }});
        this.renderPipelineTable();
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
          const circumference = 2 * Math.PI * 22;
          const offset = circumference - (percent / 100) * circumference;
          circle.style.strokeDasharray = `${{circumference}}`;
          circle.style.strokeDashoffset = `${{offset}}`;
          circle.style.stroke = percent >= 80 ? '#10b981' : (percent >= 50 ? '#f59e0b' : '#ef4444');
        }}

        // Section Breakdown Gauges
        const s1Keys = this.getSection1RulesDefinitions();
        const s1Earned = s1Keys.filter(k => school.rules[k.key]).length;
        document.getElementById('statSec1').innerText = `${{s1Earned}}/${{s1Keys.length}}`;
        document.getElementById('barSec1').style.width = `${{(s1Earned/s1Keys.length)*100}}%`;

        const s2Keys = this.getSection2ProfileKeys();
        const s2Earned = s2Keys.filter(k => school.profile[k.key]?.done).length;
        document.getElementById('statSec2').innerText = `${{s2Earned}}/${{s2Keys.length}}`;
        document.getElementById('barSec2').style.width = `${{(s2Earned/s2Keys.length)*100}}%`;

        const s3Keys = this.getSection3AcademicKeys();
        const s3Earned = s3Keys.filter(k => school.academic[k.key]?.verified).length;
        document.getElementById('statSec3').innerText = `${{s3Earned}}/${{s3Keys.length}}`;
        document.getElementById('barSec3').style.width = `${{(s3Earned/s3Keys.length)*100}}%`;

        const s4Keys = this.getSection4RoleChecks();
        const s4Earned = s4Keys.filter(k => school.roleChecks[k.key]).length;
        document.getElementById('statSec4').innerText = `8 Roles (${{s4Earned}}/${{s4Keys.length}})`;
        document.getElementById('barSec4').style.width = `${{(s4Earned/s4Keys.length)*100}}%`;

        const s5Earned = (school.modules || []).filter(m => m.status === 'Configured').length;
        document.getElementById('statSec5').innerText = `${{s5Earned}}/${{school.modules?.length || 12}}`;
        document.getElementById('barSec5').style.width = `${{(s5Earned/(school.modules?.length || 12))*100}}%`;

        const s6Keys = this.getSection6SecurityChecks();
        const s6Earned = s6Keys.filter(k => school.securityChecks[k.key]).length;
        document.getElementById('statSec6').innerText = `${{s6Earned}}/${{s6Keys.length}}`;
        document.getElementById('barSec6').style.width = `${{(s6Earned/s6Keys.length)*100}}%`;

        const s7Earned = (school.tests || []).filter(t => t.status === 'Pass').length;
        document.getElementById('statSec7').innerText = `${{s7Earned}}/${{school.tests?.length || 11}} Passed`;
        document.getElementById('barSec7').style.width = `${{(s7Earned/(school.tests?.length || 11))*100}}%`;

        document.getElementById('statSec8').innerText = `${{school.changeLog?.length || 0}} Entries`;
        document.getElementById('statSec9').innerText = school.status || school.approvalStatus;

        // UAT Pills Scoreboard
        const pillsContainer = document.getElementById('testPillsGrid');
        if (pillsContainer) {{
          pillsContainer.innerHTML = (school.tests || []).map(t => {{
            let pillColor = "border-slate-700 bg-slate-800 text-slate-300";
            if (t.status === 'Pass') pillColor = "border-emerald-500/30 bg-emerald-500/10 text-emerald-400";
            if (t.status === 'Fail') pillColor = "border-rose-500/30 bg-rose-500/10 text-rose-400";
            return `
              <div class="p-2 rounded-lg border ${{pillColor}} text-[11px] font-semibold flex items-center justify-between">
                <span class="truncate">${{t.name}}</span>
                <span class="font-mono text-[10px] ml-1 uppercase font-bold">${{t.status}}</span>
              </div>
            `;
          }}).join('');
          document.getElementById('testScoreboardSummary').innerText = `${{s7Earned}}/${{school.tests?.length || 11}} Passed`;
        }}

        // Defects List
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
              badge.className = "text-xs font-mono px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 border border-emerald-500/20";
            }}
          }} else {{
            const itemsHtml = failedTests.map(f => `
              <div class="p-3 rounded-lg bg-rose-500/10 border border-rose-500/20 text-rose-300 space-y-1">
                <div class="flex items-center justify-between font-bold">
                  <span class="text-rose-400 font-semibold">TEST FAILED: ${{f.name}}</span>
                  <span class="text-[10px] uppercase font-mono px-1.5 py-0.5 bg-rose-500/20 rounded font-bold">BLOCKER</span>
                </div>
                <p class="text-[11px] text-slate-300">${{this.escapeHtml(f.notes || 'No defect notes recorded')}}</p>
              </div>
            `).join('');

            const criticalNotes = (school.criticalDefects && !school.criticalDefects.toLowerCase().includes('none')) ? `
              <div class="p-3 rounded-lg bg-amber-500/10 border border-amber-500/20 text-amber-300">
                <span class="font-bold text-amber-400 uppercase text-[10px] block mb-0.5">Critical Action Required:</span>
                <p class="text-[11px]">${{this.escapeHtml(school.criticalDefects)}}</p>
              </div>
            ` : '';

            defectContainer.innerHTML = itemsHtml + criticalNotes;
            if (badge) {{
              badge.innerText = `${{failedTests.length}} Blockers`;
              badge.className = "text-xs font-mono px-2 py-0.5 rounded bg-rose-500/10 text-rose-400 border border-rose-500/20";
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
            <td class="border border-slate-400 p-1.5 font-semibold">${{r.domain}}</td>
            <td class="border border-slate-400 p-1.5 text-center font-mono font-bold">${{r.count}}</td>
            <td class="border border-slate-400 p-1.5">${{r.status}}</td>
          </tr>
        `).join('');

        document.getElementById('prtOutstandingItems').innerText = school.outstandingItems || 'None recorded. Ready for live migration.';

        const sigs = school.signatures || {{}};
        document.getElementById('prtOfficerName').innerText = sigs.configOfficer?.name || school.configOfficer || '-';
        document.getElementById('prtOfficerSign').innerText = sigs.configOfficer?.signature || 'Digitally Signed';
        document.getElementById('prtOfficerDate').innerText = sigs.configOfficer?.date || '-';

        document.getElementById('prtSchoolRepName').innerText = sigs.schoolRep?.name || school.schoolFocalPerson || '-';
        document.getElementById('prtSchoolRepSign').innerText = sigs.schoolRep?.signature || 'Digitally Signed';
        document.getElementById('prtSchoolRepDate').innerText = sigs.schoolRep?.date || '-';

        document.getElementById('prtPmName').innerText = sigs.projectManager?.name || school.implementationPm || '-';
        document.getElementById('prtPmSign').innerText = sigs.projectManager?.signature || 'Digitally Signed';
        document.getElementById('prtPmDate').innerText = sigs.projectManager?.date || '-';
      }}

      // --- DIGITAL SIGNATURE CANVAS CONTROLS ---
      initSignaturePads() {{
        ['pad-officer', 'pad-school', 'pad-pm'].forEach(padId => {{
          const canvas = document.getElementById(padId);
          if (!canvas) return;
          const ctx = canvas.getContext('2d');
          ctx.strokeStyle = '#0f172a';
          ctx.lineWidth = 2.5;
          ctx.lineCap = 'round';
          ctx.lineJoin = 'round';

          let drawing = false;

          const getPos = (e) => {{
            const rect = canvas.getBoundingClientRect();
            const clientX = e.touches ? e.touches[0].clientX : e.clientX;
            const clientY = e.touches ? e.touches[0].clientY : e.clientY;
            return {{
              x: (clientX - rect.left) * (canvas.width / rect.width),
              y: (clientY - rect.top) * (canvas.height / rect.height)
            }};
          }};

          const start = (e) => {{
            e.preventDefault();
            drawing = true;
            const pos = getPos(e);
            ctx.beginPath();
            ctx.moveTo(pos.x, pos.y);
          }};

          const move = (e) => {{
            if (!drawing) return;
            e.preventDefault();
            const pos = getPos(e);
            ctx.lineTo(pos.x, pos.y);
            ctx.stroke();
          }};

          const stop = () => {{
            if (!drawing) return;
            drawing = false;
            this.saveCanvasSignature(padId);
          }};

          canvas.addEventListener('mousedown', start);
          canvas.addEventListener('mousemove', move);
          window.addEventListener('mouseup', stop);

          canvas.addEventListener('touchstart', start, {{ passive: false }});
          canvas.addEventListener('touchmove', move, {{ passive: false }});
          window.addEventListener('touchend', stop);

          this.signaturePads[padId] = {{ canvas, ctx }};
        }});
      }}

      clearSignature(padId) {{
        const pad = this.signaturePads[padId];
        if (!pad) return;
        pad.ctx.clearRect(0, 0, pad.canvas.width, pad.canvas.height);
        this.saveCanvasSignature(padId);
      }}

      saveCanvasSignature(padId) {{
        const school = this.getCurrentSchool();
        if (!school) return;
        const pad = this.signaturePads[padId];
        if (!pad) return;

        let party = 'configOfficer';
        if (padId === 'pad-school') party = 'schoolRep';
        if (padId === 'pad-pm') party = 'projectManager';

        if (!school.signatures) school.signatures = {{}};
        if (!school.signatures[party]) school.signatures[party] = {{}};
        school.signatures[party].signature = "Digitally Verified";
        this.saveSchools();
      }}

      // --- MUTATION HANDLERS (CHECKLIST REACTIVITY) ---
      updateCurrentSchoolField(field, value) {{
        const school = this.getCurrentSchool();
        if (!school) return;
        school[field] = value;
        this.saveSchools();
        this.updateHeaderAndSidebar();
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
        this.updateHeaderAndSidebar();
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
          alert('Please enter an official school name.');
          return;
        }}
        const tenantId = document.getElementById('modalTenantId').value.trim();
        const pm = document.getElementById('modalPm').value.trim();
        const officer = document.getElementById('modalOfficer').value.trim();
        const date = document.getElementById('modalTargetDate').value;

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

      // --- BACKUP & THEME ---
      exportAllSchools() {{
        const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(this.schools, null, 2));
        const a = document.createElement('a');
        a.setAttribute("href", dataStr);
        a.setAttribute("download", `silabs_enterprise_schools_${{new Date().toISOString().split('T')[0]}}.json`);
        document.body.appendChild(a);
        a.click();
        a.remove();
      }}

      toggleTheme() {{
        const html = document.documentElement;
        html.classList.toggle('dark');
        const isDark = html.classList.contains('dark');
        document.body.className = isDark 
          ? "min-h-screen flex bg-slate-950 text-slate-100 transition-colors duration-200"
          : "min-h-screen flex bg-slate-50 text-slate-900 transition-colors duration-200";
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
        this.setSupabaseStatus('Supabase credentials saved successfully.', 'emerald');
      }}

      async testSupabaseConnection() {{
        this.saveSupabaseConfig();
        if (!this.supabase) {{
          this.setSupabaseStatus('Please provide both Project URL and Anon API Key.', 'rose');
          return;
        }}
        this.setSupabaseStatus('Connecting to Supabase...', 'blue');
        try {{
          const {{ data, error }} = await this.supabase
            .from('silabs_school_configurations')
            .select('id')
            .limit(1);

          if (error) throw error;
          this.setSupabaseStatus(`Connection successful! Connected to 'silabs_school_configurations'.`, 'emerald');
        }} catch(err) {{
          this.setSupabaseStatus(`Connection notice: ${{err.message || 'Verify credentials or initialize table using SQL below.'}}`, 'amber');
        }}
      }}

      async syncToSupabase() {{
        this.saveSupabaseConfig();
        if (!this.supabase) {{
          alert('Please enter your Supabase URL and Key first.');
          return;
        }}
        this.setSupabaseStatus('Pushing records to Supabase...', 'blue');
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
        this.setSupabaseStatus('Pulling records from Supabase...', 'blue');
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
        let colorDot = 'bg-blue-400';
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
          alert('Could not auto-copy. Please select and copy manually.');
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

    const app = new SilabsEnterpriseApp();
    window.app = app;
    window.addEventListener('DOMContentLoaded', () => {{
      app.init();
    }});
  </script>
</body>
</html>
'''
    with open(INDEX_PATH, "w", encoding="utf-8") as f:
        f.write(html)
    print("Successfully built professional enterprise index.html at", INDEX_PATH)

if __name__ == "__main__":
    generate_pro_html()
