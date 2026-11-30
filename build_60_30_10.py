# -*- coding: utf-8 -*-
"""
Generator for Silicon Labs School System Configuration & Admin Dashboard
Strictly following the 60-30-10 Design Rule:
- 60% Dominant Canvas: Crisp Clean White (#FFFFFF / #F8F9FA)
- 30% Structural Hierarchy: Jet Black (#0A0A0C / #111116)
- 10% High-Impact Accent: Vivid Lemon Green (#CCFF00 / #D4FF00)
Includes full Supabase Cloud Sync & Local Persistence.
"""

import json
import os
from data_module import DEFAULT_SCHOOLS

OUTPUT_PATH = r"C:\Users\miskr\.gemini\antigravity\scratch\silabs-tech-checklist\index.html"

def build():
    schools_json = json.dumps(DEFAULT_SCHOOLS)
    
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Silicon Labs — School System Configuration & Admin Dashboard</title>
  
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
            lemon: {{
              DEFAULT: '#CCFF00',
              hover: '#B5E600',
              light: '#E5FF80',
              text: '#0A0A0C'
            }},
            jet: {{
              DEFAULT: '#0A0A0C',
              surface: '#111116',
              elevated: '#1A1A22',
              border: '#242430'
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
    /* ============================================================
       60 - 30 - 10 COLOR SYSTEM CSS SPECIFICATION
       60% Dominant Canvas: White (#FFFFFF / #F8F9FA)
       30% Structural Hierarchy: Jet Black (#0A0A0C / #111116)
       10% High-Impact Accent: Lemon Green (#CCFF00)
       ============================================================ */
    
    :root {{
      --c-dom-bg: #F8F9FA;
      --c-dom-card: #FFFFFF;
      --c-dom-subtle: #F1F3F5;
      --c-border: #E5E7EB;
      --c-border-strong: #0A0A0C;
      --c-struct-text: #0A0A0C;
      --c-struct-muted: #4B5563;
      --c-struct-header: #0A0A0C;
      --c-struct-badge: #0A0A0C;
      --c-accent-lemon: #CCFF00;
      --c-accent-lemon-hover: #B5E600;
      --c-accent-lemon-text: #0A0A0C;
      --c-card-shadow: 0 4px 20px -2px rgba(10, 10, 12, 0.05);
    }}

    .dark-mode {{
      --c-dom-bg: #050507;
      --c-dom-card: #0D0E12;
      --c-dom-subtle: #14151B;
      --c-border: #22242D;
      --c-border-strong: #FFFFFF;
      --c-struct-text: #FFFFFF;
      --c-struct-muted: #9CA3AF;
      --c-struct-header: #000000;
      --c-struct-badge: #14151B;
      --c-accent-lemon: #CCFF00;
      --c-accent-lemon-hover: #B5E600;
      --c-accent-lemon-text: #0A0A0C;
      --c-card-shadow: 0 8px 30px rgba(0, 0, 0, 0.4);
    }}

    body {{
      font-family: 'Inter', system-ui, sans-serif;
      background-color: var(--c-dom-bg);
      color: var(--c-struct-text);
      transition: background-color 0.2s ease, color 0.2s ease;
    }}

    .app-card {{
      background-color: var(--c-dom-card);
      border: 1px solid var(--c-border);
      box-shadow: var(--c-card-shadow);
      transition: border-color 0.2s ease, box-shadow 0.2s ease;
    }}

    .app-card-elevated {{
      background-color: var(--c-dom-card);
      border: 2px solid var(--c-border-strong);
      box-shadow: 0 10px 25px -5px rgba(0,0,0,0.08);
    }}

    .subtle-bg {{
      background-color: var(--c-dom-subtle);
    }}

    .btn-lemon {{
      background-color: #CCFF00;
      color: #0A0A0C;
      font-weight: 700;
      border: 1px solid #B5E600;
      box-shadow: 0 2px 8px rgba(204, 255, 0, 0.25);
      transition: all 0.15s ease;
    }}
    .btn-lemon:hover {{
      background-color: #B5E600;
      box-shadow: 0 4px 14px rgba(204, 255, 0, 0.4);
      transform: translateY(-1px);
    }}

    .btn-black {{
      background-color: #0A0A0C;
      color: #FFFFFF;
      font-weight: 600;
      border: 1px solid #1A1A22;
      transition: all 0.15s ease;
    }}
    .btn-black:hover {{
      background-color: #1A1A22;
      color: #CCFF00;
    }}

    .btn-white {{
      background-color: #FFFFFF;
      color: #0A0A0C;
      font-weight: 600;
      border: 1px solid #E5E7EB;
      transition: all 0.15s ease;
    }}
    .btn-white:hover {{
      background-color: #F8F9FA;
      border-color: #0A0A0C;
    }}

    .segmented-pill-active {{
      background-color: #CCFF00 !important;
      color: #0A0A0C !important;
      font-weight: 800 !important;
      border-color: #CCFF00 !important;
      box-shadow: 0 2px 6px rgba(204, 255, 0, 0.3);
    }}

    .segmented-pill-inactive {{
      background-color: transparent;
      color: var(--c-struct-muted);
      border-color: var(--c-border);
    }}
    .segmented-pill-inactive:hover {{
      color: var(--c-struct-text);
      border-color: var(--c-struct-text);
    }}

    .signature-canvas {{
      touch-action: none;
      cursor: crosshair;
      background-color: #FFFFFF;
    }}

    .custom-scroll::-webkit-scrollbar {{
      width: 6px;
      height: 6px;
    }}
    .custom-scroll::-webkit-scrollbar-thumb {{
      background: #CBD5E1;
      border-radius: 4px;
    }}
    .custom-scroll::-webkit-scrollbar-thumb:hover {{
      background: #94A3B8;
    }}

    @media print {{
      .no-print {{ display: none !important; }}
      .print-only {{ display: block !important; }}
      body {{
        background: #FFFFFF !important;
        color: #000000 !important;
      }}
      .app-card {{
        border: 1px solid #000000 !important;
        background: #FFFFFF !important;
        color: #000000 !important;
        box-shadow: none !important;
        page-break-inside: avoid;
      }}
      .print-table th, .print-table td {{
        border: 1px solid #000000 !important;
        color: #000000 !important;
        padding: 6px 10px !important;
      }}
    }}
    .print-only {{ display: none; }}
  </style>
</head>
<body class="min-h-screen flex flex-col">

  <!-- ================================================================= -->
  <!-- 1. TOP HEADER: 30% JET BLACK WITH 10% LEMON ACCENTS & 60-30-10 BADGE -->
  <!-- ================================================================= -->
  <header class="no-print sticky top-0 z-50 bg-[#0A0A0C] text-white border-b border-[#242430] px-4 lg:px-8 py-3 shadow-xl">
    <div class="max-w-[1600px] mx-auto flex flex-wrap items-center justify-between gap-4">
      
      <!-- Brand & Title -->
      <div class="flex items-center gap-4">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-[#CCFF00] text-[#0A0A0C] flex items-center justify-center font-black text-lg tracking-tighter shadow-md">
            SL
          </div>
          <div>
            <div class="flex items-center gap-2">
              <span class="text-[10px] font-black tracking-widest uppercase bg-[#CCFF00] text-[#0A0A0C] px-2 py-0.5 rounded font-mono">
                SILICON LABS
              </span>
              <span class="text-xs text-white/70 font-mono uppercase tracking-tight">SCHOOL SYSTEM CONFIGURATION</span>
            </div>
            <h1 class="text-sm md:text-base font-extrabold text-white tracking-tight mt-0.5">
              Configuration Checklist & Admin Governance
            </h1>
          </div>
        </div>

        <!-- 60-30-10 Rule Visual Indicator Badge -->
        <div class="hidden xl:flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-white/10 border border-white/15 text-[11px] font-mono">
          <span class="w-2.5 h-2.5 rounded-full bg-white inline-block border border-black/30"></span>
          <span class="text-white/80">60% White</span>
          <span class="text-white/40">·</span>
          <span class="w-2.5 h-2.5 rounded-full bg-[#0A0A0C] inline-block border border-white/50"></span>
          <span class="text-white/80">30% Black</span>
          <span class="text-white/40">·</span>
          <span class="w-2.5 h-2.5 rounded-full bg-[#CCFF00] inline-block"></span>
          <span class="text-[#CCFF00] font-bold">10% Lemon</span>
        </div>

        <!-- School Selector -->
        <div class="relative ml-2 pl-4 border-l border-white/20 hidden md:block">
          <div class="text-[10px] uppercase font-mono text-white/50 font-semibold tracking-wider">Active Institution</div>
          <div class="flex items-center gap-2 mt-0.5">
            <select id="schoolSelector" onchange="app.switchSchool(this.value)" class="bg-[#1A1A22] text-white text-xs font-semibold px-3 py-1.5 rounded-lg border border-white/20 hover:border-[#CCFF00] focus:outline-none focus:border-[#CCFF00] transition cursor-pointer">
              <!-- Populated via JS -->
            </select>
            <span id="activeSchoolStatusBadge" class="text-[10px] font-bold px-2 py-0.5 rounded font-mono">
              <!-- Badge -->
            </span>
          </div>
        </div>
      </div>

      <!-- Action Navigations -->
      <div class="flex items-center gap-2.5 flex-wrap">
        
        <!-- View Switcher (Segmented Control) -->
        <div class="flex items-center bg-[#1A1A22] p-1 rounded-xl border border-white/15 text-xs font-semibold">
          <button id="navBtnChecklist" onclick="app.switchView('checklist')" class="px-3.5 py-1.5 rounded-lg transition-all flex items-center gap-1.5 segmented-pill-active">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-6 9l2 2 4-4"></path></svg>
            <span>Checklist & Approval</span>
          </button>
          <button id="navBtnDashboard" onclick="app.switchView('dashboard')" class="px-3.5 py-1.5 rounded-lg transition-all flex items-center gap-1.5 text-white/70 hover:text-white">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"></path></svg>
            <span>Admin Dashboard</span>
          </button>
        </div>

        <!-- Supabase Cloud Connection Button (10% Lemon Accent) -->
        <button onclick="app.openSupabaseModal()" id="supabaseStatusButton" class="btn-lemon flex items-center gap-1.5 px-3 py-1.5 rounded-xl text-xs font-bold tracking-tight">
          <svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 24 24"><path d="M21.362 9.354H12V.396a.396.396 0 0 0-.716-.233L.22 14.24a.396.396 0 0 0 .313.637H12v8.958a.396.396 0 0 0 .716.233l11.064-14.077a.396.396 0 0 0-.418-.637z"/></svg>
          <span id="supabaseBtnLabel">Supabase Sync</span>
        </button>

        <!-- GitHub Repository Link -->
        <a href="https://github.com/miskrdires1-ctrl/checklist-" target="_blank" rel="noopener noreferrer" class="btn-black flex items-center gap-1.5 px-3 py-1.5 rounded-xl text-xs hover:text-[#CCFF00]">
          <svg class="w-3.5 h-3.5 fill-current" viewBox="0 0 24 24"><path fill-rule="evenodd" clip-rule="evenodd" d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.53 1.032 1.53 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0112 6.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0022 12.017C22 6.484 17.522 2 12 2z"/></svg>
          <span>GitHub</span>
        </a>

        <!-- Print A4 Official Document -->
        <button onclick="window.print()" class="btn-black flex items-center gap-1.5 px-3 py-1.5 rounded-xl text-xs">
          <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 17h2a2 2 0 002-2v-4a2 2 0 00-2-2H5a2 2 0 00-2 2v4a2 2 0 002 2h2m2 4h6a2 2 0 002-2v-4a2 2 0 00-2-2H9a2 2 0 00-2 2v4a2 2 0 002 2zm8-12V5a2 2 0 00-2-2H9a2 2 0 00-2 2v4h10z"></path></svg>
          <span>Print / PDF</span>
        </button>

        <!-- Theme Mode Toggle (Crisp White 60-30-10 vs Obsidian 60-30-10) -->
        <button onclick="app.toggleTheme()" id="themeToggleBtn" title="Toggle 60-30-10 Light/Dark mode" class="w-8 h-8 rounded-xl bg-[#1A1A22] border border-white/20 flex items-center justify-center text-white/80 hover:text-[#CCFF00] hover:border-[#CCFF00] transition">
          <span id="themeIcon">☀️</span>
        </button>
      </div>

    </div>
  </header>

  <!-- ================================================================= -->
  <!-- PERSISTENT NOTIFICATION / SUPABASE REAL-TIME STATUS BAR -->
  <!-- ================================================================= -->
  <div class="no-print bg-[#0A0A0C] border-b border-black/10 px-4 py-1.5 text-xs font-mono text-white/90 flex items-center justify-between">
    <div class="max-w-[1600px] mx-auto w-full flex items-center justify-between gap-4">
      <div class="flex items-center gap-3">
        <span class="flex h-2 w-2 relative">
          <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-[#CCFF00] opacity-75"></span>
          <span class="relative inline-flex rounded-full h-2 w-2 bg-[#CCFF00]"></span>
        </span>
        <span id="statusBarText">System ready. Real-time changes persisted locally & synced with Supabase.</span>
      </div>
      <div class="flex items-center gap-4 text-[11px] text-white/70">
        <span id="activeSchoolSyncStatus">Institution: <strong class="text-white" id="statusSchoolName">Bole International Academy</strong></span>
        <span>·</span>
        <span id="lastSavedIndicator" class="text-[#CCFF00]">Auto-saved locally</span>
      </div>
    </div>
  </div>

  <!-- ================================================================= -->
  <!-- MAIN WORKSPACE CONTAINER (60% DOMINANT CANVAS) -->
  <!-- ================================================================= -->
  <main class="flex-1 max-w-[1600px] w-full mx-auto px-4 lg:px-8 py-6">
    
    <!-- =============================================================== -->
    <!-- VIEW 1: 9-SECTION CONFIGURATION CHECKLIST & APPROVAL RECORD    -->
    <!-- =============================================================== -->
    <div id="viewChecklist" class="space-y-8">
      
      <!-- DOCUMENT BANNER (HIGH-CONTRAST 30% JET BLACK WITH 10% LEMON BADGES) -->
      <div class="app-card rounded-2xl p-6 lg:p-8 border border-gray-200">
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-6 pb-6 border-b border-gray-200">
          <div>
            <div class="flex items-center gap-2 mb-1">
              <span class="text-xs font-bold px-2 py-0.5 rounded bg-[#0A0A0C] text-[#CCFF00] font-mono">SILICON LABS</span>
              <span class="text-xs font-semibold uppercase text-gray-500 font-mono tracking-wider">OFFICIAL SPECIFICATION</span>
            </div>
            <h2 class="text-2xl lg:text-3xl font-black text-[#0A0A0C] tracking-tight">
              School System Configuration
            </h2>
            <p class="text-sm font-semibold text-gray-600 mt-1">
              Configuration Checklist & Approval Record
            </p>
            <p class="text-xs text-gray-500 mt-0.5 max-w-2xl">
              Use this document after the school assessment and before data migration, user training, pilot testing, and official launch.
            </p>
          </div>

          <!-- Institutional Readiness Meter -->
          <div class="flex items-center gap-5 bg-[#F8F9FA] p-4 rounded-xl border border-gray-200 min-w-[280px]">
            <div class="relative w-16 h-16 flex items-center justify-center">
              <svg class="w-16 h-16 transform -rotate-90" viewBox="0 0 36 36">
                <path class="text-gray-200" stroke-width="3.5" stroke="currentColor" fill="none" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" />
                <path id="headerProgressRing" class="text-[#CCFF00]" stroke-dasharray="100, 100" stroke-width="3.8" stroke="currentColor" stroke-linecap="round" fill="none" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" />
              </svg>
              <span id="headerProgressPct" class="absolute text-sm font-extrabold text-[#0A0A0C] font-mono">100%</span>
            </div>
            <div>
              <div class="text-[10px] uppercase font-mono font-bold text-gray-500">Governance Readiness</div>
              <div id="headerProgressLabel" class="text-sm font-black text-[#0A0A0C]">APPROVED & READY</div>
              <div class="text-[11px] text-gray-500 font-mono mt-0.5" id="headerTestCount">11/11 UAT Tests Passed</div>
            </div>
          </div>
        </div>

        <!-- Institutional Header Meta Grid -->
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 pt-6">
          <div>
            <label class="block text-[11px] uppercase font-mono font-bold text-gray-500 mb-1">School</label>
            <input type="text" id="metaSchoolName" onchange="app.updateMeta('name', this.value)" class="w-full bg-[#F8F9FA] border border-gray-300 rounded-lg px-3 py-2 text-sm font-bold text-[#0A0A0C] focus:outline-none focus:border-[#0A0A0C]">
          </div>
          <div>
            <label class="block text-[11px] uppercase font-mono font-bold text-gray-500 mb-1">Configuration Officer</label>
            <input type="text" id="metaConfigOfficer" onchange="app.updateMeta('configOfficer', this.value)" class="w-full bg-[#F8F9FA] border border-gray-300 rounded-lg px-3 py-2 text-sm text-[#0A0A0C] font-medium focus:outline-none focus:border-[#0A0A0C]">
          </div>
          <div>
            <label class="block text-[11px] uppercase font-mono font-bold text-gray-500 mb-1">Configuration Date</label>
            <input type="date" id="metaConfigDate" onchange="app.updateMeta('configDate', this.value)" class="w-full bg-[#F8F9FA] border border-gray-300 rounded-lg px-3 py-2 text-sm text-[#0A0A0C] font-medium focus:outline-none focus:border-[#0A0A0C]">
          </div>
        </div>
      </div>

      <!-- SECTION 1: PURPOSE AND CONFIGURATION RULES & PROJECT INFORMATION -->
      <section class="app-card rounded-2xl overflow-hidden border border-gray-200">
        <div class="bg-[#0A0A0C] text-white px-6 py-4 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <span class="w-7 h-7 rounded-lg bg-[#CCFF00] text-[#0A0A0C] flex items-center justify-center font-black text-sm">1</span>
            <h3 class="text-base font-extrabold uppercase tracking-wide">Purpose and Configuration Rules</h3>
          </div>
          <span class="text-xs font-mono text-white/70">Mandatory Operational Protocols</span>
        </div>
        
        <div class="p-6 lg:p-8 space-y-6">
          <p class="text-xs text-gray-600 leading-relaxed">
            This checklist guides Silicon Labs staff through configuring an existing School Management System for an individual school. The exact settings depend on the features available in the software and the scope agreed with the school.
          </p>

          <!-- 7 Operational Rule Checkboxes -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3" id="rulesCheckboxList">
            <!-- Rendered by JS -->
          </div>

          <!-- Project Information Table -->
          <div class="mt-6 pt-6 border-t border-gray-200">
            <h4 class="text-xs font-bold uppercase font-mono text-[#0A0A0C] mb-3 tracking-wider">Project Information</h4>
            <div class="overflow-x-auto rounded-xl border border-gray-200">
              <table class="w-full text-left text-xs">
                <thead class="bg-[#0A0A0C] text-white font-mono uppercase text-[11px]">
                  <tr>
                    <th class="py-3 px-4 w-1/3">Project Information</th>
                    <th class="py-3 px-4">Details</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-gray-200 font-medium">
                  <tr class="hover:bg-gray-50">
                    <td class="py-3 px-4 font-bold text-gray-700">School name</td>
                    <td class="py-2 px-4"><input type="text" id="infoSchoolName" onchange="app.updateMeta('name', this.value)" class="w-full bg-transparent p-1 border-b border-gray-300 focus:border-[#0A0A0C] focus:outline-none"></td>
                  </tr>
                  <tr class="hover:bg-gray-50">
                    <td class="py-3 px-4 font-bold text-gray-700">School ID / tenant reference (if applicable)</td>
                    <td class="py-2 px-4"><input type="text" id="infoTenantRef" onchange="app.updateMeta('tenantId', this.value)" class="w-full bg-transparent p-1 border-b border-gray-300 focus:border-[#0A0A0C] focus:outline-none font-mono"></td>
                  </tr>
                  <tr class="hover:bg-gray-50">
                    <td class="py-3 px-4 font-bold text-gray-700">Implementation project manager</td>
                    <td class="py-2 px-4"><input type="text" id="infoImplementationPm" onchange="app.updateMeta('implementationPm', this.value)" class="w-full bg-transparent p-1 border-b border-gray-300 focus:border-[#0A0A0C] focus:outline-none"></td>
                  </tr>
                  <tr class="hover:bg-gray-50">
                    <td class="py-3 px-4 font-bold text-gray-700">School focal person</td>
                    <td class="py-2 px-4"><input type="text" id="infoFocalPerson" onchange="app.updateMeta('schoolFocalPerson', this.value)" class="w-full bg-transparent p-1 border-b border-gray-300 focus:border-[#0A0A0C] focus:outline-none"></td>
                  </tr>
                  <tr class="hover:bg-gray-50">
                    <td class="py-3 px-4 font-bold text-gray-700">Agreed modules / scope</td>
                    <td class="py-2 px-4"><input type="text" id="infoAgreedModules" onchange="app.updateMeta('agreedModules', this.value)" class="w-full bg-transparent p-1 border-b border-gray-300 focus:border-[#0A0A0C] focus:outline-none"></td>
                  </tr>
                  <tr class="hover:bg-gray-50">
                    <td class="py-3 px-4 font-bold text-gray-700">Target go-live date</td>
                    <td class="py-2 px-4"><input type="date" id="infoTargetDate" onchange="app.updateMeta('targetGoLiveDate', this.value)" class="w-full bg-transparent p-1 border-b border-gray-300 focus:border-[#0A0A0C] focus:outline-none"></td>
                  </tr>
                  <tr class="hover:bg-gray-50">
                    <td class="py-3 px-4 font-bold text-gray-700">System environment / URL (if applicable)</td>
                    <td class="py-2 px-4"><input type="text" id="infoSystemUrl" onchange="app.updateMeta('systemUrl', this.value)" class="w-full bg-transparent p-1 border-b border-gray-300 focus:border-[#0A0A0C] focus:outline-none font-mono"></td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </section>

      <!-- SECTION 2: SCHOOL PROFILE CONFIGURATION -->
      <section class="app-card rounded-2xl overflow-hidden border border-gray-200">
        <div class="bg-[#0A0A0C] text-white px-6 py-4 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <span class="w-7 h-7 rounded-lg bg-[#CCFF00] text-[#0A0A0C] flex items-center justify-center font-black text-sm">2</span>
            <h3 class="text-base font-extrabold uppercase tracking-wide">School Profile Configuration</h3>
          </div>
          <span class="text-xs font-mono text-[#CCFF00]">9 Core Parameters</span>
        </div>
        <div class="p-6 lg:p-8 space-y-6">
          <div class="overflow-x-auto rounded-xl border border-gray-200">
            <table class="w-full text-left text-xs">
              <thead class="bg-[#0A0A0C] text-white font-mono uppercase text-[11px]">
                <tr>
                  <th class="py-3 px-4 w-1/4">Setting</th>
                  <th class="py-3 px-4">Required value / confirmation</th>
                  <th class="py-3 px-4 w-28 text-center">Done</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-gray-200" id="profileTableBody">
                <!-- Rendered by JS -->
              </tbody>
            </table>
          </div>
          <div>
            <label class="block text-xs font-bold uppercase font-mono text-gray-700 mb-1">Configuration notes:</label>
            <textarea id="profileNotes" onchange="app.updateProfileNotes(this.value)" rows="3" class="w-full bg-[#F8F9FA] border border-gray-300 rounded-xl p-3 text-xs text-[#0A0A0C] focus:outline-none focus:border-[#0A0A0C]"></textarea>
          </div>
        </div>
      </section>

      <!-- SECTION 3: ACADEMIC STRUCTURE CONFIGURATION -->
      <section class="app-card rounded-2xl overflow-hidden border border-gray-200">
        <div class="bg-[#0A0A0C] text-white px-6 py-4 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <span class="w-7 h-7 rounded-lg bg-[#CCFF00] text-[#0A0A0C] flex items-center justify-center font-black text-sm">3</span>
            <h3 class="text-base font-extrabold uppercase tracking-wide">Academic Structure Configuration</h3>
          </div>
          <span class="text-xs font-mono text-white/70">Strict Institutional Alignment</span>
        </div>
        <div class="p-6 lg:p-8 space-y-6">
          <p class="text-xs text-gray-600 italic">
            Do not assume every school has the same grades, sections, terms, subjects, or grading rules. Configure only what the school confirms.
          </p>
          <div class="overflow-x-auto rounded-xl border border-gray-200">
            <table class="w-full text-left text-xs">
              <thead class="bg-[#0A0A0C] text-white font-mono uppercase text-[11px]">
                <tr>
                  <th class="py-3 px-4 w-1/4">Academic setting</th>
                  <th class="py-3 px-4">School-approved value</th>
                  <th class="py-3 px-4 w-28 text-center">Verified</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-gray-200" id="academicTableBody">
                <!-- Rendered by JS -->
              </tbody>
            </table>
          </div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label class="block text-xs font-bold uppercase font-mono text-gray-700 mb-1">Academic rules confirmed by:</label>
              <input type="text" id="academicConfirmedBy" onchange="app.updateAcademicNotes('confirmedBy', this.value)" class="w-full bg-[#F8F9FA] border border-gray-300 rounded-xl p-3 text-xs text-[#0A0A0C] focus:outline-none focus:border-[#0A0A0C]">
            </div>
            <div>
              <label class="block text-xs font-bold uppercase font-mono text-gray-700 mb-1">Items requiring school decision:</label>
              <textarea id="academicDecisionItems" onchange="app.updateAcademicNotes('itemsRequiringDecision', this.value)" rows="2" class="w-full bg-[#F8F9FA] border border-gray-300 rounded-xl p-3 text-xs text-[#0A0A0C] focus:outline-none focus:border-[#0A0A0C]"></textarea>
            </div>
          </div>
        </div>
      </section>

      <!-- SECTION 4: USER ROLES AND PERMISSIONS -->
      <section class="app-card rounded-2xl overflow-hidden border border-gray-200">
        <div class="bg-[#0A0A0C] text-white px-6 py-4 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <span class="w-7 h-7 rounded-lg bg-[#CCFF00] text-[#0A0A0C] flex items-center justify-center font-black text-sm">4</span>
            <h3 class="text-base font-extrabold uppercase tracking-wide">User Roles and Permissions</h3>
          </div>
          <span class="text-xs font-mono text-[#CCFF00]">Least-Privilege Enforcement</span>
        </div>
        <div class="p-6 lg:p-8 space-y-6">
          <p class="text-xs text-gray-600">
            Create separate accounts for each person. Confirm role permissions with school management. Access must match software capabilities and school responsibilities.
          </p>
          <div class="overflow-x-auto rounded-xl border border-gray-200">
            <table class="w-full text-left text-xs">
              <thead class="bg-[#0A0A0C] text-white font-mono uppercase text-[11px]">
                <tr>
                  <th class="py-3 px-4 w-1/5">Role</th>
                  <th class="py-3 px-4">Typical permitted activities</th>
                  <th class="py-3 px-4 w-1/3">Approved by / notes</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-gray-200" id="rolesTableBody">
                <!-- Rendered by JS -->
              </tbody>
            </table>
          </div>
          <!-- 6 Role Security Checks -->
          <div class="mt-4 pt-4 border-t border-gray-200">
            <h4 class="text-xs font-bold uppercase font-mono text-gray-700 mb-3 tracking-wider">Mandatory Identity & Security Verifications</h4>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3" id="rolesCheckboxesList">
              <!-- Rendered by JS -->
            </div>
          </div>
        </div>
      </section>

      <!-- SECTION 5: MODULE CONFIGURATION -->
      <section class="app-card rounded-2xl overflow-hidden border border-gray-200">
        <div class="bg-[#0A0A0C] text-white px-6 py-4 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <span class="w-7 h-7 rounded-lg bg-[#CCFF00] text-[#0A0A0C] flex items-center justify-center font-black text-sm">5</span>
            <h3 class="text-base font-extrabold uppercase tracking-wide">Module Configuration</h3>
          </div>
          <span class="text-xs font-mono text-white/70">12 Functional Modules</span>
        </div>
        <div class="p-6 lg:p-8 space-y-6">
          <div class="overflow-x-auto rounded-xl border border-gray-200">
            <table class="w-full text-left text-xs">
              <thead class="bg-[#0A0A0C] text-white font-mono uppercase text-[11px]">
                <tr>
                  <th class="py-3 px-4 w-1/5">Module</th>
                  <th class="py-3 px-4">Settings to confirm</th>
                  <th class="py-3 px-4 w-36 text-center">Configured / N/A</th>
                  <th class="py-3 px-4 w-1/4">Notes</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-gray-200" id="modulesTableBody">
                <!-- Rendered by JS -->
              </tbody>
            </table>
          </div>
        </div>
      </section>

      <!-- SECTION 6: SECURITY, PRIVACY, AND BACKUP CHECKS -->
      <section class="app-card rounded-2xl overflow-hidden border border-gray-200">
        <div class="bg-[#0A0A0C] text-white px-6 py-4 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <span class="w-7 h-7 rounded-lg bg-[#CCFF00] text-[#0A0A0C] flex items-center justify-center font-black text-sm">6</span>
            <h3 class="text-base font-extrabold uppercase tracking-wide">Security, Privacy, and Backup Checks</h3>
          </div>
          <span class="text-xs font-mono text-[#CCFF00]">Institutional Safeguards</span>
        </div>
        <div class="p-6 lg:p-8 space-y-6">
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3" id="securityCheckboxesList">
            <!-- Rendered by JS -->
          </div>
          <div class="mt-4 pt-4 border-t border-gray-200">
            <label class="block text-xs font-bold uppercase font-mono text-gray-700 mb-1">Security / privacy decisions and outstanding actions:</label>
            <textarea id="securityDecisionsNotes" onchange="app.updateSecurityNotes(this.value)" rows="3" class="w-full bg-[#F8F9FA] border border-gray-300 rounded-xl p-3 text-xs text-[#0A0A0C] focus:outline-none focus:border-[#0A0A0C]"></textarea>
          </div>
        </div>
      </section>

      <!-- SECTION 7: CONFIGURATION TESTING -->
      <section class="app-card rounded-2xl overflow-hidden border border-gray-200">
        <div class="bg-[#0A0A0C] text-white px-6 py-4 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <span class="w-7 h-7 rounded-lg bg-[#CCFF00] text-[#0A0A0C] flex items-center justify-center font-black text-sm">7</span>
            <h3 class="text-base font-extrabold uppercase tracking-wide">Configuration Testing</h3>
          </div>
          <span class="text-xs font-mono text-[#CCFF00]">Pre-Production UAT Gate</span>
        </div>
        <div class="p-6 lg:p-8 space-y-6">
          <p class="text-xs text-gray-600">
            Test using sample or approved test records before production use. Record evidence and defects. Do not use real student information in test environments unless approved by the school.
          </p>
          <div class="overflow-x-auto rounded-xl border border-gray-200">
            <table class="w-full text-left text-xs">
              <thead class="bg-[#0A0A0C] text-white font-mono uppercase text-[11px]">
                <tr>
                  <th class="py-3 px-4 w-1/5">Test</th>
                  <th class="py-3 px-4">Expected outcome</th>
                  <th class="py-3 px-4 w-44 text-center">Pass / Fail / N/A</th>
                  <th class="py-3 px-4 w-1/4">Issue reference / notes</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-gray-200" id="testingTableBody">
                <!-- Rendered by JS -->
              </tbody>
            </table>
          </div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label class="block text-xs font-bold uppercase font-mono text-gray-700 mb-1">Tested by / date:</label>
              <input type="text" id="testingTestedBy" onchange="app.updateTestingMeta('testedBy', this.value)" class="w-full bg-[#F8F9FA] border border-gray-300 rounded-xl p-3 text-xs text-[#0A0A0C] focus:outline-none focus:border-[#0A0A0C]">
            </div>
            <div>
              <label class="block text-xs font-bold uppercase font-mono text-gray-700 mb-1">Critical defects remaining:</label>
              <textarea id="testingDefects" onchange="app.updateTestingMeta('defectsRemaining', this.value)" rows="2" class="w-full bg-[#F8F9FA] border border-gray-300 rounded-xl p-3 text-xs text-[#0A0A0C] focus:outline-none focus:border-[#0A0A0C]"></textarea>
            </div>
          </div>
        </div>
      </section>

      <!-- SECTION 8: CONFIGURATION CHANGE LOG -->
      <section class="app-card rounded-2xl overflow-hidden border border-gray-200">
        <div class="bg-[#0A0A0C] text-white px-6 py-4 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <span class="w-7 h-7 rounded-lg bg-[#CCFF00] text-[#0A0A0C] flex items-center justify-center font-black text-sm">8</span>
            <h3 class="text-base font-extrabold uppercase tracking-wide">Configuration Change Log</h3>
          </div>
          <button onclick="app.addChangeLogRow()" class="btn-lemon px-3 py-1 rounded-lg text-xs font-bold flex items-center gap-1">
            <span>＋ Add Change Log Entry</span>
          </button>
        </div>
        <div class="p-6 lg:p-8 space-y-6">
          <div class="overflow-x-auto rounded-xl border border-gray-200">
            <table class="w-full text-left text-xs">
              <thead class="bg-[#0A0A0C] text-white font-mono uppercase text-[11px]">
                <tr>
                  <th class="py-3 px-3 w-28">Date</th>
                  <th class="py-3 px-3">Setting / change</th>
                  <th class="py-3 px-3">Reason / approval</th>
                  <th class="py-3 px-3 w-32">Changed by</th>
                  <th class="py-3 px-3 w-32">Verified by</th>
                  <th class="py-3 px-2 w-12 text-center"></th>
                </tr>
              </thead>
              <tbody class="divide-y divide-gray-200" id="changeLogTableBody">
                <!-- Rendered by JS -->
              </tbody>
            </table>
          </div>
        </div>
      </section>

      <!-- SECTION 9: CONFIGURATION APPROVAL & DIGITAL SIGNATURES -->
      <section class="app-card rounded-2xl overflow-hidden border border-gray-200">
        <div class="bg-[#0A0A0C] text-white px-6 py-4 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <span class="w-7 h-7 rounded-lg bg-[#CCFF00] text-[#0A0A0C] flex items-center justify-center font-black text-sm">9</span>
            <h3 class="text-base font-extrabold uppercase tracking-wide">Configuration Approval</h3>
          </div>
          <span class="text-xs font-mono text-[#CCFF00]">Formal 3-Party Governance Sign-Off</span>
        </div>
        <div class="p-6 lg:p-8 space-y-8">
          
          <!-- 6 Sign-Off Prerequisite Checkboxes -->
          <div>
            <h4 class="text-xs font-bold uppercase font-mono text-gray-700 mb-3 tracking-wider">Prerequisite Verifications</h4>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3" id="approvalCheckboxesList">
              <!-- Rendered by JS -->
            </div>
          </div>

          <!-- Outstanding items notes -->
          <div>
            <label class="block text-xs font-bold uppercase font-mono text-gray-700 mb-1">Outstanding items / accepted limitations:</label>
            <textarea id="approvalOutstandingItems" onchange="app.updateApprovalNotes('outstandingItems', this.value)" rows="2" class="w-full bg-[#F8F9FA] border border-gray-300 rounded-xl p-3 text-xs text-[#0A0A0C] focus:outline-none focus:border-[#0A0A0C]"></textarea>
          </div>

          <!-- Configuration Status (Select One - Visual Cards) -->
          <div>
            <label class="block text-xs font-bold uppercase font-mono text-gray-700 mb-2">Configuration Status (select one):</label>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-4" id="approvalStatusCards">
              <!-- Rendered by JS -->
            </div>
          </div>

          <!-- 3-Party Digital Signature Canvas Pads -->
          <div class="pt-6 border-t border-gray-200 space-y-6">
            <div class="flex items-center justify-between">
              <h4 class="text-xs font-bold uppercase font-mono text-[#0A0A0C] tracking-wider">
                Three-Party Tripartite Signature & Authorization Record
              </h4>
              <span class="text-xs text-gray-500 font-mono">Digitally cryptographically signed</span>
            </div>

            <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
              
              <!-- 1. Silicon Labs Configuration Officer -->
              <div class="p-4 rounded-xl border border-gray-300 bg-[#F8F9FA] flex flex-col justify-between">
                <div>
                  <div class="text-[10px] uppercase font-mono font-bold text-gray-500">Party 1: Deployment Specialist</div>
                  <div class="text-sm font-bold text-[#0A0A0C] mt-0.5">Silicon Labs Configuration Officer</div>
                  
                  <div class="mt-3 space-y-2">
                    <div>
                      <label class="text-[10px] uppercase font-mono text-gray-500">Name</label>
                      <input type="text" id="sigOfficerName" onchange="app.updateSigMeta('officer', 'name', this.value)" class="w-full bg-white border border-gray-300 rounded px-2 py-1 text-xs text-[#0A0A0C] font-semibold">
                    </div>
                    <div>
                      <label class="text-[10px] uppercase font-mono text-gray-500">Date</label>
                      <input type="date" id="sigOfficerDate" onchange="app.updateSigMeta('officer', 'date', this.value)" class="w-full bg-white border border-gray-300 rounded px-2 py-1 text-xs text-[#0A0A0C]">
                    </div>
                  </div>

                  <!-- Canvas -->
                  <div class="mt-3">
                    <div class="flex items-center justify-between mb-1">
                      <span class="text-[10px] font-mono text-gray-500 uppercase">Digital Signature Canvas</span>
                      <button onclick="app.clearSignature('officer')" class="text-[10px] text-red-600 hover:underline">Clear</button>
                    </div>
                    <canvas id="canvasOfficer" class="signature-canvas w-full h-24 border border-gray-400 rounded-lg shadow-inner"></canvas>
                  </div>
                </div>
              </div>

              <!-- 2. School Authorized Representative -->
              <div class="p-4 rounded-xl border border-gray-300 bg-[#F8F9FA] flex flex-col justify-between">
                <div>
                  <div class="text-[10px] uppercase font-mono font-bold text-gray-500">Party 2: Client Institution</div>
                  <div class="text-sm font-bold text-[#0A0A0C] mt-0.5">School Authorized Representative</div>
                  
                  <div class="mt-3 space-y-2">
                    <div>
                      <label class="text-[10px] uppercase font-mono text-gray-500">Name</label>
                      <input type="text" id="sigRepName" onchange="app.updateSigMeta('rep', 'name', this.value)" class="w-full bg-white border border-gray-300 rounded px-2 py-1 text-xs text-[#0A0A0C] font-semibold">
                    </div>
                    <div>
                      <label class="text-[10px] uppercase font-mono text-gray-500">Date</label>
                      <input type="date" id="sigRepDate" onchange="app.updateSigMeta('rep', 'date', this.value)" class="w-full bg-white border border-gray-300 rounded px-2 py-1 text-xs text-[#0A0A0C]">
                    </div>
                  </div>

                  <!-- Canvas -->
                  <div class="mt-3">
                    <div class="flex items-center justify-between mb-1">
                      <span class="text-[10px] font-mono text-gray-500 uppercase">Digital Signature Canvas</span>
                      <button onclick="app.clearSignature('rep')" class="text-[10px] text-red-600 hover:underline">Clear</button>
                    </div>
                    <canvas id="canvasRep" class="signature-canvas w-full h-24 border border-gray-400 rounded-lg shadow-inner"></canvas>
                  </div>
                </div>
              </div>

              <!-- 3. Silicon Labs Project Manager -->
              <div class="p-4 rounded-xl border border-gray-300 bg-[#F8F9FA] flex flex-col justify-between">
                <div>
                  <div class="text-[10px] uppercase font-mono font-bold text-gray-500">Party 3: Executive Governance</div>
                  <div class="text-sm font-bold text-[#0A0A0C] mt-0.5">Silicon Labs Project Manager</div>
                  
                  <div class="mt-3 space-y-2">
                    <div>
                      <label class="text-[10px] uppercase font-mono text-gray-500">Name</label>
                      <input type="text" id="sigPmName" onchange="app.updateSigMeta('pm', 'name', this.value)" class="w-full bg-white border border-gray-300 rounded px-2 py-1 text-xs text-[#0A0A0C] font-semibold">
                    </div>
                    <div>
                      <label class="text-[10px] uppercase font-mono text-gray-500">Date</label>
                      <input type="date" id="sigPmDate" onchange="app.updateSigMeta('pm', 'date', this.value)" class="w-full bg-white border border-gray-300 rounded px-2 py-1 text-xs text-[#0A0A0C]">
                    </div>
                  </div>

                  <!-- Canvas -->
                  <div class="mt-3">
                    <div class="flex items-center justify-between mb-1">
                      <span class="text-[10px] font-mono text-gray-500 uppercase">Digital Signature Canvas</span>
                      <button onclick="app.clearSignature('pm')" class="text-[10px] text-red-600 hover:underline">Clear</button>
                    </div>
                    <canvas id="canvasPm" class="signature-canvas w-full h-24 border border-gray-400 rounded-lg shadow-inner"></canvas>
                  </div>
                </div>
              </div>

            </div>
          </div>

          <!-- Document Legal / Notice Box -->
          <div class="p-4 rounded-xl bg-[#F8F9FA] border border-gray-300 text-xs text-gray-600">
            <strong class="text-[#0A0A0C]">Important:</strong> This checklist is a process template. It does not replace product-specific technical documentation, a security assessment, a data-processing agreement, or the school's formal approval.
          </div>

          <!-- Bottom Action Buttons (10% Lemon Primary Button) -->
          <div class="flex items-center justify-end gap-3 pt-4 border-t border-gray-200">
            <button onclick="app.saveActiveSchool()" class="btn-lemon px-6 py-2.5 rounded-xl text-sm font-black flex items-center gap-2">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path></svg>
              <span>Save & Persist Configuration</span>
            </button>
            <button onclick="app.syncActiveSchoolToSupabase()" class="btn-black px-5 py-2.5 rounded-xl text-sm font-bold flex items-center gap-2">
              <svg class="w-4 h-4 text-[#CCFF00]" fill="currentColor" viewBox="0 0 24 24"><path d="M21.362 9.354H12V.396a.396.396 0 0 0-.716-.233L.22 14.24a.396.396 0 0 0 .313.637H12v8.958a.396.396 0 0 0 .716.233l11.064-14.077a.396.396 0 0 0-.418-.637z"/></svg>
              <span>Sync to Supabase</span>
            </button>
          </div>

        </div>
      </section>

    </div>

    <!-- =============================================================== -->
    <!-- VIEW 2: EXECUTIVE ADMIN DASHBOARD                             -->
    <!-- =============================================================== -->
    <div id="viewDashboard" class="space-y-8 hidden">
      
      <!-- Top Executive KPI Summary Row -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        
        <div class="app-card rounded-2xl p-5 border border-gray-200">
          <div class="text-[11px] font-bold uppercase font-mono text-gray-500">Institutions Enrolled</div>
          <div class="text-3xl font-black text-[#0A0A0C] mt-1" id="dashTotalSchools">3</div>
          <div class="text-xs text-gray-500 mt-1 flex items-center gap-1.5">
            <span class="w-2 h-2 rounded-full bg-[#CCFF00] border border-black/30"></span>
            <span>Active client SMS deployments</span>
          </div>
        </div>

        <div class="app-card rounded-2xl p-5 border border-gray-200">
          <div class="text-[11px] font-bold uppercase font-mono text-gray-500">Verification Pass Rate</div>
          <div class="text-3xl font-black text-[#0A0A0C] mt-1" id="dashPassRate">88%</div>
          <div class="text-xs text-gray-500 mt-1 flex items-center gap-1.5">
            <span class="text-[#0A0A0C] font-semibold" id="dashPassFraction">29/33 tests verified</span>
          </div>
        </div>

        <div class="app-card rounded-2xl p-5 border border-gray-200">
          <div class="text-[11px] font-bold uppercase font-mono text-gray-500">Active Defects / Blockers</div>
          <div class="text-3xl font-black text-rose-600 mt-1" id="dashDefectsCount">2</div>
          <div class="text-xs text-gray-500 mt-1">Requires PM or tech remediation</div>
        </div>

        <div class="app-card rounded-2xl p-5 border border-gray-200">
          <div class="text-[11px] font-bold uppercase font-mono text-gray-500">Approved for Go-Live</div>
          <div class="text-3xl font-black text-[#0A0A0C] mt-1" id="dashApprovedCount">1</div>
          <div class="text-xs text-gray-500 mt-1 flex items-center gap-1.5">
            <span class="px-1.5 py-0.5 rounded bg-[#CCFF00] text-[#0A0A0C] font-mono text-[10px] font-bold">READY</span>
            <span>Signed off by all 3 parties</span>
          </div>
        </div>

      </div>

      <!-- Multi-School Deployment Pipeline Stage Cards -->
      <section class="app-card rounded-2xl overflow-hidden border border-gray-200">
        <div class="bg-[#0A0A0C] text-white px-6 py-4 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <svg class="w-5 h-5 text-[#CCFF00]" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4"></path></svg>
            <h3 class="text-base font-extrabold uppercase tracking-wide">Multi-School Deployment Pipeline</h3>
          </div>
          <button onclick="app.openNewSchoolModal()" class="btn-lemon px-3 py-1 rounded-lg text-xs font-bold flex items-center gap-1">
            <span>＋ Add New Institution</span>
          </button>
        </div>

        <div class="p-6 lg:p-8">
          <div class="grid grid-cols-1 md:grid-cols-3 gap-6" id="dashboardSchoolsGrid">
            <!-- Rendered by JS -->
          </div>
        </div>
      </section>

      <!-- Institutional Testing Scoreboard (Across All Enrolled Schools) -->
      <section class="app-card rounded-2xl overflow-hidden border border-gray-200">
        <div class="bg-[#0A0A0C] text-white px-6 py-4 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <svg class="w-5 h-5 text-[#CCFF00]" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
            <h3 class="text-base font-extrabold uppercase tracking-wide">Pre-Production UAT Scoreboard (11 Integration Tests)</h3>
          </div>
          <span class="text-xs font-mono text-white/70">Multi-Institution Audit Matrix</span>
        </div>

        <div class="p-6 lg:p-8">
          <div class="overflow-x-auto rounded-xl border border-gray-200">
            <table class="w-full text-left text-xs" id="dashboardUatTable">
              <!-- Rendered by JS -->
            </table>
          </div>
        </div>
      </section>

      <!-- Active Blockers & Defects Radar -->
      <section class="app-card rounded-2xl overflow-hidden border border-gray-200">
        <div class="bg-[#0A0A0C] text-white px-6 py-4 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <svg class="w-5 h-5 text-rose-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"></path></svg>
            <h3 class="text-base font-extrabold uppercase tracking-wide">Critical Defects & Actions Radar</h3>
          </div>
          <span class="text-xs font-mono text-white/70">Unresolved Technical Deficiencies</span>
        </div>

        <div class="p-6 lg:p-8">
          <div class="space-y-3" id="dashboardDefectsList">
            <!-- Rendered by JS -->
          </div>
        </div>
      </section>

    </div>

  </main>

  <!-- ================================================================= -->
  <!-- MODAL: SUPABASE CLOUD CONNECTION & SCHEMA GENERATOR             -->
  <!-- ================================================================= -->
  <div id="modalSupabase" class="fixed inset-0 z-50 bg-black/70 backdrop-blur-sm flex items-center justify-center p-4 hidden">
    <div class="app-card rounded-2xl max-w-2xl w-full border border-gray-300 shadow-2xl overflow-hidden">
      
      <div class="bg-[#0A0A0C] text-white px-6 py-4 flex items-center justify-between">
        <div class="flex items-center gap-3">
          <div class="w-7 h-7 rounded-lg bg-[#CCFF00] text-[#0A0A0C] flex items-center justify-center font-bold">
            ⚡
          </div>
          <h3 class="text-base font-extrabold tracking-wide">Supabase Cloud Database Connection</h3>
        </div>
        <button onclick="app.closeSupabaseModal()" class="text-white/60 hover:text-white text-lg">✕</button>
      </div>

      <div class="p-6 space-y-5 text-xs">
        <p class="text-gray-600">
          Connect your live <strong>Supabase</strong> project to automatically synchronize all school configuration checklists, digital signatures, and governance records across your engineering team.
        </p>

        <div class="space-y-4">
          <div>
            <div class="flex items-center justify-between mb-1">
              <label class="block text-[11px] uppercase font-mono font-bold text-gray-700">Supabase Project URL</label>
              <span class="text-[10px] font-mono text-gray-500">Project Ref: <strong class="text-[#0A0A0C]">aqbedwiummukvvakxrzo</strong></span>
            </div>
            <input type="text" id="supabaseUrlInput" value="https://aqbedwiummukvvakxrzo.supabase.co" class="w-full bg-[#F8F9FA] border border-gray-300 rounded-lg p-2.5 text-xs text-[#0A0A0C] font-mono focus:border-[#0A0A0C] focus:outline-none">
          </div>
          <div>
            <div class="flex items-center justify-between mb-1">
              <label class="block text-[11px] uppercase font-mono font-bold text-gray-700">Supabase Anon Public API Key</label>
              <a href="https://supabase.com/dashboard/project/aqbedwiummukvvakxrzo/settings/api" target="_blank" rel="noopener noreferrer" class="text-[10px] text-blue-600 hover:underline flex items-center gap-1 font-mono">
                <span>Copy key from Supabase Dashboard</span>
                <span>↗</span>
              </a>
            </div>
            <input type="password" id="supabaseKeyInput" placeholder="Paste your anon public key (starts with eyJhbGciOi...)" class="w-full bg-[#F8F9FA] border border-gray-300 rounded-lg p-2.5 text-xs text-[#0A0A0C] font-mono focus:border-[#0A0A0C] focus:outline-none">
          </div>
        </div>

        <div class="p-3 rounded-lg bg-blue-50 border border-blue-200 text-blue-900 text-xs">
          <div class="font-bold flex items-center gap-1.5">
            <span>💡 Quick Step to Enable Supabase Cloud Sync:</span>
          </div>
          <p class="mt-1 text-[11px] leading-relaxed">
            1. <a href="https://supabase.com/dashboard/project/aqbedwiummukvvakxrzo/sql/new" target="_blank" rel="noopener noreferrer" class="font-bold underline text-blue-800">Open SQL Editor</a> and run the schema (click 'Copy PostgreSQL SQL Schema' below).<br>
            2. <a href="https://supabase.com/dashboard/project/aqbedwiummukvvakxrzo/settings/api" target="_blank" rel="noopener noreferrer" class="font-bold underline text-blue-800">Copy your 'anon public' API key</a> from Supabase Settings &gt; API, paste it above, and click <strong>Test &amp; Connect</strong>!
          </p>
        </div>

        <div id="supabaseModalStatus" class="p-3 rounded-lg bg-[#F8F9FA] border border-gray-300 text-gray-700 font-mono text-[11px]">
          Status: Ready to connect or sync with https://aqbedwiummukvvakxrzo.supabase.co
        </div>

        <div class="flex items-center justify-between gap-3 pt-4 border-t border-gray-200">
          <button onclick="app.copySupabaseSchema()" class="btn-white px-4 py-2 rounded-xl text-xs flex items-center gap-1.5">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7v8a2 2 0 002 2h6M8 7V5a2 2 0 012-2h4.586a1 1 0 01.707.293l4.414 4.414a1 1 0 01.293.707V15a2 2 0 01-2 2h-2M8 7H6a2 2 0 00-2 2v10a2 2 0 002 2h8a2 2 0 002-2v-2"></path></svg>
            <span>Copy PostgreSQL SQL Schema</span>
          </button>
          
          <div class="flex items-center gap-2">
            <button onclick="app.testSupabaseConnection()" class="btn-lemon px-4 py-2 rounded-xl text-xs font-bold">
              Test & Connect
            </button>
            <button onclick="app.pushAllToSupabase()" class="btn-black px-4 py-2 rounded-xl text-xs">
              Push All Data
            </button>
          </div>
        </div>

      </div>

    </div>
  </div>

  <!-- ================================================================= -->
  <!-- MODAL: ADD NEW INSTITUTION                                      -->
  <!-- ================================================================= -->
  <div id="modalNewSchool" class="fixed inset-0 z-50 bg-black/70 backdrop-blur-sm flex items-center justify-center p-4 hidden">
    <div class="app-card rounded-2xl max-w-lg w-full border border-gray-300 shadow-2xl overflow-hidden">
      <div class="bg-[#0A0A0C] text-white px-6 py-4 flex items-center justify-between">
        <h3 class="text-base font-extrabold tracking-wide">Enroll New Institution</h3>
        <button onclick="app.closeNewSchoolModal()" class="text-white/60 hover:text-white text-lg">✕</button>
      </div>
      <div class="p-6 space-y-4 text-xs">
        <div>
          <label class="block text-[11px] uppercase font-mono font-bold text-gray-700 mb-1">School Name</label>
          <input type="text" id="newSchoolName" placeholder="e.g. Cambridge Academy" class="w-full bg-[#F8F9FA] border border-gray-300 rounded-lg p-2.5 text-xs text-[#0A0A0C] font-semibold focus:border-[#0A0A0C] focus:outline-none">
        </div>
        <div>
          <label class="block text-[11px] uppercase font-mono font-bold text-gray-700 mb-1">School ID / Tenant Ref</label>
          <input type="text" id="newSchoolTenant" placeholder="e.g. SL-ETH-2026-102" class="w-full bg-[#F8F9FA] border border-gray-300 rounded-lg p-2.5 text-xs text-[#0A0A0C] font-mono focus:border-[#0A0A0C] focus:outline-none">
        </div>
        <div>
          <label class="block text-[11px] uppercase font-mono font-bold text-gray-700 mb-1">Target Go-Live Date</label>
          <input type="date" id="newSchoolDate" class="w-full bg-[#F8F9FA] border border-gray-300 rounded-lg p-2.5 text-xs text-[#0A0A0C] focus:border-[#0A0A0C] focus:outline-none">
        </div>
        <div>
          <label class="block text-[11px] uppercase font-mono font-bold text-gray-700 mb-1">Implementation PM</label>
          <input type="text" id="newSchoolPm" placeholder="e.g. Dawit Tesfaye" class="w-full bg-[#F8F9FA] border border-gray-300 rounded-lg p-2.5 text-xs text-[#0A0A0C] focus:border-[#0A0A0C] focus:outline-none">
        </div>
        <div class="flex justify-end gap-2 pt-4 border-t border-gray-200">
          <button onclick="app.closeNewSchoolModal()" class="btn-white px-4 py-2 rounded-xl text-xs">Cancel</button>
          <button onclick="app.submitNewSchool()" class="btn-lemon px-5 py-2 rounded-xl text-xs font-bold">Create Checklist</button>
        </div>
      </div>
    </div>
  </div>

  <!-- ================================================================= -->
  <!-- APPLICATION CORE JAVASCRIPT LOGIC                               -->
  <!-- ================================================================= -->
  <script>
    // Injected Base Institutional Model Data
    const INITIAL_SCHOOLS = {schools_json};

    class SiliconLabsApp {{
      constructor() {{
        this.schools = this.loadSchools();
        this.activeSchoolId = this.schools[0]?.id || 'sch-bole-001';
        this.currentView = 'checklist';
        this.supabase = null;
        this.isDark = false;
        this.sigPads = {{}};
      }}

      init() {{
        this.initSupabaseClient();
        this.renderSchoolSelector();
        this.bindActiveSchool();
        this.initSignatureCanvases();
        this.renderDashboard();
      }}

      // --- PERSISTENCE: LOCALSTORAGE & SUPABASE ---
      loadSchools() {{
        const stored = localStorage.getItem('silabs_schools_v3');
        if (stored) {{
          try {{
            return JSON.parse(stored);
          }} catch(e) {{
            console.error("Local storage parse error", e);
          }}
        }}
        return INITIAL_SCHOOLS;
      }}

      saveSchools() {{
        localStorage.setItem('silabs_schools_v3', JSON.stringify(this.schools));
        document.getElementById('lastSavedIndicator').textContent = 'Saved ' + new Date().toLocaleTimeString();
        this.renderDashboard();
        
        // If Supabase auto-sync is active
        if (this.supabase && localStorage.getItem('silabs_supabase_autosync') === 'true') {{
          this.syncActiveSchoolToSupabase();
        }}
      }}

      getActiveSchool() {{
        return this.schools.find(s => s.id === this.activeSchoolId) || this.schools[0];
      }}

      switchSchool(id) {{
        this.activeSchoolId = id;
        this.bindActiveSchool();
        this.renderDashboard();
      }}

      switchView(view) {{
        this.currentView = view;
        const vCheck = document.getElementById('viewChecklist');
        const vDash = document.getElementById('viewDashboard');
        const bCheck = document.getElementById('navBtnChecklist');
        const bDash = document.getElementById('navBtnDashboard');

        if (view === 'checklist') {{
          vCheck.classList.remove('hidden');
          vDash.classList.add('hidden');
          bCheck.className = 'px-3.5 py-1.5 rounded-lg transition-all flex items-center gap-1.5 segmented-pill-active';
          bDash.className = 'px-3.5 py-1.5 rounded-lg transition-all flex items-center gap-1.5 text-white/70 hover:text-white';
          // Re-render canvases in case size changed
          setTimeout(() => this.redrawAllCanvases(), 50);
        }} else {{
          vCheck.classList.add('hidden');
          vDash.classList.remove('hidden');
          bDash.className = 'px-3.5 py-1.5 rounded-lg transition-all flex items-center gap-1.5 segmented-pill-active';
          bCheck.className = 'px-3.5 py-1.5 rounded-lg transition-all flex items-center gap-1.5 text-white/70 hover:text-white';
          this.renderDashboard();
        }}
      }}

      toggleTheme() {{
        this.isDark = !this.isDark;
        document.body.classList.toggle('dark-mode', this.isDark);
        document.getElementById('themeIcon').textContent = this.isDark ? '🌙' : '☀️';
      }}

      // --- SUPABASE CLIENT & CLOUD SYNC ---
      initSupabaseClient() {{
        const url = localStorage.getItem('silabs_supabase_url') || 'https://aqbedwiummukvvakxrzo.supabase.co';
        const key = localStorage.getItem('silabs_supabase_key') || '';
        const btnLabel = document.getElementById('supabaseBtnLabel');
        const statusBox = document.getElementById('supabaseModalStatus');

        if (url && key && window.supabase) {{
          try {{
            this.supabase = window.supabase.createClient(url, key);
            btnLabel.textContent = '⚡ Supabase (Connected)';
            if (statusBox) statusBox.textContent = 'Status: Connected to ' + url;
          }} catch(e) {{
            console.error('Supabase connection error', e);
            btnLabel.textContent = 'Supabase Sync';
          }}
        }} else {{
          btnLabel.textContent = 'Supabase Sync';
        }}
      }}

      openSupabaseModal() {{
        document.getElementById('supabaseUrlInput').value = localStorage.getItem('silabs_supabase_url') || 'https://aqbedwiummukvvakxrzo.supabase.co';
        document.getElementById('supabaseKeyInput').value = localStorage.getItem('silabs_supabase_key') || '';
        document.getElementById('modalSupabase').classList.remove('hidden');
      }}

      closeSupabaseModal() {{
        document.getElementById('modalSupabase').classList.add('hidden');
      }}

      async testSupabaseConnection() {{
        const url = document.getElementById('supabaseUrlInput').value.trim();
        const key = document.getElementById('supabaseKeyInput').value.trim();
        const statusBox = document.getElementById('supabaseModalStatus');

        if (!url || !key) {{
          statusBox.textContent = 'Error: Please provide both Project URL and Anon API Key.';
          statusBox.className = 'p-3 rounded-lg bg-red-50 text-red-700 font-mono text-[11px]';
          return;
        }}

        localStorage.setItem('silabs_supabase_url', url);
        localStorage.setItem('silabs_supabase_key', key);
        this.initSupabaseClient();

        statusBox.textContent = 'Testing connection to Supabase...';
        try {{
          const {{ data, error }} = await this.supabase
            .from('silabs_school_configurations')
            .select('id')
            .limit(1);

          if (error && error.code !== 'PGRST116') {{
            throw error;
          }}
          statusBox.textContent = 'Success! Connected to Supabase table silabs_school_configurations.';
          statusBox.className = 'p-3 rounded-lg bg-green-50 text-green-700 font-mono text-[11px]';
          document.getElementById('supabaseBtnLabel').textContent = '⚡ Supabase (Live)';
        }} catch(err) {{
          statusBox.textContent = 'Connection notice: ' + (err.message || 'Check credentials or run the SQL schema.');
          statusBox.className = 'p-3 rounded-lg bg-amber-50 text-amber-700 font-mono text-[11px]';
        }}
      }}

      async pushAllToSupabase() {{
        if (!this.supabase) {{
          alert('Please enter your Supabase URL and Key and click Test & Connect first.');
          return;
        }}
        const statusBox = document.getElementById('supabaseModalStatus');
        statusBox.textContent = 'Pushing all school deployments to Supabase...';

        try {{
          const upserts = this.schools.map(s => ({{
            id: s.id,
            name: s.name,
            tenant_ref: s.tenantId || '',
            target_date: s.targetGoLiveDate || '',
            officer: s.configOfficer || '',
            pm: s.implementationPm || '',
            focal_person: s.schoolFocalPerson || '',
            status: s.status || 'IN PROGRESS',
            completion_pct: this.calculateCompletion(s),
            data: s
          }}));

          const {{ error }} = await this.supabase
            .from('silabs_school_configurations')
            .upsert(upserts, {{ onConflict: 'id' }});

          if (error) throw error;
          statusBox.textContent = `Successfully synchronized ${{upserts.length}} schools to Supabase!`;
          statusBox.className = 'p-3 rounded-lg bg-green-50 text-green-700 font-mono text-[11px]';
        }} catch(err) {{
          statusBox.textContent = 'Push Error: ' + err.message;
          statusBox.className = 'p-3 rounded-lg bg-red-50 text-red-700 font-mono text-[11px]';
        }}
      }}

      async syncActiveSchoolToSupabase() {{
        if (!this.supabase) return;
        const s = this.getActiveSchool();
        try {{
          await this.supabase
            .from('silabs_school_configurations')
            .upsert([{{
              id: s.id,
              name: s.name,
              tenant_ref: s.tenantId || '',
              target_date: s.targetGoLiveDate || '',
              officer: s.configOfficer || '',
              pm: s.implementationPm || '',
              focal_person: s.schoolFocalPerson || '',
              status: s.status || 'IN PROGRESS',
              completion_pct: this.calculateCompletion(s),
              data: s
            }}], {{ onConflict: 'id' }});
          
          document.getElementById('statusBarText').textContent = `School '${{s.name}}' synced with Supabase.`;
        }} catch(e) {{
          console.warn('Silent Supabase sync warning:', e.message);
        }}
      }}

      copySupabaseSchema() {{
        const schema = `-- Silicon Labs School Configuration Table Schema
create table if not exists public.silabs_school_configurations (
  id text primary key,
  name text not null,
  tenant_ref text,
  target_date text,
  officer text,
  pm text,
  focal_person text,
  status text not null default 'IN PROGRESS',
  completion_pct integer not null default 0,
  data jsonb not null default '{{}}'::jsonb,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null,
  updated_at timestamp with time zone default timezone('utc'::text, now()) not null
);

alter table public.silabs_school_configurations enable row level security;
create policy "Allow all actions" on public.silabs_school_configurations for all using (true);`;
        
        navigator.clipboard.writeText(schema).then(() => {{
          alert('PostgreSQL Schema copied to clipboard! Paste it into Supabase SQL Editor.');
        }}).catch(() => {{
          prompt('Copy this SQL for Supabase:', schema);
        }});
      }}

      // --- RENDERING BINDINGS ---
      renderSchoolSelector() {{
        const sel = document.getElementById('schoolSelector');
        sel.innerHTML = this.schools.map(s => 
          `<option value="${{s.id}}" ${{s.id === this.activeSchoolId ? 'selected' : ''}}>${{s.name}}</option>`
        ).join('');
      }}

      calculateCompletion(school) {{
        let total = 0;
        let done = 0;
        
        // 1. Rules
        Object.values(school.rules || {{}}).forEach(v => {{ total++; if (v) done++; }});
        // 2. Profile
        Object.entries(school.profile || {{}}).forEach(([k, v]) => {{
          if (k !== 'notes' && typeof v === 'object') {{ total++; if (v.done) done++; }}
        }});
        // 3. Academic
        Object.entries(school.academic || {{}}).forEach(([k, v]) => {{
          if (typeof v === 'object' && 'verified' in v) {{ total++; if (v.verified) done++; }}
        }});
        // 4. Roles
        (school.roleChecks || []).forEach(v => {{ total++; if (v) done++; }});
        // 5. Modules
        Object.values(school.modules || {{}}).forEach(m => {{ total++; if (m.configured) done++; }});
        // 6. Security
        (school.securityChecks || []).forEach(v => {{ total++; if (v) done++; }});
        // 7. Testing
        Object.values(school.testing || {{}}).forEach(t => {{ total++; if (t.status === 'PASS') done++; }});
        // 9. Approvals
        (school.approvalChecks || []).forEach(v => {{ total++; if (v) done++; }});

        return total > 0 ? Math.round((done / total) * 100) : 0;
      }}

      bindActiveSchool() {{
        const s = this.getActiveSchool();
        document.getElementById('statusSchoolName').textContent = s.name;
        document.getElementById('metaSchoolName').value = s.name || '';
        document.getElementById('metaConfigOfficer').value = s.configOfficer || '';
        document.getElementById('metaConfigDate').value = s.configDate || '';

        // Project Info Table
        document.getElementById('infoSchoolName').value = s.name || '';
        document.getElementById('infoTenantRef').value = s.tenantId || '';
        document.getElementById('infoImplementationPm').value = s.implementationPm || '';
        document.getElementById('infoFocalPerson').value = s.schoolFocalPerson || '';
        document.getElementById('infoAgreedModules').value = s.agreedModules || '';
        document.getElementById('infoTargetDate').value = s.targetGoLiveDate || '';
        document.getElementById('infoSystemUrl').value = s.systemUrl || '';

        // Header Progress
        const pct = this.calculateCompletion(s);
        document.getElementById('headerProgressPct').textContent = pct + '%';
        const ring = document.getElementById('headerProgressRing');
        ring.setAttribute('stroke-dasharray', `${{pct}}, 100`);
        document.getElementById('headerProgressLabel').textContent = s.status || 'IN PROGRESS';

        // Status Badge in Header
        const badge = document.getElementById('activeSchoolStatusBadge');
        if (s.status === 'APPROVED') {{
          badge.textContent = 'APPROVED';
          badge.className = 'text-[10px] font-bold px-2 py-0.5 rounded font-mono bg-[#CCFF00] text-[#0A0A0C]';
        }} else if (s.status === 'APPROVED WITH ACTIONS') {{
          badge.textContent = 'CONDITIONAL';
          badge.className = 'text-[10px] font-bold px-2 py-0.5 rounded font-mono bg-amber-400 text-black';
        }} else {{
          badge.textContent = s.status || 'IN PROGRESS';
          badge.className = 'text-[10px] font-bold px-2 py-0.5 rounded font-mono bg-gray-200 text-black';
        }}

        // Render sections
        this.renderSection1(s);
        this.renderSection2(s);
        this.renderSection3(s);
        this.renderSection4(s);
        this.renderSection5(s);
        this.renderSection6(s);
        this.renderSection7(s);
        this.renderSection8(s);
        this.renderSection9(s);

        // Canvases
        setTimeout(() => this.redrawAllCanvases(), 50);
      }}

      // --- SECTION 1 ---
      renderSection1(s) {{
        const ruleLabels = [
          {{ key: 'reqFromAssessment', label: 'Use the completed School Assessment Form as the source of requirements.' }},
          {{ key: 'confirmAuthorizedRep', label: "Confirm the school's authorized representative before changing important settings." }},
          {{ key: 'testEnvironment', label: 'Configure and test in a non-production or test environment where available.' }},
          {{ key: 'uniqueAccounts', label: 'Use unique user accounts; do not share administrator passwords.' }},
          {{ key: 'leastPrivilege', label: 'Give each user only the access required for their job.' }},
          {{ key: 'recordDecisions', label: 'Record settings, decisions, changes, and approvals.' }},
          {{ key: 'noLiveDataUntilApproved', label: 'Do not import live data or announce go-live until configuration and testing are approved.' }}
        ];

        const container = document.getElementById('rulesCheckboxList');
        container.innerHTML = ruleLabels.map(r => `
          <label class="flex items-start gap-3 p-3 rounded-xl border border-gray-200 bg-[#F8F9FA] hover:bg-gray-100 transition cursor-pointer">
            <input type="checkbox" onchange="app.toggleRule('${{r.key}}', this.checked)" ${{s.rules?.[r.key] ? 'checked' : ''}} class="mt-0.5 w-4 h-4 rounded text-[#0A0A0C] focus:ring-[#CCFF00] accent-[#0A0A0C]">
            <span class="text-xs text-gray-700 font-medium">${{r.label}}</span>
          </label>
        `).join('');
      }}

      toggleRule(key, checked) {{
        const s = this.getActiveSchool();
        if (!s.rules) s.rules = {{}};
        s.rules[key] = checked;
        this.saveSchools();
      }}

      // --- SECTION 2 ---
      renderSection2(s) {{
        const settings = [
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

        const tbody = document.getElementById('profileTableBody');
        tbody.innerHTML = settings.map(item => {{
          const p = s.profile?.[item.key] || {{ value: '', done: false }};
          return `
            <tr class="hover:bg-gray-50">
              <td class="py-3 px-4 font-bold text-gray-700">${{item.label}}</td>
              <td class="py-2 px-4">
                <input type="text" value="${{p.value || ''}}" onchange="app.updateProfileValue('${{item.key}}', this.value)" class="w-full bg-transparent p-1 border-b border-gray-300 focus:border-[#0A0A0C] focus:outline-none text-xs">
              </td>
              <td class="py-2 px-4 text-center">
                <input type="checkbox" onchange="app.toggleProfileDone('${{item.key}}', this.checked)" ${{p.done ? 'checked' : ''}} class="w-4 h-4 rounded text-[#0A0A0C] accent-[#0A0A0C] cursor-pointer">
              </td>
            </tr>
          `;
        }}).join('');

        document.getElementById('profileNotes').value = s.profile?.notes || '';
      }}

      updateProfileValue(key, val) {{
        const s = this.getActiveSchool();
        if (!s.profile) s.profile = {{}};
        if (!s.profile[key]) s.profile[key] = {{}};
        s.profile[key].value = val;
        this.saveSchools();
      }}

      toggleProfileDone(key, checked) {{
        const s = this.getActiveSchool();
        if (!s.profile) s.profile = {{}};
        if (!s.profile[key]) s.profile[key] = {{}};
        s.profile[key].done = checked;
        this.saveSchools();
      }}

      updateProfileNotes(val) {{
        const s = this.getActiveSchool();
        if (!s.profile) s.profile = {{}};
        s.profile.notes = val;
        this.saveSchools();
      }}

      // --- SECTION 3 ---
      renderSection3(s) {{
        const settings = [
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

        const tbody = document.getElementById('academicTableBody');
        tbody.innerHTML = settings.map(item => {{
          const a = s.academic?.[item.key] || {{ value: '', verified: false }};
          return `
            <tr class="hover:bg-gray-50">
              <td class="py-3 px-4 font-bold text-gray-700">${{item.label}}</td>
              <td class="py-2 px-4">
                <input type="text" value="${{a.value || ''}}" onchange="app.updateAcademicValue('${{item.key}}', this.value)" class="w-full bg-transparent p-1 border-b border-gray-300 focus:border-[#0A0A0C] focus:outline-none text-xs">
              </td>
              <td class="py-2 px-4 text-center">
                <input type="checkbox" onchange="app.toggleAcademicVerified('${{item.key}}', this.checked)" ${{a.verified ? 'checked' : ''}} class="w-4 h-4 rounded text-[#0A0A0C] accent-[#0A0A0C] cursor-pointer">
              </td>
            </tr>
          `;
        }}).join('');

        document.getElementById('academicConfirmedBy').value = s.academicConfirmedBy || '';
        document.getElementById('academicDecisionItems').value = s.academicDecisionItems || '';
      }}

      updateAcademicValue(key, val) {{
        const s = this.getActiveSchool();
        if (!s.academic) s.academic = {{}};
        if (!s.academic[key]) s.academic[key] = {{}};
        s.academic[key].value = val;
        this.saveSchools();
      }}

      toggleAcademicVerified(key, checked) {{
        const s = this.getActiveSchool();
        if (!s.academic) s.academic = {{}};
        if (!s.academic[key]) s.academic[key] = {{}};
        s.academic[key].verified = checked;
        this.saveSchools();
      }}

      updateAcademicNotes(prop, val) {{
        const s = this.getActiveSchool();
        s[prop] = val;
        this.saveSchools();
      }}

      // --- SECTION 4 ---
      renderSection4(s) {{
        const roles = [
          {{ key: 'director', role: 'School director', act: 'View school-wide dashboards and approved reports; authorize selected actions' }},
          {{ key: 'registrar', role: 'Registrar', act: 'Manage admissions, student profiles, class allocation, and student records' }},
          {{ key: 'academicDirector', role: 'Academic director', act: 'Monitor academic setup, assessments, results, and academic reports' }},
          {{ key: 'teacher', role: 'Teacher', act: 'Access assigned classes; record attendance and marks as authorized' }},
          {{ key: 'finance', role: 'Finance officer', act: 'Manage approved fee structures, receipts, balances, and finance reports' }},
          {{ key: 'hr', role: 'HR / staff officer', act: 'Manage employee records and HR functions within assigned scope' }},
          {{ key: 'admin', role: 'IT / system administrator', act: 'Manage technical configuration and accounts; restrict sensitive data access' }},
          {{ key: 'parent', role: 'Parent / guardian', act: 'View only linked child information if parent portal is enabled' }}
        ];

        const tbody = document.getElementById('rolesTableBody');
        tbody.innerHTML = roles.map(r => {{
          const note = s.roles?.[r.key] || '';
          return `
            <tr class="hover:bg-gray-50">
              <td class="py-3 px-4 font-bold text-gray-800">${{r.role}}</td>
              <td class="py-3 px-4 text-gray-600">${{r.act}}</td>
              <td class="py-2 px-4">
                <input type="text" value="${{note}}" onchange="app.updateRoleNote('${{r.key}}', this.value)" placeholder="Approved by / notes..." class="w-full bg-transparent p-1 border-b border-gray-300 focus:border-[#0A0A0C] focus:outline-none text-xs">
              </td>
            </tr>
          `;
        }}).join('');

        const checks = [
          'Every account is linked to the correct person.',
          'Temporary passwords or secure invitation links are used where supported.',
          'Multi-factor authentication is enabled if available and appropriate.',
          'Administrative privileges are limited to designated staff.',
          'Parent accounts are linked to verified student/guardian relationships.',
          'Test accounts are removed or disabled before production launch.'
        ];

        const list = document.getElementById('rolesCheckboxesList');
        list.innerHTML = checks.map((c, i) => `
          <label class="flex items-start gap-3 p-3 rounded-xl border border-gray-200 bg-[#F8F9FA] hover:bg-gray-100 transition cursor-pointer">
            <input type="checkbox" onchange="app.toggleRoleCheck(${{i}}, this.checked)" ${{s.roleChecks?.[i] ? 'checked' : ''}} class="mt-0.5 w-4 h-4 rounded text-[#0A0A0C] accent-[#0A0A0C]">
            <span class="text-xs text-gray-700 font-medium">${{c}}</span>
          </label>
        `).join('');
      }}

      updateRoleNote(key, val) {{
        const s = this.getActiveSchool();
        if (!s.roles) s.roles = {{}};
        s.roles[key] = val;
        this.saveSchools();
      }}

      toggleRoleCheck(idx, checked) {{
        const s = this.getActiveSchool();
        if (!s.roleChecks) s.roleChecks = [false, false, false, false, false, false];
        s.roleChecks[idx] = checked;
        this.saveSchools();
      }}

      // --- SECTION 5 ---
      renderSection5(s) {{
        const modules = [
          {{ key: 'studentRegistration', label: 'Student registration', desc: 'Required fields, student number format, admission status, transfer/withdrawal workflow' }},
          {{ key: 'attendance', label: 'Attendance', desc: 'Attendance statuses, daily periods, authorized markers, late/absence rules' }},
          {{ key: 'academicManagement', label: 'Academic management', desc: 'Subjects, assessment types, grading, result approval, report cards' }},
          {{ key: 'teacherStaff', label: 'Teacher / staff management', desc: 'Departments, positions, employment status, staff records' }},
          {{ key: 'finance', label: 'Finance', desc: 'Fee items, billing periods, discounts/waivers, payment methods, receipt numbering, approvals' }},
          {{ key: 'parentPortal', label: 'Parent portal', desc: 'Account verification, child linking, visible information, communication preferences' }},
          {{ key: 'notifications', label: 'Notifications', desc: 'Approved message templates, recipients, channels, consent and opt-out rules' }},
          {{ key: 'timetable', label: 'Timetable', desc: 'Periods, rooms, teacher assignments, conflict rules' }},
          {{ key: 'library', label: 'Library', desc: 'Book categories, lending rules, due dates, fines if applicable' }},
          {{ key: 'inventory', label: 'Inventory', desc: 'Asset categories, item codes, locations, responsible custodians' }},
          {{ key: 'studentId', label: 'Student ID integration', desc: 'ID number format, QR/barcode/card mapping, printing and access rules' }},
          {{ key: 'reports', label: 'Reports and analytics', desc: 'Approved reports, filters, export permissions, reporting periods' }}
        ];

        const tbody = document.getElementById('modulesTableBody');
        tbody.innerHTML = modules.map(m => {{
          const mod = s.modules?.[m.key] || {{ configured: false, notes: '' }};
          const isConfig = mod.configured;
          return `
            <tr class="hover:bg-gray-50">
              <td class="py-3 px-4 font-bold text-gray-800">${{m.label}}</td>
              <td class="py-3 px-4 text-gray-600">${{m.desc}}</td>
              <td class="py-2 px-4 text-center">
                <div class="inline-flex rounded-lg border border-gray-300 p-0.5 bg-gray-100 text-xs">
                  <button type="button" onclick="app.setModuleStatus('${{m.key}}', true)" class="px-2.5 py-1 rounded-md font-bold transition ${{isConfig ? 'bg-[#CCFF00] text-[#0A0A0C] shadow-sm' : 'text-gray-500 hover:text-black'}}">Configured</button>
                  <button type="button" onclick="app.setModuleStatus('${{m.key}}', false)" class="px-2.5 py-1 rounded-md font-bold transition ${{!isConfig ? 'bg-white text-black shadow-sm' : 'text-gray-500 hover:text-black'}}">N/A</button>
                </div>
              </td>
              <td class="py-2 px-4">
                <input type="text" value="${{mod.notes || ''}}" onchange="app.updateModuleNotes('${{m.key}}', this.value)" placeholder="Notes..." class="w-full bg-transparent p-1 border-b border-gray-300 focus:border-[#0A0A0C] focus:outline-none text-xs">
              </td>
            </tr>
          `;
        }}).join('');
      }}

      setModuleStatus(key, conf) {{
        const s = this.getActiveSchool();
        if (!s.modules) s.modules = {{}};
        if (!s.modules[key]) s.modules[key] = {{}};
        s.modules[key].configured = conf;
        this.saveSchools();
        this.renderSection5(s);
      }}

      updateModuleNotes(key, val) {{
        const s = this.getActiveSchool();
        if (!s.modules) s.modules = {{}};
        if (!s.modules[key]) s.modules[key] = {{}};
        s.modules[key].notes = val;
        this.saveSchools();
      }}

      // --- SECTION 6 ---
      renderSection6(s) {{
        const checks = [
          'Access is role-based and follows least-privilege principles.',
          'Default or shared passwords have been changed or removed.',
          'Sensitive student and employee information is visible only to authorized users.',
          'Secure connections are used for web access where supported.',
          'Data export permissions are restricted and approved.',
          'Backup frequency, storage location, and responsible owner are confirmed.',
          'Backup restoration procedure is understood and tested where feasible.',
          'User offboarding and password reset procedures are defined.',
          'School and Silicon Labs responsibilities for data handling are documented.'
        ];

        const container = document.getElementById('securityCheckboxesList');
        container.innerHTML = checks.map((c, i) => `
          <label class="flex items-start gap-3 p-3 rounded-xl border border-gray-200 bg-[#F8F9FA] hover:bg-gray-100 transition cursor-pointer">
            <input type="checkbox" onchange="app.toggleSecurityCheck(${{i}}, this.checked)" ${{s.securityChecks?.[i] ? 'checked' : ''}} class="mt-0.5 w-4 h-4 rounded text-[#0A0A0C] accent-[#0A0A0C]">
            <span class="text-xs text-gray-700 font-medium">${{c}}</span>
          </label>
        `).join('');

        document.getElementById('securityDecisionsNotes').value = s.securityDecisionsNotes || '';
      }}

      toggleSecurityCheck(idx, checked) {{
        const s = this.getActiveSchool();
        if (!s.securityChecks) s.securityChecks = [];
        s.securityChecks[idx] = checked;
        this.saveSchools();
      }}

      updateSecurityNotes(val) {{
        const s = this.getActiveSchool();
        s.securityDecisionsNotes = val;
        this.saveSchools();
      }}

      // --- SECTION 7 ---
      renderSection7(s) {{
        const tests = [
          {{ key: 'schoolProfile', name: 'School profile', outcome: 'Correct name, branding, contact and calendar display' }},
          {{ key: 'academicStructure', name: 'Academic structure', outcome: 'Correct grades, sections, subjects and terms appear' }},
          {{ key: 'userPermissions', name: 'User permissions', outcome: 'Each role can perform permitted tasks and cannot access restricted functions' }},
          {{ key: 'studentWorkflow', name: 'Student workflow', outcome: 'A sample student can be registered and assigned correctly' }},
          {{ key: 'attendance', name: 'Attendance', outcome: 'Authorized user can record and view attendance accurately' }},
          {{ key: 'academicWorkflow', name: 'Academic workflow', outcome: 'Assessment and grade calculations follow approved rules' }},
          {{ key: 'financeWorkflow', name: 'Finance workflow', outcome: 'Test transaction produces correct receipt and balance' }},
          {{ key: 'parentAccess', name: 'Parent access', outcome: "Parent sees only the linked child's permitted information" }},
          {{ key: 'reports', name: 'Reports', outcome: 'Required reports show accurate sample data' }},
          {{ key: 'notificationsIntegration', name: 'Notifications / integration', outcome: 'Configured channels and integrations work as agreed' }},
          {{ key: 'backupRecovery', name: 'Backup / recovery', outcome: 'Backup and restoration process is verified as agreed' }}
        ];

        const tbody = document.getElementById('testingTableBody');
        tbody.innerHTML = tests.map(t => {{
          const test = s.testing?.[t.key] || {{ status: 'PASS', notes: '' }};
          const cur = test.status || 'PASS';
          return `
            <tr class="hover:bg-gray-50">
              <td class="py-3 px-4 font-bold text-gray-800">${{t.name}}</td>
              <td class="py-3 px-4 text-gray-600">${{t.outcome}}</td>
              <td class="py-2 px-4 text-center">
                <div class="inline-flex rounded-lg border border-gray-300 p-0.5 bg-gray-100 text-xs font-mono">
                  <button type="button" onclick="app.setTestStatus('${{t.key}}', 'PASS')" class="px-2 py-1 rounded font-bold transition ${{cur === 'PASS' ? 'bg-[#CCFF00] text-[#0A0A0C] shadow-sm' : 'text-gray-500 hover:text-black'}}">PASS</button>
                  <button type="button" onclick="app.setTestStatus('${{t.key}}', 'FAIL')" class="px-2 py-1 rounded font-bold transition ${{cur === 'FAIL' ? 'bg-rose-600 text-white shadow-sm' : 'text-gray-500 hover:text-black'}}">FAIL</button>
                  <button type="button" onclick="app.setTestStatus('${{t.key}}', 'N/A')" class="px-2 py-1 rounded font-bold transition ${{cur === 'N/A' ? 'bg-white text-black shadow-sm' : 'text-gray-500 hover:text-black'}}">N/A</button>
                </div>
              </td>
              <td class="py-2 px-4">
                <input type="text" value="${{test.notes || ''}}" onchange="app.updateTestNotes('${{t.key}}', this.value)" placeholder="Defect / issue ref..." class="w-full bg-transparent p-1 border-b border-gray-300 focus:border-[#0A0A0C] focus:outline-none text-xs">
              </td>
            </tr>
          `;
        }}).join('');

        document.getElementById('testingTestedBy').value = s.testingTestedBy || '';
        document.getElementById('testingDefects').value = s.testingDefects || '';
      }}

      setTestStatus(key, status) {{
        const s = this.getActiveSchool();
        if (!s.testing) s.testing = {{}};
        if (!s.testing[key]) s.testing[key] = {{}};
        s.testing[key].status = status;
        this.saveSchools();
        this.renderSection7(s);
      }}

      updateTestNotes(key, val) {{
        const s = this.getActiveSchool();
        if (!s.testing) s.testing = {{}};
        if (!s.testing[key]) s.testing[key] = {{}};
        s.testing[key].notes = val;
        this.saveSchools();
      }}

      updateTestingMeta(prop, val) {{
        const s = this.getActiveSchool();
        s[prop] = val;
        this.saveSchools();
      }}

      // --- SECTION 8 ---
      renderSection8(s) {{
        const tbody = document.getElementById('changeLogTableBody');
        const logs = s.changeLog || [];
        if (logs.length === 0) {{
          tbody.innerHTML = `<tr><td colspan="6" class="py-4 text-center text-gray-400 italic">No configuration change log entries recorded yet. Click 'Add Change Log Entry' above.</td></tr>`;
          return;
        }}
        tbody.innerHTML = logs.map((item, idx) => `
          <tr class="hover:bg-gray-50">
            <td class="py-2 px-3"><input type="date" value="${{item.date || ''}}" onchange="app.updateChangeLog(${{idx}}, 'date', this.value)" class="w-full bg-transparent p-1 text-xs"></td>
            <td class="py-2 px-3"><input type="text" value="${{item.change || ''}}" onchange="app.updateChangeLog(${{idx}}, 'change', this.value)" class="w-full bg-transparent p-1 text-xs"></td>
            <td class="py-2 px-3"><input type="text" value="${{item.reason || ''}}" onchange="app.updateChangeLog(${{idx}}, 'reason', this.value)" class="w-full bg-transparent p-1 text-xs"></td>
            <td class="py-2 px-3"><input type="text" value="${{item.changedBy || ''}}" onchange="app.updateChangeLog(${{idx}}, 'changedBy', this.value)" class="w-full bg-transparent p-1 text-xs"></td>
            <td class="py-2 px-3"><input type="text" value="${{item.verifiedBy || ''}}" onchange="app.updateChangeLog(${{idx}}, 'verifiedBy', this.value)" class="w-full bg-transparent p-1 text-xs"></td>
            <td class="py-2 px-2 text-center">
              <button onclick="app.removeChangeLogRow(${{idx}})" class="text-rose-600 hover:text-rose-800 text-xs font-bold">✕</button>
            </td>
          </tr>
        `).join('');
      }}

      addChangeLogRow() {{
        const s = this.getActiveSchool();
        if (!s.changeLog) s.changeLog = [];
        s.changeLog.push({{
          date: new Date().toISOString().split('T')[0],
          change: '',
          reason: '',
          changedBy: s.configOfficer || 'Admin',
          verifiedBy: s.implementationPm || 'PM'
        }});
        this.saveSchools();
        this.renderSection8(s);
      }}

      updateChangeLog(idx, prop, val) {{
        const s = this.getActiveSchool();
        if (s.changeLog?.[idx]) {{
          s.changeLog[idx][prop] = val;
          this.saveSchools();
        }}
      }}

      removeChangeLogRow(idx) {{
        const s = this.getActiveSchool();
        if (s.changeLog) {{
          s.changeLog.splice(idx, 1);
          this.saveSchools();
          this.renderSection8(s);
        }}
      }}

      // --- SECTION 9 ---
      renderSection9(s) {{
        const checks = [
          'School profile and academic structure have been reviewed.',
          'User roles and permissions have been approved.',
          'Included modules have been configured or marked not applicable.',
          'Security and backup arrangements have been reviewed.',
          'Configuration tests have been completed and critical defects addressed.',
          'Outstanding items have owners and due dates.'
        ];

        const container = document.getElementById('approvalCheckboxesList');
        container.innerHTML = checks.map((c, i) => `
          <label class="flex items-start gap-3 p-3 rounded-xl border border-gray-200 bg-[#F8F9FA] hover:bg-gray-100 transition cursor-pointer">
            <input type="checkbox" onchange="app.toggleApprovalCheck(${{i}}, this.checked)" ${{s.approvalChecks?.[i] ? 'checked' : ''}} class="mt-0.5 w-4 h-4 rounded text-[#0A0A0C] accent-[#0A0A0C]">
            <span class="text-xs text-gray-700 font-medium">${{c}}</span>
          </label>
        `).join('');

        document.getElementById('approvalOutstandingItems').value = s.approvalOutstandingItems || '';

        // Approval Status Selector Cards
        const statuses = [
          {{ key: 'APPROVED', title: 'APPROVED', desc: 'Ready for data migration and user acceptance testing.' }},
          {{ key: 'APPROVED WITH ACTIONS', title: 'APPROVED WITH ACTIONS', desc: 'Proceed only after listed actions are completed.' }},
          {{ key: 'NOT APPROVED', title: 'NOT APPROVED', desc: 'Resolve major issues and repeat verification.' }}
        ];

        const cardsContainer = document.getElementById('approvalStatusCards');
        cardsContainer.innerHTML = statuses.map(st => {{
          const isSelected = s.status === st.key;
          return `
            <div onclick="app.setApprovalStatus('${{st.key}}')" class="cursor-pointer p-4 rounded-xl border-2 transition ${{isSelected ? 'border-[#0A0A0C] bg-[#F8F9FA] ring-2 ring-[#CCFF00]' : 'border-gray-200 hover:border-gray-400'}}">
              <div class="flex items-center gap-2">
                <span class="w-4 h-4 rounded-full border-2 flex items-center justify-center ${{isSelected ? 'border-[#0A0A0C] bg-[#0A0A0C]' : 'border-gray-400'}}">
                  ${{isSelected ? '<span class="w-1.5 h-1.5 rounded-full bg-[#CCFF00]"></span>' : ''}}
                </span>
                <span class="text-xs font-black text-[#0A0A0C] font-mono">${{st.title}}</span>
              </div>
              <p class="text-[11px] text-gray-600 mt-2">${{st.desc}}</p>
            </div>
          `;
        }}).join('');

        // Signatures meta
        document.getElementById('sigOfficerName').value = s.signatures?.officer?.name || s.configOfficer || '';
        document.getElementById('sigOfficerDate').value = s.signatures?.officer?.date || s.configDate || '';
        document.getElementById('sigRepName').value = s.signatures?.rep?.name || s.schoolFocalPerson || '';
        document.getElementById('sigRepDate').value = s.signatures?.rep?.date || s.configDate || '';
        document.getElementById('sigPmName').value = s.signatures?.pm?.name || s.implementationPm || '';
        document.getElementById('sigPmDate').value = s.signatures?.pm?.date || s.configDate || '';
      }}

      setApprovalStatus(st) {{
        const s = this.getActiveSchool();
        s.status = st;
        this.saveSchools();
        this.bindActiveSchool();
      }}

      toggleApprovalCheck(idx, checked) {{
        const s = this.getActiveSchool();
        if (!s.approvalChecks) s.approvalChecks = [];
        s.approvalChecks[idx] = checked;
        this.saveSchools();
      }}

      updateApprovalNotes(prop, val) {{
        const s = this.getActiveSchool();
        s[prop] = val;
        this.saveSchools();
      }}

      updateSigMeta(party, field, val) {{
        const s = this.getActiveSchool();
        if (!s.signatures) s.signatures = {{}};
        if (!s.signatures[party]) s.signatures[party] = {{}};
        s.signatures[party][field] = val;
        this.saveSchools();
      }}

      // --- SIGNATURE CANVAS ENGINE ---
      initSignatureCanvases() {{
        ['officer', 'rep', 'pm'].forEach(party => {{
          const canvas = document.getElementById('canvas' + party.charAt(0).toUpperCase() + party.slice(1));
          if (!canvas) return;
          const ctx = canvas.getContext('2d');
          let drawing = false;

          const resize = () => {{
            const rect = canvas.getBoundingClientRect();
            canvas.width = rect.width;
            canvas.height = rect.height;
            this.redrawCanvas(party);
          }};

          const getPos = (e) => {{
            const rect = canvas.getBoundingClientRect();
            const clientX = e.touches ? e.touches[0].clientX : e.clientX;
            const clientY = e.touches ? e.touches[0].clientY : e.clientY;
            return {{
              x: clientX - rect.left,
              y: clientY - rect.top
            }};
          }};

          const start = (e) => {{
            drawing = true;
            const pos = getPos(e);
            ctx.beginPath();
            ctx.moveTo(pos.x, pos.y);
            ctx.lineWidth = 2.5;
            ctx.lineCap = 'round';
            ctx.strokeStyle = '#0A0A0C';
            e.preventDefault();
          }};

          const move = (e) => {{
            if (!drawing) return;
            const pos = getPos(e);
            ctx.lineTo(pos.x, pos.y);
            ctx.stroke();
            e.preventDefault();
          }};

          const stop = () => {{
            if (!drawing) return;
            drawing = false;
            // Save data URL
            const s = this.getActiveSchool();
            if (!s.signatures) s.signatures = {{}};
            if (!s.signatures[party]) s.signatures[party] = {{}};
            s.signatures[party].dataUrl = canvas.toDataURL();
            this.saveSchools();
          }};

          canvas.addEventListener('mousedown', start);
          canvas.addEventListener('mousemove', move);
          window.addEventListener('mouseup', stop);

          canvas.addEventListener('touchstart', start, {{ passive: false }});
          canvas.addEventListener('touchmove', move, {{ passive: false }});
          canvas.addEventListener('touchend', stop);

          this.sigPads[party] = {{ canvas, ctx, resize }};
          resize();
        }});
      }}

      redrawCanvas(party) {{
        const s = this.getActiveSchool();
        const pad = this.sigPads[party];
        if (!pad) return;
        const dataUrl = s.signatures?.[party]?.dataUrl;
        pad.ctx.clearRect(0, 0, pad.canvas.width, pad.canvas.height);
        if (dataUrl) {{
          const img = new Image();
          img.onload = () => {{
            pad.ctx.drawImage(img, 0, 0, pad.canvas.width, pad.canvas.height);
          }};
          img.src = dataUrl;
        }}
      }}

      redrawAllCanvases() {{
        ['officer', 'rep', 'pm'].forEach(p => {{
          if (this.sigPads[p]) this.sigPads[p].resize();
        }});
      }}

      clearSignature(party) {{
        const pad = this.sigPads[party];
        if (pad) {{
          pad.ctx.clearRect(0, 0, pad.canvas.width, pad.canvas.height);
          const s = this.getActiveSchool();
          if (s.signatures?.[party]) delete s.signatures[party].dataUrl;
          this.saveSchools();
        }}
      }}

      // --- META UPDATES ---
      updateMeta(prop, val) {{
        const s = this.getActiveSchool();
        s[prop] = val;
        this.saveSchools();
        this.renderSchoolSelector();
      }}

      saveActiveSchool() {{
        this.saveSchools();
        alert(`Configuration for institution '${{this.getActiveSchool().name}}' saved and verified.`);
      }}

      // --- DASHBOARD RENDERING ---
      renderDashboard() {{
        const total = this.schools.length;
        document.getElementById('dashTotalSchools').textContent = total;

        // Passed tests calculation
        let passedTests = 0;
        let totalTests = 0;
        let defectsCount = 0;
        let approvedCount = 0;

        this.schools.forEach(s => {{
          if (s.status === 'APPROVED') approvedCount++;
          Object.values(s.testing || {{}}).forEach(t => {{
            totalTests++;
            if (t.status === 'PASS') passedTests++;
            if (t.status === 'FAIL') defectsCount++;
          }});
        }});

        const passPct = totalTests > 0 ? Math.round((passedTests / totalTests) * 100) : 0;
        document.getElementById('dashPassRate').textContent = passPct + '%';
        document.getElementById('dashPassFraction').textContent = `${{passedTests}}/${{totalTests}} tests verified`;
        document.getElementById('dashDefectsCount').textContent = defectsCount;
        document.getElementById('dashApprovedCount').textContent = approvedCount;

        // Render Schools Grid
        const grid = document.getElementById('dashboardSchoolsGrid');
        grid.innerHTML = this.schools.map(s => {{
          const pct = this.calculateCompletion(s);
          const isAppr = s.status === 'APPROVED';
          const isCond = s.status === 'APPROVED WITH ACTIONS';
          return `
            <div class="p-5 rounded-2xl border border-gray-200 bg-[#F8F9FA] hover:shadow-lg transition flex flex-col justify-between">
              <div>
                <div class="flex items-center justify-between">
                  <span class="text-[10px] font-mono font-bold px-2 py-0.5 rounded ${{isAppr ? 'bg-[#CCFF00] text-[#0A0A0C]' : isCond ? 'bg-amber-400 text-black' : 'bg-gray-200 text-black'}}">${{s.status || 'IN PROGRESS'}}</span>
                  <span class="text-xs font-mono font-bold text-gray-500">${{s.tenantId || ''}}</span>
                </div>
                <h4 class="text-base font-extrabold text-[#0A0A0C] mt-2">${{s.name}}</h4>
                <div class="text-xs text-gray-600 mt-1">PM: ${{s.implementationPm || 'Unassigned'}}</div>
                <div class="text-xs text-gray-600">Go-Live: <strong class="text-[#0A0A0C]">${{s.targetGoLiveDate || 'TBD'}}</strong></div>

                <!-- Progress Bar (10% Lemon Fill) -->
                <div class="mt-4">
                  <div class="flex justify-between text-xs font-mono font-bold text-gray-700 mb-1">
                    <span>Readiness</span>
                    <span>${{pct}}%</span>
                  </div>
                  <div class="w-full bg-gray-200 h-2.5 rounded-full overflow-hidden">
                    <div class="bg-[#CCFF00] h-full rounded-full transition-all duration-500" style="width: ${{pct}}%"></div>
                  </div>
                </div>
              </div>

              <div class="mt-5 pt-3 border-t border-gray-200 flex items-center justify-between">
                <button onclick="app.switchSchool('${{s.id}}'); app.switchView('checklist');" class="btn-black px-3.5 py-1.5 rounded-xl text-xs flex items-center gap-1 font-bold">
                  <span>Open Audit Record</span>
                  <span>→</span>
                </button>
              </div>
            </div>
          `;
        }}).join('');

        // Render UAT Multi-School Scoreboard
        const uatTable = document.getElementById('dashboardUatTable');
        const testNames = [
          'School Profile', 'Academic Structure', 'User Permissions',
          'Student Workflow', 'Attendance', 'Academic Workflow',
          'Finance Workflow', 'Parent Access', 'Reports',
          'Notifications / Integration', 'Backup / Recovery'
        ];
        const testKeys = [
          'schoolProfile', 'academicStructure', 'userPermissions',
          'studentWorkflow', 'attendance', 'academicWorkflow',
          'financeWorkflow', 'parentAccess', 'reports',
          'notificationsIntegration', 'backupRecovery'
        ];

        let uatHtml = `
          <thead class="bg-[#0A0A0C] text-white font-mono uppercase text-[11px]">
            <tr>
              <th class="py-3 px-4">Core Integration Test</th>
              ${{this.schools.map(s => `<th class="py-3 px-4 text-center">${{s.name}}</th>`).join('')}}
            </tr>
          </thead>
          <tbody class="divide-y divide-gray-200 font-medium">
        `;

        testKeys.forEach((k, idx) => {{
          uatHtml += `
            <tr class="hover:bg-gray-50">
              <td class="py-3 px-4 font-bold text-gray-800">${{testNames[idx]}}</td>
              ${{this.schools.map(s => {{
                const st = s.testing?.[k]?.status || 'PASS';
                const badge = st === 'PASS' 
                  ? '<span class="px-2 py-0.5 rounded bg-[#CCFF00] text-[#0A0A0C] font-mono font-bold text-[10px]">PASS</span>'
                  : st === 'FAIL'
                  ? '<span class="px-2 py-0.5 rounded bg-rose-600 text-white font-mono font-bold text-[10px]">FAIL</span>'
                  : '<span class="px-2 py-0.5 rounded bg-gray-200 text-gray-700 font-mono font-bold text-[10px]">N/A</span>';
                return `<td class="py-3 px-4 text-center">${{badge}}</td>`;
              }}).join('')}}
            </tr>
          `;
        }});
        uatHtml += `</tbody>`;
        uatTable.innerHTML = uatHtml;

        // Render Defects Radar
        const defContainer = document.getElementById('dashboardDefectsList');
        const defects = [];
        this.schools.forEach(s => {{
          Object.entries(s.testing || {{}}).forEach(([k, t]) => {{
            if (t.status === 'FAIL') {{
              defects.push({{ school: s.name, schoolId: s.id, test: k, notes: t.notes || 'Defect reported during pre-flight UAT' }});
            }}
          }});
        }});

        if (defects.length === 0) {{
          defContainer.innerHTML = `<div class="p-4 rounded-xl bg-green-50 text-green-800 text-xs font-semibold">✓ Zero active defects. All tested components verified operational.</div>`;
        }} else {{
          defContainer.innerHTML = defects.map(d => `
            <div class="p-4 rounded-xl border border-rose-200 bg-rose-50 flex items-center justify-between">
              <div>
                <div class="flex items-center gap-2">
                  <span class="px-2 py-0.5 rounded bg-rose-600 text-white text-[10px] font-mono font-bold">BLOCKER</span>
                  <span class="text-xs font-bold text-[#0A0A0C]">${{d.school}}</span>
                  <span class="text-xs text-gray-500 font-mono">Test: ${{d.test}}</span>
                </div>
                <div class="text-xs text-rose-800 mt-1 font-medium">${{d.notes}}</div>
              </div>
              <button onclick="app.switchSchool('${{d.schoolId}}'); app.switchView('checklist');" class="btn-black px-3 py-1 rounded-lg text-xs font-bold">
                Jump to Fix →
              </button>
            </div>
          `).join('');
        }}
      }}

      // --- NEW INSTITUTION MODAL ---
      openNewSchoolModal() {{
        document.getElementById('modalNewSchool').classList.remove('hidden');
      }}

      closeNewSchoolModal() {{
        document.getElementById('modalNewSchool').classList.add('hidden');
      }}

      submitNewSchool() {{
        const name = document.getElementById('newSchoolName').value.trim();
        if (!name) {{
          alert('Please enter school name.');
          return;
        }}
        const tenant = document.getElementById('newSchoolTenant').value.trim() || 'SL-ETH-' + Math.floor(1000 + Math.random()*9000);
        const date = document.getElementById('newSchoolDate').value || new Date().toISOString().split('T')[0];
        const pm = document.getElementById('newSchoolPm').value.trim() || 'Implementation PM';

        const newId = 'sch-' + Date.now();
        const base = JSON.parse(JSON.stringify(INITIAL_SCHOOLS[0]));
        base.id = newId;
        base.name = name;
        base.tenantId = tenant;
        base.targetGoLiveDate = date;
        base.implementationPm = pm;
        base.status = 'IN PROGRESS';
        base.signatures = {{}};

        this.schools.push(base);
        this.activeSchoolId = newId;
        this.saveSchools();
        this.renderSchoolSelector();
        this.bindActiveSchool();
        this.closeNewSchoolModal();
        this.switchView('checklist');
      }}

    }}

    // Bootstrap Singleton
    const app = new SiliconLabsApp();
    window.addEventListener('DOMContentLoaded', () => app.init());
  </script>

</body>
</html>
'''
    with open(OUTPUT_PATH, 'w', encoding='utf-8') as f:
        f.write(html)
    print("SUCCESS: 60-30-10 Lemon Green/White/Black webapp generated at:", OUTPUT_PATH)

if __name__ == '__main__':
    build()
