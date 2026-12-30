# سند مادر آریانا — نسخه 2.0
تاریخ: 2026-12-30 | نسخه عمومی پالایش‌شده | فاز صفر
## اهداف
مدیریت هوشمند شبکه، سرورها، مجازی‌سازی، مانیتورینگ، اتوماسیون، خدمات مشتری، فروش، سئو و محتوا. رابط تلگرام و پنل وب اختصاصی با احراز هویت، داشبورد، گزارش، تاریخچه و مرکز تأیید. هسته داخل ایران؛ دسترسی خارجی کنترل‌شده و مجاز، مستقل از ارتباط داخلی.
## معماری هدف
| VM | نرم‌افزار | vCPU/RAM GB/Disk GB |
|---|---|---|
| CORE | Ubuntu 24.04, Docker Compose, Hermes Agent, Oh My Hermes, n8n, 9Router, Open WebUI, Nginx, Telegram, MCP client | 4/8/120 |
| NETOPS | Python, FastAPI, Ansible, MCP, Paramiko, pyVmomi, PySNMP, NetBox | 4/8/80 |
| LOCALAI | Ollama, Qwen 3B/7B, Hermes 3 8B, embeddings, Whisper, Piper | 8/16/150 |
| MEDIA | OpenCode, FFmpeg, Edge-TTS, SearXNG, Crawl4AI, WordPress REST, aaPanel API, MCP | 6/12/250 |
| DATA | PostgreSQL, Redis, Qdrant, OpenBao, pgBackRest, Restic | 4/8/200 |
| MONITOR | Langfuse, Dozzle, Uptime Kuma, Portainer, Authentik, existing Zabbix/Grafana | 4/8/150 |
مجموع 30 vCPU، 60 GB RAM، 950 GB disk؛ برآورد مشروط به ظرفیت Host و تست بار. ابزارهای تکمیلی اختیاری و سازگاری نسخه‌ها بررسی شود. LiteLLM جایگزین احتمالی 9Router است. OpenRouter سرویس API است نه نرم‌افزار نصب‌شدنی.
## جریان کار
Hermes وظایف پویا، n8n وظایف قطعی و زمان‌بندی‌شده، Gateway انتخاب مدل و fallback بر اساس سیاست، Ollama برای کار سبک و خصوصی، مدل ابری برای تحلیل سنگین. هدف تأخیر زیر دو ثانیه تضمین نیست. داده محرمانه به مدل ابری ارسال نشود. MCP اختصاصی NetOps تنها مسیر اجرای عملیات تجهیزات؛ MCP محتوا مستقل. IBSng، SMS، VoIP AMI و APIهای سایت با مجوز محدود. تولید رسانه با API مجاز و FFmpeg؛ انتشار با تأیید و رعایت مجوز پلتفرم.
## امنیت
LIMITED، بدون Shell/Root آزاد، Allowlist، حساب اختصاصی، TLS/MFA، اعتبارسنجی ورودی و خروجی، ثبت Audit، Secret Manager، تفکیک سازمان‌ها، تأیید یک‌بارمصرف و زمان‌دار برای تغییر Route، Firewall، NAT، IP، VPN، VM، فایل، DB و تنظیمات. Restart فقط برای سرویس صریحاً مجاز یا با تأیید. Backup و Rollback، توقف اضطراری. شبکه مدیریت جدا؛ ACL بین VMها، MEDIA و LOCALAI بدون دسترسی تجهیزات، DATA محدود، MONITOR فقط نظارت. VPN فقط برای ترافیک خارجی مجاز، policy routing، eBPF و kill switch پس از تست؛ عدم وابستگی مدیریت داخلی به VPN. IPهای واقعی در سند خصوصی.
## نقشه راه اصلی
0 طراحی و تأیید منابع و معماری؛ 1 آماده‌سازی VM، SSH، Firewall، Backup؛ 2 VPN و مسیریابی و DNS؛ 3 Docker، DB، n8n و runtime؛ 4 ارتباط تجهیزات؛ 5 MCP؛ 6 اتصال مدل‌ها؛ 7 تلگرام؛ 8 پنل وب؛ 9 مانیتورینگ؛ 10 اصلاح کنترل‌شده؛ 11 تست؛ 12 بهره‌برداری و توسعه.
استقرار تدریجی CORE+NETOPS+DATA سپس LOCALAI، MONITOR و MEDIA. هر مرحله: بررسی، انتخاب، پیش‌نیاز، اجرا، تست، رفع خطا، مستندسازی و تأیید مدیر قبل از مرحله بعد.
## پذیرش
تست قطع VPN، API، تجهیزات، تونل، خطای سرویس، فشار منابع، رد عملیات غیرمجاز، بازیابی Backup و عدم نشت. گزارش واقعی همراه شواهد، تأیید تغییر حساس و ثبت نتیجه. هیچ نصب یا تغییر زیرساختی تا پایان فاز صفر مجاز نیست.
