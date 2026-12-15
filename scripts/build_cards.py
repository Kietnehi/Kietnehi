#!/usr/bin/env python3
"""Build dark and light SVG project cards for the @Kietnehi profile README."""

from pathlib import Path
from xml.sax.saxutils import escape

# Single data table for all six project cards (text wrapped by hand).
CARDS = [
    {
        "slug": "ai-for-education",
        "title": "AI for Education",
        "description": [
            "Turns uploaded documents into slides,",
            "podcasts, minigames and a Q&A chatbot",
            "for teachers and students.",
        ],
        "stack": "FastAPI · Next.js · MongoDB · ChromaDB",
        "illustration": "ai_for_education",
        "alt": (
            "Project card for AI for Education: a document branching into a slide, "
            "an audio waveform, and a chat bubble."
        ),
    },
    {
        "slug": "agent-sql",
        "title": "Agent SQL",
        "description": [
            "Multi-agent system that turns",
            "plain-language questions into checked",
            "SQL queries and runs them.",
        ],
        "stack": "FastAPI · Next.js · PostgreSQL · Docker",
        "illustration": "agent_sql",
        "alt": (
            "Project card for Agent SQL: a question prompt passing through three "
            "agent nodes with verification into a result table."
        ),
    },
    {
        "slug": "graphrag",
        "title": "Multimodal GraphRAG",
        "description": [
            "Chatbot over PDF, image, audio and",
            "video, combining a knowledge graph",
            "with vector search.",
        ],
        "stack": "Neo4j · RAG-Anything · FastAPI · Next.js",
        "illustration": "graphrag",
        "alt": (
            "Project card for Multimodal GraphRAG: a small knowledge graph with "
            "one highlighted retrieval path."
        ),
    },
    {
        "slug": "microbooks",
        "title": "MicroBooks",
        "description": [
            "Event-driven bookstore microservices",
            "with CI/CD, metrics, logs and traces.",
        ],
        "stack": "Kafka · FastAPI · Kubernetes · Grafana",
        "illustration": "microbooks",
        "alt": (
            "Project card for MicroBooks: microservices on both sides of an event "
            "log carrying an orange message."
        ),
    },
    {
        "slug": "uav-detection",
        "title": "UAV Person Detection",
        "description": [
            "Finds people in live video for",
            "flood-rescue drones, streamed to the",
            "browser in real time.",
        ],
        "stack": "YOLO · FastAPI WebSocket · React",
        "illustration": "uav_detection",
        "alt": (
            "Project card for UAV Person Detection: a drone above casting a view "
            "cone onto a person inside orange detection brackets."
        ),
    },
    {
        "slug": "foodfast",
        "title": "FoodFast",
        "description": [
            "Food delivery platform with drone",
            "management, for customers,",
            "restaurants and admins.",
        ],
        "stack": "Node.js · React · MongoDB · AWS",
        "illustration": "foodfast",
        "alt": (
            "Project card for FoodFast: an arched delivery route from a restaurant "
            "to a house with a drone in flight."
        ),
    },
]

THEMES = {
    "dark": {
        "surface": "#141413",
        "inset": "#1c1b19",
        "border": "#262524",
        "border_strong": "#3a3836",
        "text": "#f5f5f4",
        "body": "#d6d3d1",
        "muted": "#a8a29e",
        "accent": "#fb923c",
        "accent_text": "#fdba74",
    },
    "light": {
        "surface": "#ffffff",
        "inset": "#f5f5f4",
        "border": "#e7e5e4",
        "border_strong": "#d6d3d1",
        "text": "#1c1917",
        "body": "#44403c",
        "muted": "#736c67",
        "accent": "#ea580c",
        "accent_text": "#c2410c",
    },
}

SANS_FONT = '"Geist","Inter",system-ui,-apple-system,"Segoe UI",sans-serif'
MONO_FONT = '"Geist Mono","JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,monospace'

WIDTH = 410
HEIGHT = 220
BAND_Y = 84


