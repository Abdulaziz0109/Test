"""
SmartDMTT v4 — To'liq diagnostika skripti
Ishga tushirish: loyiha root papkasidan
  python diagnose.py

Tekshiradigan narsalar:
  1. Backend — routerlar, importlar
  2. Bot — handler filterlari vs menus.py tugmalari
  3. Frontend — tab importlari vs TabContent switch
  4. DB — jadvallar, admin user, ma'lumotlar
  5. .env — kerakli kalitlar
"""

import os, sys, re, sqlite3, json
from pathlib import Path

ROOT   = Path(__file__).parent
BACK   = ROOT / "backend"
FRONT  = ROOT / "frontend" / "src"
BOT    = BACK / "app" / "bot"
API    = BACK / "app" / "api"
DB     = BACK / "data" / "database.sqlite"
ENV    = ROOT / ".env"

OK  = "  ✅"
ERR = "  ❌"
WRN = "  ⚠️ "
INF = "  ℹ️ "

errors   = []
warnings = []

def ok(msg):  print(f"{OK} {msg}")
def err(msg): print(f"{ERR} {msg}"); errors.append(msg)
def wrn(msg): print(f"{WRN} {msg}"); warnings.append(msg)
def inf(msg): print(f"{INF} {msg}")
def hdr(msg): print(f"\n{'='*55}\n  {msg}\n{'='*55}")

# ─────────────────────────────────────────────────────────
# 1. FAYL TUZILMASI
# ─────────────────────────────────────────────────────────
hdr("1. FAYL TUZILMASI")

must_exist = [
    BACK / "app" / "api" / "main.py",
    BACK / "app" / "api" / "deps.py",
    BACK / "app" / "api" / "routers" / "__init__.py",
    BACK / "app" / "api" / "routers" / "auth.py",
    BACK / "app" / "api" / "routers" / "analytics.py",
    BACK / "app" / "api" / "routers" / "users_router.py",
    BACK / "app" / "api" / "routers" / "attendance_api.py",
    BACK / "app" / "api" / "routers" / "children_api.py",
    BACK / "app" / "api" / "routers" / "clubs_api.py",
    BACK / "app" / "api" / "routers" / "payments_api.py",
    BACK / "app" / "bot" / "main.py",
    BACK / "app" / "bot" / "handlers" / "menus.py",
    BACK / "app" / "bot" / "handlers" / "start.py",
    BACK / "app" / "bot" / "handlers" / "parent.py",
    BACK / "app" / "bot" / "handlers" / "teacher.py",
    BACK / "app" / "bot" / "handlers" / "director.py",
    BACK / "app" / "bot" / "handlers" / "iqtisodchi.py",
    BACK / "app" / "bot" / "handlers" / "boshliq.py",
    BACK / "app" / "models" / "__init__.py",
    BACK / "app" / "services" / "token_service.py",
    BACK / "app" / "core" / "config.py",
    FRONT / "context" / "AppContext.jsx",
    FRONT / "screens" / "MainApp.jsx",
    FRONT / "screens" / "LoginPage.jsx",
    FRONT / "hooks" / "useTranslation.js",
]

for f in must_exist:
    if f.exists():
        ok(f.name)
    else:
        err(f"YO'Q: {f.relative_to(ROOT)}")

# Noto'g'ri nom bilan saqlanganlar
wrong_name = BACK / "app" / "api" / "routers" / "routers__init__.py"
if wrong_name.exists():
    wrn(f"Noto'g'ri nom: routers__init__.py → __init__.py deb o'zgartiring")

# ─────────────────────────────────────────────────────────
# 2. BACKEND — MAIN.PY ROUTERLARI
# ─────────────────────────────────────────────────────────
hdr("2. BACKEND — MAIN.PY ROUTERLARI")

