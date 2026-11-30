"""Собрать сайт отчёта и подготовить выкладку на Cloudflare Pages.

Сейчас это «код без выкладки»: команда collects everything, проверяет
гейты и печатает exact команду деплоя. Сам `wrangler pages deploy` не
запускается, потому что владелец попросил пока оставить как код, а
доступность из России для pages.dev не решена.

Адрес: https://cifra.pages.dev

Что важно до запуска. pages.dev заблокирован в России с мая 2024, а
IP Cloudflare режут до 16 КБ с июня 2025. Выключить прокси для
pages.dev нельзя: у Pages нет собственного origin IP. Значит этот
адрес работает за пределами РФ, а для РФ нужно зеркало. Источники
и оценка уверенности в cloudflare-pages-russia-research.md.
"""

import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = r"C:\susa ai\2026 cifra audit"
OUT = "reports/cifra18-audit"
URL = "https://cifra.pages.dev"

mode = sys.argv[1] if len(sys.argv) > 1 else "--prepare"

if mode == "--prepare":
    print("=" * 74)
    print("ПОДГОТОВКА ВЫКЛАДКИ НА CLOUDFLARE PAGES")
    print("=" * 74)
    print("  адрес:", URL)
    print("  папка:", OUT)
    print("  проект из wrangler.toml: name = cifra")
    print()
    print("Шаг 1. Сборка и все гейты")
    p = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "export",
                                                     "build_site.py")],
                       cwd=ROOT, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    tail = [l for l in (p.stdout or "").splitlines() if l.strip()]
    for l in tail[-8:]:
        print("  ", l[:100])
    if p.returncode:
        print("\nСБОРКА НЕ ПРОЙДЕНА, деплой не готовим")
        return p.returncode

    print()
    print("Шаг 2. Команда выкладки (не запускается автоматически)")
    print()
    print("  npx wrangler pages deploy %s --project-name=cifra" % OUT)
    print()
    print("  Если проектまだ не создан:")
    print("  npx wrangler pages project create cifra")
    print()
    print("Шаг 3. Проверка после выкладки")
    print("  открыть", URL)
    print("  проверить: лендинги в меню, карточки на главной, футер")
    print()
    print("ВНИМАНИЕ про Россию: pages.dev заблокирован с мая 2024, а IP")
    print("Cloudflare режут до 16 КБ с июня 2025. Прокси для pages.dev")
    print("не отключается. Для доступа из РФ нужно зеркало, варианты")
    print("в cloudflare-pages-russia-research.md.")
    return 0

print("неизвестный режим:", mode)
print("доступен: --prepare")
return_code = 2
sys.exit(return_code)