def ill_ai_for_education(t: dict) -> tuple[str, str]:
    css = """
    .flow { fill: none; stroke-width: 2.4; stroke-linecap: round; stroke-dasharray: 12 108; stroke-dashoffset: 12; }
    @keyframes flow { to { stroke-dashoffset: -108; } }
    .bar { transform-box: fill-box; transform-origin: center; animation: bar 0.9s ease-in-out infinite alternate; }
    @keyframes bar { from { transform: scaleY(0.35); } to { transform: scaleY(1.35); } }
    .write { stroke-dasharray: 60; animation: write 3s ease-in-out infinite; }
    @keyframes write { 0% { stroke-dashoffset: 60; } 45%, 100% { stroke-dashoffset: 0; } }"""
    svg = f"""
    <!-- Connectors: document to 3-way branch -->
    <line x1="120" y1="42" x2="176" y2="42" stroke="{t['muted']}" stroke-width="1.4" stroke-linecap="round"/>
    <path d="M 176 42 C 206 42, 214 18, 248 18" fill="none" stroke="{t['muted']}" stroke-width="1.3" stroke-linecap="round"/>
    <line x1="176" y1="42" x2="248" y2="42" stroke="{t['muted']}" stroke-width="1.3" stroke-linecap="round"/>
    <path d="M 176 42 C 206 42, 214 64, 248 64" fill="none" stroke="{t['muted']}" stroke-width="1.3" stroke-linecap="round"/>
    <!-- Small endpoint ticks -->
    <circle cx="248" cy="18" r="2" fill="{t['muted']}"/>
    <circle cx="248" cy="42" r="2" fill="{t['muted']}"/>
    <circle cx="248" cy="64" r="2" fill="{t['muted']}"/>
    <!-- Source document -->
    <path d="M 78 17 H 109 L 120 28 V 67 H 78 Z" fill="{t['surface']}" stroke="{t['body']}" stroke-width="1.5" stroke-linejoin="round"/>
    <path d="M 109 17 V 28 H 120" fill="none" stroke="{t['body']}" stroke-width="1.4" stroke-linejoin="round"/>
    <line x1="86" y1="37" x2="110" y2="37" stroke="{t['muted']}" stroke-width="1.4" stroke-linecap="round"/>
    <line x1="86" y1="45" x2="112" y2="45" stroke="{t['muted']}" stroke-width="1.4" stroke-linecap="round"/>
    <line x1="86" y1="53" x2="103" y2="53" stroke="{t['muted']}" stroke-width="1.4" stroke-linecap="round"/>
    <!-- Branch hub -->
    <circle cx="176" cy="42" r="4" fill="{t['surface']}" stroke="{t['body']}" stroke-width="1.5"/>
    <!-- Output 1: Slide -->
    <rect x="256" y="8" width="70" height="20" rx="4" fill="{t['surface']}" stroke="{t['muted']}" stroke-width="1.4"/>
    <line class="anim write" x1="263" y1="14" x2="287" y2="14" stroke="{t['body']}" stroke-width="1.4" stroke-linecap="round"/>
    <rect x="263" y="18.2" width="13" height="5.6" rx="1.4" fill="none" stroke="{t['muted']}" stroke-width="1.1"/>
    <line x1="282" y1="19.8" x2="318" y2="19.8" stroke="{t['border_strong']}" stroke-width="1.3" stroke-linecap="round"/>
    <line x1="282" y1="23.2" x2="307" y2="23.2" stroke="{t['border_strong']}" stroke-width="1.3" stroke-linecap="round"/>
    <!-- Output 2: Podcast waveform -->
    <rect x="256" y="33" width="70" height="18" rx="9" fill="{t['surface']}" stroke="{t['muted']}" stroke-width="1.4"/>
    <g stroke="{t['body']}" stroke-width="1.5" stroke-linecap="round">
      <line class="anim bar" style="animation-delay:-0.37s" x1="268" y1="40" x2="268" y2="44"/>
      <line class="anim bar" style="animation-delay:-0.74s" x1="274" y1="37.5" x2="274" y2="46.5"/>
      <line class="anim bar" style="animation-delay:-1.11s" x1="280" y1="36" x2="280" y2="48"/>
      <line class="anim bar" style="animation-delay:-1.48s" x1="286" y1="39" x2="286" y2="45"/>
      <line class="anim bar" style="animation-delay:-0.05s" x1="292" y1="36.5" x2="292" y2="47.5"/>
      <line class="anim bar" style="animation-delay:-0.42s" x1="298" y1="38" x2="298" y2="46"/>
      <line class="anim bar" style="animation-delay:-0.79s" x1="304" y1="39.5" x2="304" y2="44.5"/>
      <line class="anim bar" style="animation-delay:-1.16s" x1="310" y1="37.5" x2="310" y2="46.5"/>
      <line class="anim bar" style="animation-delay:-1.53s" x1="316" y1="40" x2="316" y2="44"/>
    </g>
    <!-- Output 3: Chat bubble -->
    <path d="M 260 55 H 322 A 4 4 0 0 1 326 59 V 68 A 4 4 0 0 1 322 72 H 271 L 264 76.5 L 265 72 H 260 A 4 4 0 0 1 256 68 V 59 A 4 4 0 0 1 260 55 Z" fill="{t['surface']}" stroke="{t['muted']}" stroke-width="1.4" stroke-linejoin="round"/>
    <line class="anim write" x1="265" y1="61.2" x2="312" y2="61.2" stroke="{t['body']}" stroke-width="1.3" stroke-linecap="round"/>
    <line class="anim write" x1="265" y1="66" x2="296" y2="66" stroke="{t['muted']}" stroke-width="1.3" stroke-linecap="round"/>
    <path class="anim flow" style="animation:flow 3s linear 0s infinite" pathLength="100" d="M120 42H176C206 42 214 18 248 18" stroke="{t['accent']}"/>
    <path class="anim flow" style="animation:flow 3s linear -2s infinite" pathLength="100" d="M120 42H176H248" stroke="{t['accent']}"/>
    <path class="anim flow" style="animation:flow 3s linear -1s infinite" pathLength="100" d="M120 42H176C206 42 214 64 248 64" stroke="{t['accent']}"/>"""
    return css, svg