main_py = API / "main.py"
if main_py.exists():
    main_content = main_py.read_text(encoding="utf-8")

    required_routers = [
        ("auth",            "/api/auth"),
        ("admin",           "admin"),
        ("children",        "/api"),
        ("clubs",           "/api"),
        ("payments",        "/api"),
        ("analytics",       "/api"),
        ("users_router",    "/api/users"),
        ("attendance_api",  "/api/attendance"),
        ("children_api",    "/api/children"),
        ("clubs_api",       "/api/clubs"),
        ("payments_api",    "/api/payments"),
        ("kindergartens",   "/api"),
        ("complaints",      "/api"),
        ("observations",    "/api"),
        ("knowledge_base",  "/api"),
        ("reports",         "reports"),
        ("qr",              "qr"),
    ]

    for router_name, prefix in required_routers:
        if f"import {router_name}" in main_content or f"{router_name}," in main_content:
            if f"include_router({router_name}" in main_content:
                ok(f"{router_name} → registered")
            else:
                err(f"{router_name} imported lekin include_router YO'Q")
        else:
            err(f"{router_name} — import ham, include_router ham YO'Q")

# ─────────────────────────────────────────────────────────
# 3. BOT — MENUS vs HANDLER FILTERLARI
# ─────────────────────────────────────────────────────────
hdr("3. BOT — MENUS vs HANDLER FILTERLARI")

menus_file = BOT / "handlers" / "menus.py"
if menus_file.exists():
    menus_txt = menus_file.read_text(encoding="utf-8")
    # Barcha tugma matnlarini ol
    menu_buttons = set(re.findall(r'KeyboardButton\(text=["\']([^"\']+)["\']\)', menus_txt))
    inf(f"menus.py da {len(menu_buttons)} ta tugma")

    # Barcha handler filtrlarini ol
    handler_files = list((BOT / "handlers").glob("*.py"))
    all_filters = {}  # text → fayl

    for hf in handler_files:
        if hf.name in ("menus.py", "__init__.py"):
            continue
        txt = hf.read_text(encoding="utf-8")
        found = re.findall(r'F\.text\s*==\s*["\']([^"\']+)["\']', txt)
        for f_txt in found:
            all_filters[f_txt] = hf.name

    inf(f"Handlerlarda {len(all_filters)} ta F.text filter")

    # menus tugmasi → handler yo'q
    no_handler = []
    for btn in sorted(menu_buttons):
        if btn not in all_filters:
            no_handler.append(btn)

    if no_handler:
        for btn in no_handler:
            err(f"Handler YO'Q: '{btn}'  ← menus.py da bor, handler da yo'q")
    else:
        ok("Barcha menu tugmalarida handler bor")

    # handler filter → menus tugmasi yo'q (eskirgan filterlar)
    no_menu = []
    for f_txt, fname in sorted(all_filters.items()):
        if f_txt not in menu_buttons:
            no_menu.append((f_txt, fname))

    if no_menu:
        for f_txt, fname in no_menu:
            wrn(f"Eskirgan filter ({fname}): '{f_txt}'  ← handlerda bor, menyuda yo'q")

# ─────────────────────────────────────────────────────────
# 4. BOT — MAIN.PY HANDLERLAR RO'YXATI
# ─────────────────────────────────────────────────────────
hdr("4. BOT — MAIN.PY HANDLER RO'YXATI")

bot_main = BOT / "main.py"
if bot_main.exists():
    bot_txt = bot_main.read_text(encoding="utf-8")
    handler_modules = re.findall(r'"app\.bot\.handlers\.(\w+)"', bot_txt)

    for mod in handler_modules:
        hfile = BOT / "handlers" / f"{mod}.py"
        if hfile.exists():
            # router export bormi?
            htxt = hfile.read_text(encoding="utf-8")
            if "router = Router()" in htxt or "router=Router()" in htxt:
                ok(f"{mod}.py → router ✓")
            else:
                err(f"{mod}.py — router = Router() YO'Q!")
        else:
            err(f"{mod}.py — FAYL YO'Q!")

# ─────────────────────────────────────────────────────────
# 5. FRONTEND — MAINAPP TABLAR
# ─────────────────────────────────────────────────────────
hdr("5. FRONTEND — MAINAPP TABLAR")