def ill_agent_sql(t: dict) -> tuple[str, str]:
    css = """
    .flow { fill: none; stroke-width: 2.4; stroke-linecap: round; stroke-dasharray: 12 108; stroke-dashoffset: 12; }
    @keyframes flow { to { stroke-dashoffset: -108; } }
    .agent { animation: agent 4s linear infinite; }
    @keyframes agent { 0%, 30%, 100% { stroke: STROKE; } 10%, 20% { stroke: ACCENT; stroke-width: 2.2; } }
    .row { animation: row 4s linear infinite; }
    @keyframes row { 0%, 4% { opacity: 1; } 8%, 60% { opacity: 0; } 70%, 100% { opacity: 1; } }"""
    svg = f"""
    <!-- Verification feedback loop between agent 3 and agent 2 -->
    <path d="M 244 29 C 244 15, 200 15, 200 29" fill="none" stroke="{t['muted']}" stroke-opacity="0.55" stroke-width="1.2" stroke-dasharray="3 3"/>
    <polyline points="197.5,25.5 200,29 203,26" fill="none" stroke="{t['muted']}" stroke-opacity="0.55" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
    <!-- Main pipeline rail -->
    <line x1="116" y1="43" x2="280" y2="43" stroke="{t['muted']}" stroke-width="1.4"/>
    <polyline points="274.5,39.5 280,43 274.5,46.5" fill="none" stroke="{t['muted']}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>
    <path class="anim flow" style="animation:flow 4s linear 0s infinite" pathLength="100" d="M116 43H280" stroke="{t['accent']}"/>
    <!-- Left: plain-language question pill -->
    <rect x="52" y="29" width="64" height="28" rx="14" fill="{t['surface']}" stroke="{t['body']}" stroke-width="1.5"/>
    <!-- Minimal question mark path -->
    <path d="M 65 39.5 C 65 37.2, 69.5 37.2, 69.5 39.8 C 69.5 41.5, 67.3 42.2, 67.3 44" fill="none" stroke="{t['body']}" stroke-width="1.4" stroke-linecap="round"/>
    <circle cx="67.3" cy="47.2" r="0.9" fill="{t['body']}"/>
    <line x1="76" y1="40.5" x2="104" y2="40.5" stroke="{t['muted']}" stroke-width="1.4" stroke-linecap="round"/>
    <line x1="76" y1="46" x2="96" y2="46" stroke="{t['muted']}" stroke-width="1.4" stroke-linecap="round"/>
    <!-- Agent node 1: parse/plan -->
    <rect class="anim agent" style="animation-delay:-3.6s" x="142" y="30" width="26" height="26" rx="6" fill="{t['surface']}" stroke="{t['muted']}" stroke-width="1.4"/>
    <circle cx="151" cy="40" r="1.6" fill="{t['body']}"/>
    <line x1="155" y1="40" x2="162" y2="40" stroke="{t['muted']}" stroke-width="1.3" stroke-linecap="round"/>
    <circle cx="151" cy="46" r="1.6" fill="{t['muted']}"/>
    <line x1="155" y1="46" x2="160" y2="46" stroke="{t['muted']}" stroke-width="1.3" stroke-linecap="round"/>
    <!-- Agent node 2: write SQL -->
    <rect class="anim agent" style="animation-delay:-2.7s" x="187" y="30" width="26" height="26" rx="6" fill="{t['surface']}" stroke="{t['muted']}" stroke-width="1.4"/>
    <polyline points="196.5,39.5 193,43 196.5,46.5" fill="none" stroke="{t['body']}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>
    <polyline points="203.5,39.5 207,43 203.5,46.5" fill="none" stroke="{t['body']}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>
    <!-- Agent node 3: check/verify -->
    <rect class="anim agent" style="animation-delay:-1.9s" x="231" y="30" width="26" height="26" rx="6" fill="{t['surface']}" stroke="{t['body']}" stroke-width="1.4"/>
    <polyline points="239,43.5 242.5,47 249.5,39.5" fill="none" stroke="{t['body']}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
    <!-- Right: SQL result table -->
    <rect x="284" y="19" width="74" height="48" rx="5" fill="{t['surface']}" stroke="{t['body']}" stroke-width="1.5"/>
    <path d="M 284.75 24 A 4.25 4.25 0 0 1 289 19.75 H 353 A 4.25 4.25 0 0 1 357.25 24 V 32 H 284.75 Z" fill="{t['inset']}"/>
    <line x1="284" y1="32" x2="358" y2="32" stroke="{t['muted']}" stroke-width="1.2"/>
    <line x1="284" y1="43.5" x2="358" y2="43.5" stroke="{t['border_strong']}" stroke-width="1"/>
    <line x1="284" y1="55" x2="358" y2="55" stroke="{t['border_strong']}" stroke-width="1"/>
    <line x1="309" y1="19.5" x2="309" y2="66.5" stroke="{t['border_strong']}" stroke-width="1"/>
    <line x1="334" y1="19.5" x2="334" y2="66.5" stroke="{t['border_strong']}" stroke-width="1"/>
    <g stroke="{t['body']}" stroke-width="1.4" stroke-linecap="round">
      <line x1="291" y1="26" x2="300" y2="26"/>
      <line x1="315" y1="26" x2="325" y2="26"/>
      <line x1="340" y1="26" x2="349" y2="26"/>
    </g>
    <g stroke="{t['muted']}" stroke-width="1.3" stroke-linecap="round">
      <line class="anim row" style="animation-delay:-4.00s" x1="291" y1="37.8" x2="302" y2="37.8"/>
      <line class="anim row" style="animation-delay:-4.00s" x1="315" y1="37.8" x2="327" y2="37.8"/>
      <line class="anim row" style="animation-delay:-4.00s" x1="340" y1="37.8" x2="350" y2="37.8"/>
      <line class="anim row" style="animation-delay:-3.65s" x1="291" y1="49.2" x2="300" y2="49.2"/>
      <line class="anim row" style="animation-delay:-3.65s" x1="315" y1="49.2" x2="325" y2="49.2"/>
      <line class="anim row" style="animation-delay:-3.65s" x1="340" y1="49.2" x2="351" y2="49.2"/>
      <line class="anim row" style="animation-delay:-3.30s" x1="291" y1="60.8" x2="303" y2="60.8"/>
      <line class="anim row" style="animation-delay:-3.30s" x1="315" y1="60.8" x2="323" y2="60.8"/>
      <line class="anim row" style="animation-delay:-3.30s" x1="340" y1="60.8" x2="349" y2="60.8"/>
    </g>"""
    return css, svg


def ill_graphrag(t: dict) -> tuple[str, str]:
    css = """
    .flow { fill: none; stroke-width: 2.4; stroke-linecap: round; stroke-dasharray: 12 108; stroke-dashoffset: 12; }
    @keyframes flow { to { stroke-dashoffset: -108; } }
    .hop { transform-box: fill-box; transform-origin: center; animation: hop 3.2s ease-in-out infinite; }
    @keyframes hop { 0%, 30%, 100% { transform: scale(1); } 12% { transform: scale(1.45); } }
    .twinkle { animation: twinkle 3.2s ease-in-out infinite; }
    @keyframes twinkle { 50% { opacity: 0.25; } }"""
    svg = f"""
    <!-- Background knowledge graph edges -->
    <g stroke="{t['border_strong']}" stroke-width="1.2">
      <line x1="84" y1="48" x2="112" y2="19"/>
      <line x1="112" y1="19" x2="158" y2="22"/>
      <line x1="84" y1="48" x2="132" y2="66"/>
      <line x1="132" y1="66" x2="158" y2="22"/>
      <line x1="132" y1="66" x2="196" y2="67"/>
      <line x1="196" y1="67" x2="242" y2="56"/>
      <line x1="158" y1="22" x2="228" y2="18"/>
      <line x1="228" y1="18" x2="242" y2="56"/>
      <line x1="228" y1="18" x2="288" y2="17"/>
      <line x1="288" y1="17" x2="324" y2="28"/>
      <line x1="242" y1="56" x2="296" y2="66"/>
      <line x1="296" y1="66" x2="324" y2="28"/>
    </g>
    <!-- Highlighted retrieval path -->
    <polyline points="84,48 158,22 242,56 324,28" fill="none" stroke="{t['accent']}" stroke-opacity="0.45" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
    <path class="anim flow" style="animation:flow 3.2s linear 0s infinite" pathLength="100" d="M84 48L158 22L242 56L324 28" stroke="{t['accent']}"/>
    <!-- Unhighlighted graph nodes -->
    <g fill="{t['surface']}" stroke="{t['muted']}" stroke-width="1.3">
      <circle class="anim twinkle" style="animation-delay:-0.0s" cx="112" cy="19" r="4.5"/>
      <circle class="anim twinkle" style="animation-delay:-0.5s" cx="132" cy="66" r="4.5"/>
      <circle class="anim twinkle" style="animation-delay:-1.0s" cx="196" cy="67" r="4.5"/>
      <circle class="anim twinkle" style="animation-delay:-1.5s" cx="228" cy="18" r="5"/>
      <circle class="anim twinkle" style="animation-delay:-2.0s" cx="288" cy="17" r="4.5"/>
      <circle class="anim twinkle" style="animation-delay:-2.5s" cx="296" cy="66" r="4.5"/>
    </g>
    <!-- Highlighted path nodes -->
    <g fill="{t['surface']}" stroke="{t['accent']}" stroke-width="1.6">
      <circle class="anim hop" style="animation-delay:-3.20s" cx="84" cy="48" r="6.5"/>
      <circle class="anim hop" style="animation-delay:-2.25s" cx="158" cy="22" r="5.8"/>
      <circle class="anim hop" style="animation-delay:-1.30s" cx="242" cy="56" r="5.8"/>
      <circle class="anim hop" style="animation-delay:-0.35s" cx="324" cy="28" r="6.5"/>
    </g>
    <circle cx="84" cy="48" r="2.2" fill="{t['accent']}"/>
    <circle cx="324" cy="28" r="2.2" fill="{t['accent']}"/>
"""
    return css, svg