main_app = FRONT / "screens" / "MainApp.jsx"
if main_app.exists():
    ma_txt = main_app.read_text(encoding="utf-8")

    # Import qilingan tab komponentlar
    imports = re.findall(r"import\s+(\w+Tab)\s+from", ma_txt)

    # TabContent switch case lar
    cases = re.findall(r"case\s+'(\w+)'\s*:", ma_txt)

    # NAV_BY_ROLE dagi tab id lar
    nav_ids = set(re.findall(r"id:\s*'(\w+)'", ma_txt))

    inf(f"Import: {imports}")
    inf(f"Switch case: {cases}")
    inf(f"Nav IDs: {nav_ids}")

    # Import qilingan lekin switch da yo'q
    tab_map = {
        "HomeTab": "home", "TeacherTab": "teacher", "AdminTab": "admin",
        "ChildrenTab": "children", "ClubsTab": "clubs", "PaymentTab": "payment",
        "MainMapTab": "map", "ProfileTab": "profile", "BoshliqTab": "boshliq",
        "IqtisodchiTab": "iqtisodchi",
    }
    for comp, tab_id in tab_map.items():
        if comp in imports:
            if tab_id in cases:
                ok(f"{comp} → case '{tab_id}' ✓")
            else:
                err(f"{comp} import qilingan lekin case '{tab_id}' YO'Q TabContent da")
        else:
            wrn(f"{comp} import qilinmagan")

    # role parsing
    if "split(',')" in ma_txt or "split(\",\")" in ma_txt:
        ok("role multi-value parsing bor")
    else:
        err("role = user?.role — ko'p rollu user uchun parsing YO'Q")

    # BoshliqTab, IqtisodchiTab NAV_BY_ROLE da
    for role_key in ["boshliq", "iqtisodchi", "admin", "director", "teacher", "parent"]:
        if role_key in ma_txt:
            ok(f"NAV_BY_ROLE['{role_key}'] ✓")
        else:
            err(f"NAV_BY_ROLE['{role_key}'] YO'Q")

# ─────────────────────────────────────────────────────────
# 6. APPCONTEXT.JSX
# ─────────────────────────────────────────────────────────
hdr("6. APPCONTEXT.JSX")

ctx = FRONT / "context" / "AppContext.jsx"
if ctx.exists():
    ctx_txt = ctx.read_text(encoding="utf-8")
    checks = {
        "phase":     "phase holati",
        "login":     "login() funksiyasi",
        "logout":    "logout() funksiyasi",
        "setLang":   "setLang() funksiyasi",
        "tr":        "tr() tarjima funksiyasi",
        "LANGUAGES": "LANGUAGES ro'yxati",
        "splash":    "splash phase",
        "telegram-login": "Telegram auto-login",
        "/api/auth/me":   "token validation",
    }
    for key, desc in checks.items():
        if key in ctx_txt:
            ok(desc)
        else:
            err(f"YO'Q: {desc} ({key})")

# ─────────────────────────────────────────────────────────
# 7. DATABASE
# ─────────────────────────────────────────────────────────
hdr("7. DATABASE")

if DB.exists():
    db = sqlite3.connect(str(DB))

    # Jadvallar
    tables = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
    required_tables = ["users","children","clubs","kindergartens","enrollments",
                       "payments","attendance","absence_notices","devices","waiting_list"]
    for t in required_tables:
        if t in tables:
            count = db.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
            ok(f"{t}: {count} yozuv")
        else:
            err(f"Jadval YO'Q: {t}")

    # Admin user
    admin = db.execute(
        "SELECT id, full_name, phone, role, telegram_id FROM users WHERE phone=?",
        ('+998901234567',)
    ).fetchone()
    if admin:
        role = admin[3]
        if "admin" in role:
            ok(f"Admin: {admin[1]} | role: {role}")
        else:
            err(f"Admin roli noto'g'ri: '{role}' → 'admin,boshliq,...' bo'lishi kerak")
        if admin[4]:
            ok(f"Admin telegram_id: {admin[4]}")
        else:
            wrn("Admin telegram_id yo'q — bot login ishlamaydi")
    else:
        err("Admin user topilmadi (+998901234567)")

    # schedule_days turi
    row = db.execute("SELECT schedule_days FROM clubs LIMIT 1").fetchone()
    if row:
        val = row[0]
        if val and val.startswith('['):
            ok(f"schedule_days JSON format ✓ ({val[:30]}...)")
        else:
            wrn(f"schedule_days oddiy string: {repr(val)}")

    db.close()