def ill_microbooks(t: dict) -> tuple[str, str]:
    css = """
    .flow { fill: none; stroke-width: 2.4; stroke-linecap: round; stroke-dasharray: 12 108; stroke-dashoffset: 12; }
    @keyframes flow { to { stroke-dashoffset: -108; } }
    .msg { animation: msg 5s linear infinite; }
    @keyframes msg { from { transform: translateX(-28px); } to { transform: translateX(252px); } }
    .svc { animation: svc 5s linear infinite; }
    @keyframes svc { 0%, 16%, 100% { stroke: STROKE; } 4%, 10% { stroke: ACCENT; stroke-width: 2.2; } }"""
    svg = f"""
    <!-- Connectors from top services to event log -->
    <g stroke="{t['muted']}" stroke-width="1.2" stroke-linecap="round">
      <line x1="115" y1="24" x2="115" y2="34"/>
      <line x1="195" y1="24" x2="195" y2="34"/>
      <line x1="275" y1="24" x2="275" y2="34"/>
      <!-- Connectors from event log to bottom services -->
      <line x1="135" y1="52" x2="135" y2="62"/>
      <line x1="215" y1="52" x2="215" y2="62"/>
      <line x1="295" y1="52" x2="295" y2="62"/>
    </g>
    <!-- Top services (producers) -->
    <g fill="{t['surface']}" stroke="{t['muted']}" stroke-width="1.4">
      <rect class="anim svc" style="animation-delay:-5.00s" x="92" y="10" width="46" height="14" rx="3.5"/>
      <rect class="anim svc" style="animation-delay:-3.50s" x="172" y="10" width="46" height="14" rx="3.5"/>
      <rect class="anim svc" style="animation-delay:-2.00s" x="252" y="10" width="46" height="14" rx="3.5"/>
    </g>
    <g stroke="{t['body']}" stroke-width="1.3" stroke-linecap="round">
      <line x1="100" y1="17" x2="122" y2="17"/>
      <line x1="180" y1="17" x2="202" y2="17"/>
      <line x1="260" y1="17" x2="282" y2="17"/>
    </g>
    <!-- Bottom services (consumers) -->
    <g fill="{t['surface']}" stroke="{t['muted']}" stroke-width="1.4">
      <rect class="anim svc" style="animation-delay:-4.25s" x="112" y="62" width="46" height="14" rx="3.5"/>
      <rect class="anim svc" style="animation-delay:-2.75s" x="192" y="62" width="46" height="14" rx="3.5"/>
      <rect class="anim svc" style="animation-delay:-1.25s" x="272" y="62" width="46" height="14" rx="3.5"/>
    </g>
    <g stroke="{t['body']}" stroke-width="1.3" stroke-linecap="round">
      <line x1="120" y1="69" x2="142" y2="69"/>
      <line x1="200" y1="69" x2="222" y2="69"/>
      <line x1="280" y1="69" x2="302" y2="69"/>
    </g>
    <!-- Central event log track (9 equal 28px partitions: x=79..331) -->
    <rect x="79" y="34" width="252" height="18" rx="4" fill="{t['surface']}" stroke="{t['body']}" stroke-width="1.4"/>
    <!-- Log partition dividers -->
    <g stroke="{t['border_strong']}" stroke-width="1">
      <line x1="107" y1="34.5" x2="107" y2="51.5"/>
      <line x1="135" y1="34.5" x2="135" y2="51.5"/>
      <line x1="163" y1="34.5" x2="163" y2="51.5"/>
      <line x1="191" y1="34.5" x2="191" y2="51.5"/>
      <line x1="219" y1="34.5" x2="219" y2="51.5"/>
      <line x1="247" y1="34.5" x2="247" y2="51.5"/>
      <line x1="275" y1="34.5" x2="275" y2="51.5"/>
      <line x1="303" y1="34.5" x2="303" y2="51.5"/>
    </g>
    <!-- Messages stream through the log -->
    <svg x="80" y="35" width="250" height="16" viewBox="80 35 250 16">
      <rect class="anim msg" style="animation-delay:0s" x="84" y="38" width="18" height="10" rx="2" fill="{t['accent']}"/>
      <rect class="anim msg" style="animation-delay:-1.25s" x="84" y="38" width="18" height="10" rx="2" fill="{t['border_strong']}"/>
      <rect class="anim msg" style="animation-delay:-2.5s" x="84" y="38" width="18" height="10" rx="2" fill="{t['accent']}"/>
      <rect class="anim msg" style="animation-delay:-3.75s" x="84" y="38" width="18" height="10" rx="2" fill="{t['border_strong']}"/>
    </svg>"""
    return css, svg


def ill_uav_detection(t: dict) -> tuple[str, str]:
    css = """
    .follow { animation: follow 8s ease-in-out infinite; }
    @keyframes follow { 0%, 100% { transform: translateX(-70px); } 50% { transform: translateX(70px); } }
    .rotor { transform-box: fill-box; transform-origin: center; animation: rotor 0.18s linear infinite alternate; }
    @keyframes rotor { from { transform: scaleX(1); } to { transform: scaleX(0.25); } }
    .step-a, .step-b { transform-box: fill-box; transform-origin: top; animation: step 0.45s ease-in-out infinite alternate; }
    .step-b { animation-direction: alternate-reverse; }
    @keyframes step { from { transform: rotate(-22deg); } to { transform: rotate(22deg); } }
    .uav-lock { animation: uav-breathe 1.6s ease-in-out infinite; }
    @keyframes uav-breathe { 50% { transform: scale(1.12); } }"""
    svg = f"""
    <!-- Subtle ground / flood surface ticks -->
    <line x1="78" y1="73" x2="112" y2="73" stroke="{t['border_strong']}" stroke-width="1.2" stroke-linecap="round"/>
    <line x1="120" y1="73" x2="136" y2="73" stroke="{t['border_strong']}" stroke-width="1.2" stroke-linecap="round"/>
    <line x1="274" y1="73" x2="290" y2="73" stroke="{t['border_strong']}" stroke-width="1.2" stroke-linecap="round"/>
    <line x1="298" y1="73" x2="332" y2="73" stroke="{t['border_strong']}" stroke-width="1.2" stroke-linecap="round"/>
    <g class="anim follow">
    <!-- Camera view cone -->
    <line x1="205" y1="22" x2="128" y2="73" stroke="{t['muted']}" stroke-opacity="0.55" stroke-width="1.2" stroke-dasharray="3 3"/>
    <line x1="205" y1="22" x2="282" y2="73" stroke="{t['muted']}" stroke-opacity="0.55" stroke-width="1.2" stroke-dasharray="3 3"/>
    <!-- Drone above -->
    <line x1="172" y1="16" x2="238" y2="16" stroke="{t['body']}" stroke-width="1.5" stroke-linecap="round"/>
    <line x1="176" y1="16" x2="176" y2="11.5" stroke="{t['muted']}" stroke-width="1.3"/>
    <line x1="234" y1="16" x2="234" y2="11.5" stroke="{t['muted']}" stroke-width="1.3"/>
    <line class="anim rotor" x1="164" y1="11" x2="188" y2="11" stroke="{t['body']}" stroke-width="1.6" stroke-linecap="round"/>
    <line class="anim rotor" x1="222" y1="11" x2="246" y2="11" stroke="{t['body']}" stroke-width="1.6" stroke-linecap="round"/>
    <rect x="194" y="13" width="22" height="7" rx="3" fill="{t['surface']}" stroke="{t['body']}" stroke-width="1.5"/>
    <circle cx="205" cy="22" r="2.2" fill="{t['body']}"/>
    <!-- Person silhouette -->
    <circle cx="205" cy="48.5" r="3.8" fill="{t['surface']}" stroke="{t['body']}" stroke-width="1.5"/>
    <path d="M 197.5 60.5 C 198 55.2, 200.8 54, 205 54 C 209.2 54, 212 55.2, 212.5 60.5" fill="none" stroke="{t['body']}" stroke-width="1.5" stroke-linecap="round"/>
    <line class="anim step-a" x1="202.5" y1="59.5" x2="201.5" y2="68" stroke="{t['body']}" stroke-width="1.5" stroke-linecap="round"/>
    <line class="anim step-b" x1="207.5" y1="59.5" x2="208.5" y2="68" stroke="{t['body']}" stroke-width="1.5" stroke-linecap="round"/>
    <!-- Orange detection brackets -->
    <g transform="translate(205, 56)">
      <g class="anim uav-lock" fill="none" stroke="{t['accent']}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
        <polyline points="-19,-10 -19,-17 -12,-17"/>
        <polyline points="12,-17 19,-17 19,-10"/>
        <polyline points="-19,10 -19,17 -12,17"/>
        <polyline points="12,17 19,17 19,10"/>
      </g>
    </g>
    </g>"""
    return css, svg