else:
    err(f"DB topilmadi: {DB}")

# ─────────────────────────────────────────────────────────
# 8. .ENV
# ─────────────────────────────────────────────────────────
hdr("8. .ENV KALITLAR")

if ENV.exists():
    env_txt = ENV.read_text(encoding="utf-8")
    env_vars = {}
    for line in env_txt.splitlines():
        line = line.strip()
        if line and not line.startswith('#') and '=' in line:
            k, _, v = line.partition('=')
            env_vars[k.strip()] = v.strip()

    required = {
        "BOT_TOKEN":     "Telegram bot token",
        "SECRET_KEY":    "JWT secret key",
        "DATABASE_URL":  "Database URL",
        "WEBAPP_URL":    "WebApp URL (ngrok)",
        "ADMIN_TELEGRAM_ID": "Admin Telegram ID",
    }
    optional = {
        "ANTHROPIC_API_KEY": "Claude AI",
        "CLICK_MERCHANT_ID": "Click to'lov",
        "PAYME_MERCHANT_ID": "Payme to'lov",
    }
    for k, desc in required.items():
        v = env_vars.get(k, "")
        if v and v not in ("your_"+k.lower(), "", "changeme"):
            ok(f"{k}: {desc} ✓")
        else:
            err(f"{k}: {desc} — TO'LDIRILMAGAN!")

    for k, desc in optional.items():
        v = env_vars.get(k, "")
        if v and "your_" not in v.lower() and v:
            ok(f"{k}: {desc} ✓")
        else:
            wrn(f"{k}: {desc} — bo'sh (ixtiyoriy)")
else:
    err(".env fayl topilmadi!")


# ─────────────────────────────────────────────────────────
# 9. BOT — ROLE TEKSHIRUVI (exact match xatosi)
# ─────────────────────────────────────────────────────────
hdr("9. BOT — ROLE TEKSHIRUVI")

# Ko'p rollu user: "admin,boshliq,..." → exact match ishlamaydi
exact_match_patterns = [
    (r'role\s*==\s*["\'](\w+)["\']',           "exact == taqqoslash"),
    (r'role\s*!=\s*["\'](\w+)["\']',           "exact != taqqoslash"),
    (r'get_or_none\([^)]*role\s*=\s*["\']',    "DB query role= exact"),
    (r'role__in\s*=\s*\[',                     "DB query role__in (qisman mos)"),
]

for hf in sorted((BOT / "handlers").glob("*.py")):
    if hf.name in ("menus.py", "__init__.py"):
        continue
    htxt = hf.read_text(encoding="utf-8")
    issues = []
    for pattern, desc in exact_match_patterns:
        if re.search(pattern, htxt):
            # split(",") bilan tekshiruv ham bormi?
            has_split_check = 'split(",")' in htxt or "split(',')" in htxt or 'not in' in htxt
            if not has_split_check:
                issues.append(desc)
    if issues:
        err(f"{hf.name}: {', '.join(issues)} — ko'p rollu user uchun ISHLAMAYDI")
    else:
        ok(f"{hf.name}: role tekshiruvi xavfsiz")

# ─────────────────────────────────────────────────────────
# YAKUNIY HISOBOT
# ─────────────────────────────────────────────────────────
hdr("YAKUNIY HISOBOT")

print(f"\n  Jami xatolar:    {len(errors)}")
print(f"  Jami ogohlantirishlar: {len(warnings)}")

if errors:
    print(f"\n{'─'*55}")
    print("  TUZATISH KERAK:")
    for i, e in enumerate(errors, 1):
        print(f"  {i}. {e}")

if warnings:
    print(f"\n{'─'*55}")
    print("  E'TIBOR BERING:")
    for i, w in enumerate(warnings, 1):
        print(f"  {i}. {w}")

if not errors:
    print("\n  🎉 Barcha asosiy tekshiruvlar o'tdi!")
    print("  Tizimni ishga tushirishingiz mumkin.")