def ill_foodfast(t: dict) -> tuple[str, str]:
    css = """
    .ff-drone { animation: ff-fly 5s linear infinite; }
    @keyframes ff-fly {
      0%   { transform: translate(-83px, 15px); opacity: 0; }
      6%   { transform: translate(-73px, 11.6px); opacity: 1; }
      25%  { transform: translate(-41px, 3.7px); }
      50%  { transform: translate(0px, 0px); }
      75%  { transform: translate(41px, 3.7px); }
      90%  { transform: translate(73px, 11.6px); opacity: 1; }
      95%, 100% { transform: translate(83px, 15px); opacity: 0; }
    }
    .rotor { transform-box: fill-box; transform-origin: center; animation: rotor 0.18s linear infinite alternate; }
    @keyframes rotor { from { transform: scaleX(1); } to { transform: scaleX(0.25); } }
    .route { animation: route 0.8s linear infinite; }
    @keyframes route { to { stroke-dashoffset: -8; } }
    .lit { animation: lit 5s linear infinite; }
    @keyframes lit { 0%, 12% { fill: ACCENT; } 20%, 88% { fill: transparent; } 94%, 100% { fill: ACCENT; } }"""
    svg = f"""
    <!-- Ground line -->
    <line x1="64" y1="70" x2="346" y2="70" stroke="{t['border_strong']}" stroke-width="1.2" stroke-linecap="round"/>
    <!-- Delivery route arc -->
    <path class="anim route" d="M 122 44 Q 205 14 288 44" fill="none" stroke="{t['muted']}" stroke-width="1.3" stroke-dasharray="4 4" stroke-linecap="round"/>
    <circle cx="122" cy="44" r="2.2" fill="{t['muted']}"/>
    <circle cx="288" cy="44" r="2.2" fill="{t['muted']}"/>
    <!-- Left: Restaurant storefront -->
    <rect x="78" y="42" width="40" height="28" fill="{t['surface']}" stroke="{t['body']}" stroke-width="1.5" stroke-linejoin="round"/>
    <path d="M 75 42 L 80 33 H 116 L 121 42 Z" fill="{t['surface']}" stroke="{t['body']}" stroke-width="1.5" stroke-linejoin="round"/>
    <line x1="89" y1="33.5" x2="87" y2="41.5" stroke="{t['muted']}" stroke-width="1.2"/>
    <line x1="98" y1="33.5" x2="98" y2="41.5" stroke="{t['muted']}" stroke-width="1.2"/>
    <line x1="107" y1="33.5" x2="109" y2="41.5" stroke="{t['muted']}" stroke-width="1.2"/>
    <rect x="84" y="49" width="12" height="9" rx="1" fill="none" stroke="{t['muted']}" stroke-width="1.2"/>
    <path d="M 102 70 V 54 H 112 V 70" fill="none" stroke="{t['muted']}" stroke-width="1.2" stroke-linejoin="round"/>
    <!-- Right: Customer house -->
    <rect x="294" y="45" width="36" height="25" fill="{t['surface']}" stroke="{t['body']}" stroke-width="1.5" stroke-linejoin="round"/>
    <polyline points="289,46 312,30 335,46" fill="{t['surface']}" stroke="{t['body']}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
    <rect class="anim lit" x="300" y="51" width="8" height="7" rx="1" fill="none" stroke="{t['muted']}" stroke-width="1.2"/>
    <path d="M 314 70 V 55 H 323 V 70" fill="none" stroke="{t['muted']}" stroke-width="1.2" stroke-linejoin="round"/>
    <!-- One orange moving delivery drone carrying parcel -->
    <g transform="translate(205, 22.5)">
      <g class="anim ff-drone">
        <line class="anim rotor" x1="-14" y1="-6.5" x2="-5" y2="-6.5" stroke="{t['accent']}" stroke-width="1.6" stroke-linecap="round"/>
        <line class="anim rotor" x1="5" y1="-6.5" x2="14" y2="-6.5" stroke="{t['accent']}" stroke-width="1.6" stroke-linecap="round"/>
        <line x1="-9.5" y1="-6" x2="-9.5" y2="-3" stroke="{t['accent']}" stroke-width="1.3"/>
        <line x1="9.5" y1="-6" x2="9.5" y2="-3" stroke="{t['accent']}" stroke-width="1.3"/>
        <line x1="-11" y1="-3" x2="11" y2="-3" stroke="{t['accent']}" stroke-width="1.6" stroke-linecap="round"/>
        <line x1="0" y1="-3" x2="0" y2="0.5" stroke="{t['accent']}" stroke-width="1.3"/>
        <rect x="-4.5" y="0.5" width="9" height="6.5" rx="1.2" fill="{t['accent']}"/>
      </g>
    </g>"""
    return css, svg


ILLUSTRATIONS = {
    "ai_for_education": ill_ai_for_education,
    "agent_sql": ill_agent_sql,
    "graphrag": ill_graphrag,
    "microbooks": ill_microbooks,
    "uav_detection": ill_uav_detection,
    "foodfast": ill_foodfast,
}


def render_card(card: dict, theme_name: str) -> str:
    t = THEMES[theme_name]
    clip_id = f"clip-{card['slug']}-{theme_name}"
    anim_css, ill_svg = ILLUSTRATIONS[card["illustration"]](t)
    anim_css = anim_css.replace("ACCENT", t["accent"]).replace("STROKE", t["muted"])

    desc_lines = []
    start_y = 136.0
    line_step = 19.5
    for idx, line in enumerate(card["description"]):
        y = start_y + idx * line_step
        desc_lines.append(
            f'  <text class="desc" x="20" y="{y:g}">{escape(line)}</text>'
        )
    desc_block = "\n".join(desc_lines)

    title_xml = escape(card["title"])
    desc_xml = escape(card["alt"])
    stack_xml = escape(card["stack"])

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="-5 -5 {WIDTH + 10} {HEIGHT + 10}" width="{WIDTH + 10}" height="{HEIGHT + 10}" role="img" aria-labelledby="title-{card['slug']}-{theme_name} desc-{card['slug']}-{theme_name}">
  <title id="title-{card['slug']}-{theme_name}">{title_xml}</title>
  <desc id="desc-{card['slug']}-{theme_name}">{desc_xml}</desc>
  <defs>
    <clipPath id="{clip_id}">
      <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="13"/>
    </clipPath>
  </defs>
  <style>
    .title {{
      font-family: {SANS_FONT};
      font-size: 21px;
      font-weight: 600;
      letter-spacing: -0.02em;
      fill: {t['text']};
    }}
    .desc {{
      font-family: {SANS_FONT};
      font-size: 14.5px;
      font-weight: 400;
      fill: {t['body']};
    }}
    .stack {{
      font-family: {MONO_FONT};
      font-size: 12.5px;
      font-weight: 400;
      fill: {t['muted']};
    }}{anim_css}
    @media (prefers-reduced-motion: reduce) {{
      .anim {{ animation: none !important; }}
    }}
  </style>
  <!-- Card background -->
  <rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{HEIGHT - 1}" rx="13.5" fill="{t['surface']}"/>
  <!-- Top illustration band -->
  <g clip-path="url(#{clip_id})">
    <rect x="1" y="1" width="{WIDTH - 2}" height="{BAND_Y - 1}" fill="{t['inset']}"/>{ill_svg}
  </g>
  <line x1="1" y1="{BAND_Y}" x2="{WIDTH - 1}" y2="{BAND_Y}" stroke="{t['border']}" stroke-width="1"/>
  <!-- Outer 1px border -->
  <rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{HEIGHT - 1}" rx="13.5" fill="none" stroke="{t['border']}" stroke-width="1"/>
  <!-- Card copy -->
  <text class="title" x="20" y="113">{title_xml}</text>
{desc_block}
  <text class="stack" x="20" y="202">{stack_xml}</text>
</svg>
"""


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    assets_dir = repo_root / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    for card in CARDS:
        for theme_name in ("dark", "light"):
            out_path = assets_dir / f"card-{card['slug']}-{theme_name}.svg"
            out_path.write_text(render_card(card, theme_name), encoding="utf-8")


if __name__ == "__main__":
    main()
