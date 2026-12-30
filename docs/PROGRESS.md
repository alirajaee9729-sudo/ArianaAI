# ممیزی فاز A

ممیزی پایانی فاز A در ۳۰ دسامبر ۲۰۲۶ انجام شد. A11 پذیرفته شده و A12 تحویل فنی شده است. تأیید نهایی فاز A تا تعیین تکلیف کنترل دسترسی مدیریت و اثر رخدادهای باز معلق است. [چک‌لیست و معیارهای پذیرش](A-FINAL.md)

# A12 | ۳۰ دسامبر ۲۰۲۶

مدیر A11 را با تعویق ESXi تأیید کرد. تحویل فنی A12 برای بهره‌برداری محدود محلی انجام شد. پذیرش نهایی مدیر به تعیین اثر رخدادهای باز وابسته است. [راهنمای شیفت و بازیابی](A12.md)

## سوابق پیشین

### پیش از A12

آزمون مجدد A11 در ۳۰ دسامبر ۲۰۲۶ — ۱۳ سناریو در محدودهٔ پایلوت و آزمایش جداگانه بررسی و قبول شدند، T09 با تصمیم مدیر معوق است. پذیرش مدیریتی و آغاز A12 جداگانه انجام می‌شوند. [شرح شواهد و محدودیت‌ها](A11.md)

# وضعیت فعلی آریانا | ۳.۰

۳۰ دسامبر ۲۰۲۶ — [گزارش A11](A11.md) شامل ۱۴ آزمون، ۸ قبول محدود، ۴ جزئی و ۲ رد است. A11 باز است و A12 آغاز نشده. نصب جداگانهٔ دو ابزار B1 به درخواست مدیر انجام شده است. این کار به معنی استقرار CORE یا پذیرش B1 نیست.

Python 3.14.11، Hermes Agent 1.0.6 (NousResearch/hermes-agent @ 3b1c99be3870bedfd906b3b57100c1e5290416fe) و Oh My Hermes 7.0.3 (rlaope/oh-my-hermes @ 1d51474d432b9df29931c22ce823cb67bfdf60b2) در محیط مستقل و حساب بدون ورود نصب شدند. نصب editable و ثبت هویت محلی با ابزار رسمی از نسخهٔ بسته و شناسهٔ آرشیو انجام شد. بررسی ۸۰ بسته موفق بود. OMH core با ۱۶۱ گردش‌کار ثبت شد. doctor پس از ثبت نسخه ۷۱ از ۷۱، بدون مانع و چهار هشدار دربارهٔ مشاهدهٔ بارگیری و اجرای واقعی، محیط TUI و واگذاری به worker داشت. بدون مدل، کلید، راه‌اندازی Gateway، اتصال به تجهیزات یا آزمایش پاسخ مدل. کنترل هسته پس از آزمایش موفق بود. رفع موارد A11 مقدم بر پذیرش است.

## ثبت قبلی

# وضعیت پیشرفت آریانا | نسخهٔ ۳.۰

۳۰ دسامبر ۲۰۲۶ — پایلوت A تا A10 در محدودهٔ ثبت‌شده اجرا شده است. اقدام بعدی [A11 و آزمون‌های T01 تا T14](MASTER.md) است. A12 و فازهای B و C پذیرش نشده‌اند. طراحی B0 به معنی شروع نصب نیست.

بررسی خواندنی امروز روی ماشین مدیریت سلامت هسته، پنل، ربات، پایش، اصلاح و تشخیص را تأیید کرد. پایگاه داده و n8n سالم و Runnerها در حال اجرا بودند. اتصال پولی مدل، ارزیابی مجازی‌سازی، بازیابی مستقل و پوشش کامل مسیرها همچنان بازند. در این بازبینی تنظیمات تغییر نکردند.

## سوابق تاریخی نسخهٔ ۲ — وضعیت هر ورودی مربوط به زمان همان گزارش است

# وضعیت پیشرفت آریانا
2026-12-30 — فاز صفر (باز)
## انجام‌شده
- بررسی سند مادر 1.0 و طراحی معماری چندماشینه نسخه 2.0.
- بررسی اولیه VM مدیریت، سیستم عامل، منابع، شبکه، VPN و ابزارهای پایه.
- طراحی اولیه MCP، سیاست مسیریابی، انتخاب مدل، امنیت و Backup.
- آزمایش‌های اولیه eBPF در محیط موقت؛ بدون فعال‌سازی روی سرویس‌های اصلی.
## باقی‌مانده
- ظرفیت فیزیکی Host، CPU Ready، RAM آزاد، Datastore و تأیید IPهای پیشنهادی.
- تأیید نهایی معماری و منابع، سازگاری نسخه‌ها و بودجه API.
- تکمیل طراحی امنیت شبکه، Backup واقعی، برنامه به‌روزرسانی و تست fail-closed.
- نصب و راه‌اندازی نرم‌افزارها پس از تأیید فاز صفر.
## قواعد ادامه
ابتدا MASTER و PROGRESS و CHANGELOG خوانده شود. وضعیت مشاهده‌شده از طرح پیشنهادی جدا شود. هر اقدام با تاریخ، نتیجه تست، خطا، تصمیم و مرحله بعد ثبت شود. اطلاعات محرمانه در مخزن عمومی ثبت نشود. دسترسی عملیاتی فقط در محدوده مجاز مدیر.

## بررسی CORE — 2026-12-30
- بررسی فقط خواندنی VM مدیریت از مسیر مجاز؛ خروجی موفق (exit 0)، بدون تغییر زیرساخت.
- منابع اولیه با طرح CORE مطابقت دارند؛ ظرفیت کل Host و Datastore هنوز تایید نشده است.
- پیش‌نیازهای استقرار، امنیت، پشتیبان‌گیری و تایید فاز صفر همچنان باز هستند.
- گام بعد: دریافت گزارش ظرفیت ESXi از مدیر، تایید منابع و معماری، سپس ورود مجاز به فاز یک.


## آماده‌سازی CORE — 2026-12-30
- با تأیید مدیر، فاز یک برای ماشین اول آغاز شد؛ ظرفیت ماشین‌های بعدی در زمان استقرار بررسی می‌شود.
- پشتیبان محلی تنظیمات با کنترل SHA256 تهیه شد؛ پشتیبان مستقل و آزمون بازیابی هنوز باز است.
- بسته‌های سیستم و کرنل ارتقا یافتند؛ راه‌اندازی مجدد موفق و اتصال مدیریت برقرار است.
- سرویس VPN بازیابی شد؛ مسیر پیش‌فرض مدیریت حفظ شده است. مسیریابی اختصاصی برنامه‌ها و آزمون جلوگیری از نشت همچنان باز است.
- مرحله بعد: تکمیل پیش‌نیازهای امنیت و پشتیبان‌گیری فاز یک.

- آزمون استخراج و تطابق نمونه فایل‌های پشتیبان در مسیر جداگانه موفق بود؛ بازیابی کامل و مقصد مستقل همچنان باز است. کنترل سلامت سرویس‌ها موفق بود. تکمیل سیاست امنیت مدیریت پیش از پذیرش فاز یک ضروری است.


## فاز دوم — 2026-12-30
- ورود به فاز دوم با تأیید مدیر؛ موارد باز فاز یک محفوظ هستند.
- بررسی زیرساخت VPN و cgroup v2 موفق بود.
- نسخه آزمایشی دوم eBPF برای رد پروفایل ثبت‌نشده در محدوده اتصال برنامه و منع موقت IPv6 کامپایل شد؛ چهار برنامه از Kernel Verifier عبور کردند.
- هنوز هیچ اتصال عملیاتی BPF یا تغییر مسیر اعمال نشده است. آزمون رفتاری، DNS، قطع VPN و جلوگیری از نشت باقی است.

- مرحله ۲.۳: آزمون ایزوله cgroup و network namespace موفق بود؛ رد پروفایل ثبت‌نشده، علامت‌گذاری TCP و UDP متصل و غیرمتصل برای مقصدهای آزمایشی مستقیم و VPN، و منع UDP IPv6 تأیید شد. آزمون DNS واقعی، مسیر عملیاتی و قطع VPN هنوز باز است. هیچ سرویس عملیاتی به BPF متصل نشد.

- مرحله ۲.۴: در network namespace ایزوله با رابط‌های dummy، مسیر علامت‌دار، fallback غیرقابل‌دسترسی، حذف rule و جلوگیری ثانویه nftables، مسدودسازی UDP DNS مستقیم و بازیابی مسیر آزموده شد. شمارنده drop تأیید شد. DNS واقعی، TCP DNS، قطع تونل واقعی، پوشش ترافیک بدون mark و فعال‌سازی عملیاتی هنوز باز هستند. مسیرها و فایروال میزبان تغییر نکردند.

- مرحله ۲.۵: بررسی Resolver میزبان و آزمون ایزوله DNS روی UDP/TCP پورت 53 موفق بود؛ شمارنده‌های drop مسیر مستقیم و accept مسیر شبیه‌سازی‌شده VPN و fallback غیرقابل‌دسترسی تأیید شدند. TCP فقط SYN آزموده شد. Resolver اختصاصی هنوز نصب نشده و پاسخ واقعی DNS، جلوگیری از bypass از طریق resolver میزبان و DoH/DoT، و آزمون تونل واقعی باقی است. تنظیمات میزبان تغییر نکردند.

- مرحله ۲.۶: Unbound 1.19.2 از بسته رسمی Ubuntu همراه وابستگی‌ها دانلود و در مسیر آزمایشی استخراج شد، بدون نصب سیستمی یا فعال‌سازی سرویس. اعتبارسنجی پیکربندی و پاسخ DNS محلی UDP/TCP در network namespace موفق بود. سرویس آزمایشی متوقف شد. DNSSEC، DoT، upstream واقعی VPN و نصب عملیاتی باقی است. DNS و مسیرهای میزبان بدون تغییر.

- مرحله ۲.۷: پیکربندی آزمایشی Unbound با validator، trust anchor و DoT بدون fallback مستقیم اعتبارسنجی شد. آزمون socket محدود به رابط VPN: TLS روی TCP/443 موفق، ولی handshake روی TCP/853 برای Cloudflare، Quad9 و Google با timeout مواجه شد. علت قطعی مشخص نیست؛ DoH روی 443 گزینه بعدی برای بررسی است. DNSSEC عملیاتی و پاسخ DNS هنوز تأیید نشده‌اند. هیچ تغییر عملیاتی شبکه اعمال نشد.

- مرحله ۲.۸: چهار آزمون واقعی DoH با TLS معتبر و socket محدود به tun0 موفق شد. Cloudflare و Google برای example.com پاسخ NOERROR با AD=true و برای dnssec-failed.org پاسخ SERVFAIL دادند. اعتبارسنجی DNSSEC در upstream تأیید شد، نه در Unbound محلی. سرویس دائمی DoH، یکپارچه‌سازی Resolver و تست قطع تونل هنوز باقی است. مسیر اصلی و سرویس‌های مدیریت بدون تغییر.

- مرحله ۲.۱۱ با تأیید کاربر: سرویس‌های اختصاصی Unbound، DNSCrypt Proxy و guard فعال و برای boot فعال شدند. Policy routing محدود به UID پروکسی، جدول VPN با unreachable fallback و nftables محدود به UIDهای DNS اعمال شد. پاسخ UDP/TCP معتبر و AD، رد دامنه DNSSEC نامعتبر، حذف آزمایشی مسیر اختصاصی و مسدود شدن مقصد غیرمجاز موفق بود. مسیر اصلی و سرویس‌های مدیریتی بدون تغییر. بازیابی خودکار پس از بازسازی رابط VPN، تست reboot، جلوگیری از bypass در برنامه‌ها و مدیریت به‌روزرسانی باینری‌های استخراج‌شده باقی است.

- مرحله ۲.۱۲: recovery timer با دوره ۱۵ ثانیه فعال و برای boot ثبت شد. حذف کنترل‌شده مسیر اختصاصی DNS باعث fail-closed شد؛ timer مسیر را خودکار بازیابی کرد و DNSSEC query پس از بازیابی موفق بود. مسیر اصلی و سرویس‌های مدیریت بدون تغییر. تست قطع واقعی VPN، reboot، سلامت end-to-end دوره‌ای و جلوگیری از bypass برنامه‌ها باقی است. Watchdog فقط مسیر اختصاصی را بازیابی می‌کند و VPN را restart نمی‌کند.

- مرحله ۲.۱۳: تست ایزوله nftables با رابط‌های مصنوعی موفق: UDP/TCP به resolver اختصاصی مجاز، DNS/DoT مستقیم و stub محلی مسدود، TCP/UDP 443 روی WAN مسدود، TCP 443 روی VPN مجاز و IPv6 مسدود. این تست packet counter است نه اتصال کامل یا تست cgroup عملیاتی. IPC به systemd-resolved، DoH داخل VPN، استقرار سیاست روی برنامه‌ها و آزمون نشت واقعی باقی است. سرویس‌های اصلی فعال و پاسخ DNSSEC موفق.

- مرحله ۲.۱۴: transient systemd service با DynamicUser، RestrictAddressFamilies و InaccessiblePaths آزمایش شد. ساخت AF_UNIX socket و دسترسی مسیرهای resolved/D-Bus مسدود، پاسخ UDP واقعی Resolver اختصاصی موفق. سرویس آزمایشی جمع‌آوری شد؛ eBPF و سیاست شبکه هنوز به برنامه عملیاتی متصل نشده‌اند. محدودیت AF_UNIX ممکن است با نیاز برنامه‌ها ناسازگار باشد. سرویس‌های اصلی و مسیرها بدون تغییر.

- مرحله ۲.۱۵: نسخه v3 eBPF ساخته و در cgroup موقت بارگذاری شد. اتصال TCP/UDP به stub سیستم، پورت مستقیم proxy، DNS و DoT خارجی رد شد؛ UDP بدون connect و IPv6 نیز رد شدند. پاسخ واقعی Resolver اختصاصی با mark صفر موفق بود. hooks و pins آزمایشی پاک شدند. IPC sandbox در مرحله قبل جداگانه تست شده؛ ترکیب کامل، policy routing برنامه، کنترل DoH روی HTTPS و lifecycle هنوز باقی است. سرویس‌های اصلی بدون تغییر.

- مراحل ۲.۱۶ و ۲.۱۶.۱: تست mark-only ترکیبی TCP موفق اما UDP بدون connect ناموفق (EPERM در بازآزمایی). جایگزین UID-based routing برای APP_VPN سختگیرانه در namespace ایزوله تست شد: UDP متصل و غیرمتصل و TCP SYN همگی از رابط VPN مصنوعی عبور کردند؛ حذف مسیر VPN باعث unreachable شد. تصمیم پیشنهادی: UID اختصاصی برای مسیریابی اولیه APP_VPN و eBPF برای کنترل مقصد؛ ترکیب نهایی و استثناهای IRAN_DIRECT/CUSTOM هنوز تست نشده‌اند. هیچ تغییر عملیاتی میزبان اعمال نشد.

- مرحله ۲.۱۷: ترکیب UID routing، eBPF v3 و nftables در namespace ایزوله موفق؛ TCP SYN و UDP متصل/غیرمتصل از رابط VPN مصنوعی عبور کردند و DNS مستقیم رد شد. چهار پروفایل APP_VPN، APP_DIRECT، IRAN_DIRECT و CUSTOM_ROUTE با UID و prefix مصنوعی در route lookup موفق بودند؛ حذف مسیر VPN باعث unreachable برای مقاصد VPN شد و مسیرهای مستقیم باقی ماندند. سه پروفایل دیگر هنوز تست بسته و سیاست eBPF اختصاصی ندارند. هیچ تغییر دائمی میزبان اعمال نشد؛ پاک‌سازی و سلامت هفت سرویس تأیید شد.

- مرحله ۲.۱۸: profile-manager.py به‌عنوان planner آفلاین ایجاد شد؛ چهار پروفایل، UID اختصاصی پیشنهادی، نام سرویس محدود، IPv4 prefix و سیاست DNS را اعتبارسنجی می‌کند. چهار سناریوی مثبت و هفت منفی موفق. ابزار قدیمی حفظ شد. رزرو واقعی UID، بررسی تعارض حساب‌ها، apply/rollback و اتصال به eBPF هنوز انجام نشده؛ هیچ تغییر شبکه عملیاتی اعمال نشد.

- مرحله ۲.۱۹: policy-engine.py آزمایشگاهی ایجاد شد؛ اجرای namespace میزبان رد می‌شود، UID موجود بررسی و nft syntax پیش از apply کنترل می‌شود. دو خطای تست (دید sysfs و انتخاب IP محلی) اصلاح شدند؛ چهار پروفایل route lookup و حذف قوانین و جدول اختصاصی با مقایسه قبل/بعد موفق. محدوده UID در بررسی getent بدون تعارض بود ولی رزرو نشده است. اتصال eBPF، تست بسته، rollback هنگام شکست cleanup و استقرار دائمی باقی است.

- مرحله ۲.۲۰: lifecycle-lab.sh ایجاد و اجرا شد. eBPF v3 در cgroup موقت و namespace ایزوله، اتصال UDP به resolver آزمایشی را قبل از enrollment رد کرد، پس از enrollment و اجرای مجدد پردازه در همان cgroup پذیرفت، و پس از حذف map entry رد کرد. پاک‌سازی تأیید شد. تست اتصال سوکت است نه پاسخ DNS؛ systemd restart واقعی، cgroup جدید، UID lifecycle، inherited sockets و اتصال Policy Engine هنوز باقی‌اند. شبکه میزبان تغییر نکرد.

- مرحله ۲.۲۱: systemd-enroll-lab.py و سرویس موقت PrivateNetwork آزمایش شدند. ExecStartPre چهار hook و map را قبل از برنامه ثبت کرد؛ restart واقعی cgroup جدید ایجاد کرد؛ ExecStopPost ثبت را حذف و map نهایی خالی بود. Exit 0. هشدار systemd درباره nobody ثبت شد؛ UID اختصاصی، failure injection، rollback ثبت ناقص و Policy Engine integration هنوز باقی است. سرویس موقت پاک شد و شبکه میزبان تغییر نکرد.

- مرحله ۲.۲۲: systemd-enroll-v2-lab.py با حفظ نسخه قبلی ساخته شد. DynamicUser جایگزین nobody در سرویس آزمایشی شد. شکست عمدی پس از دو hook باعث rollback و رد Start شد؛ map خالی و سرویس‌های اصلی فعال، exit 0 برای harness. UID ثابت اختصاصی و تست مسیر موفق نسخه جدید، شکست cleanup و اتصال Policy Engine هنوز باقی‌اند؛ شبکه میزبان تغییر نکرد.

- مرحله ۲.۲۳ (بخش اول): مسیر موفق Enrollment v2 با DynamicUser و PrivateNetwork، Start/Restart/Stop واقعی، رد DNS stub و map خالی تأیید شد. DNS عملیاتی NOERROR/AD و شش سرویس فعال بودند. UID ثابت، اتصال همزمان Policy Engine و مسیر واقعی VPN هنوز تکمیل نشده؛ هیچ تغییر دائمی شبکه اعمال نشد.

- مرحله ۲.۲۳.۲: integration-lab.py با Profile Manager، Policy Engine، eBPF v3 و UID عددی آزمایشی APP_VPN در namespace ایزوله اجرا شد. ارسال UDP و رد DNS مستقیم، عدم دسترسی route lookup پس از حذف مسیر VPN مصنوعی، بازیابی و rollback موفق (exit 0). Systemd در این تست مشترک نبود؛ UID رزرو نشده، دریافت پاسخ خارجی و قطع واقعی VPN آزموده نشده. DNS عملیاتی و سرویس‌های اصلی سالم. طبق سند مادر v2.0 هنوز فاز ۲ جاری است؛ API، پایداری، watchdog کامل، reconnect و fail-closed عملیاتی باقی‌اند. گام بعد: آماده‌سازی پایلوت محدود با تأیید مستقل کاربر؛ فاز ۳ پس از تأیید خروجی فاز ۲.

- مرحله ۲.۲۴ با تأیید کاربر: پایلوت موقت APP_VPN روی شبکه واقعی با UID عددی بدون حساب، eBPF v3، rule اختصاصی و nft allowlist محدود اجرا شد. خطای syntax اولیه nft پیش از apply اصلاح شد. پاسخ DNS واقعی، رد DNS مستقیم، TLS 1.3 با اعتبارسنجی گواهی و شمارنده ۹ بسته روی VPN موفق؛ rollback و تطبیق مسیر اصلی و rules موفق، چهار سرویس فعال. Exit 0. UID دائمی، systemd عملیاتی، تست drop مستقل و قطع واقعی VPN باقی‌اند. گام بعد آماده‌سازی تست failover با تأیید مستقل.

- مرحله ۲.۲۵ با تأیید کاربر: توقف واقعی OpenVPN و حذف رابط تونل، route lookup برای UID پروکسی DNS با No route to host رد شد؛ مسیر پیش‌فرض و Termalin سالم ماندند. start صریح سرویس و بازیابی مسیر اختصاصی، پاسخ DNS NOERROR و پنج سرویس فعال تأیید شدند. تایمر نجات موقت لغو شد. Exit 0. Restart=no در systemd مشاهده شد؛ reconnect خودکار پس از خرابی پردازه و تست بسته در زمان قطعی برای APP_VPN هنوز تأیید نشده‌اند. گام بعد تکمیل تست failover برنامه و بررسی API.

- مرحله ۲.۲۵.۱ با تأیید کاربر: Systemd drop-in دائمی Restart=on-failure و RestartSec=10s برای OpenVPN ایجاد و verify شد. SIGKILL کنترل‌شده پردازه، حذف تونل و route lookup fail-closed برای DNS UID، بازیابی خودکار با NRestarts=1 و PID جدید، DNS NOERROR و سلامت چهار سرویس تأیید شد. مسیر اصلی و rules ثابت، تایمر نجات لغو شد، exit 0. تست بسته APP_VPN هنگام قطعی و reconnect داخلی در اختلال شبکه هنوز باقی است؛ reboot انجام نشد.

- مرحله ۲.۲۵.۲: پایلوت موقت APP_VPN با UID عددی، eBPF و nftables در قطع واقعی تونل اجرا شد. TCP/UDP connect و UDP sendto با EHOSTUNREACH، DNS مستقیم و IPv6 loopback با EPERM رد شدند؛ شمارنده خروجی پایلوت صفر بود. پس از start صریح VPN، TLS 1.3 معتبر و ۹ بسته مجاز روی تونل تأیید شد. Rollback و سلامت چهار سرویس موفق، exit 0. تست مستقل fallback به WAN با nft drop، سوکت‌های از قبل برقرار، سایر پروفایل‌ها، DNS پاسخ هنگام قطعی و reconnect داخلی در اختلال شبکه باقی‌اند. گام بعد ۲.۲۶ بررسی ارتباط API مجاز.

- مرحله ۲.۲۶: DNS اختصاصی برای api.openai.com پاسخ داد؛ سه درخواست GET بدون کلید به /v1/models با UID آزمایشی، route اختصاصی و nft allowlist روی VPN، HTTP 401 و TLS verify=0 دریافت کردند. زمان کل 559/448/469ms؛ 43 بسته مجاز روی تونل، rollback و سلامت چهار سرویس موفق، exit 0. بدون درخواست مدل یا کلید. این تست eBPF نداشت و IP موقت از DNS انتخاب شد؛ احراز هویت، پاسخ مدل، پایداری بلندمدت و timeout injection باقی‌اند. گام بعد ۲.۲۷ Watchdog & Persistence.

- مرحله ۲.۲۷: healthcheck.sh و ariana-health.service/timer ایجاد و validate شدند؛ بررسی هر ۶۰ ثانیه وضعیت سرویس‌ها، IPv4 تونل، route UID، fallback، وجود nft chain و DNS NOERROR. اجرای دستی Result=success و ExecMainStatus=0، timer enabled/active، ثبت journal و سلامت سرویس‌ها تأیید شد. recovery timer قبلی ۱۵ ثانیه و restart خودکار VPN حفظ شدند. Health observer فقط گزارش می‌دهد و restart جدید ندارد؛ پاسخ DNS ممکن است cache باشد، TLS خارجی دوره‌ای و fault injection انجام نشده، reboot نیازمند تأیید مستقل است.

- مرحله ۲.۲۷.۱: reboot با تأیید کاربر انجام شد؛ Boot ID جدید و اتصال مجدد Termalin، هفت سرویس/تایمر فعال، Restart=on-failure، مسیر اصلی ثابت، policy routing و nft DNS guard برقرار، DNS NOERROR، health timer خودکار در journal و صفر failed units تأیید شد. تست API بدون کلید پس از اصلاح خطای تایپی sys.stdin، HTTP401/TLS verify=0/396ms و 15 بسته روی VPN، rollback موفق، exit0. SSH listening تأیید شد نه تست مستقل ورود خارجی. APP_VPN موقت است و ماندگاری آن ادعا نمی‌شود. گام بعد ۲.۲۸ ارزیابی نهایی فاز دوم.

## 2.28 — Phase 2 final acceptance (conditional)
Master v2 checklist: VPN method and secure tunnel verified; remote server preparation not audited (scope aiagent only); routing and leak prevention partial (persistent DNS, temporary APP_VPN pilot); DNS operational; API transport verified without authentication; stability partial (short tests and reboot); watchdog route recovery and observation operational; process crash restart verified, network-only reconnect not tested. Final live check: seven active services/timers, zero failed units, health success, 7446 MiB available RAM, 104 GiB free disk. No new configuration changes. Phase 2 conditionally ready for phase 3 planning, not unconditional production acceptance. Open phase 0/1 capacity, SSH/firewall and independent backup remain deferred. Phase 3 installation requires explicit user approval; Docker networking and container egress must be designed before workload deployment. No other host accessed.

- 3.1.1: User approved phase 3. Ubuntu 24.04 amd64, cgroup v2, 4 vCPU, 7439 MiB available RAM, 104 GiB disk free. Docker absent; Ubuntu repository candidates Engine 29.1.3 and Compose 2.40.3. APT simulation: 9 new packages, no upgrades/removals, exit0. IPv4/IPv6 forwarding disabled; existing DNS nft guard and VPN routing healthy. Proposed staged install with daemon activation controlled, isolated network first, no published ports, explicit container subnet and forwarding/egress policy before external workloads. Docker daemon image pulls are separate from container traffic; UID OUTPUT rules do not cover forwarded bridge traffic. No packages installed or network settings changed. Next: download and staged installation with service activation safeguards.

- 3.1.2: Staged Ubuntu package installation completed, Termalin job rjcy4mh93h exit0. Docker 29.1.3, Compose 2.40.3, containerd 2.2.1, runc 1.3.4 installed; dpkg audit clean, Compose offline config validation passed. Docker service/socket and containerd remain masked/inactive. Expected preset warnings due to masks. Main routes, policy rules, IPv4 forwarding and nft rules (excluding counters) match baseline. Seven existing services/timers active, health check exit0, no failed units. Docker group empty. ubuntu-fan dependency enabled but inactive; review before reboot/daemon activation. No runtime container or image pull tested. Next 3.1.3 controlled daemon configuration and activation safeguards.

- 3.1.3: Staged /etc/docker/daemon.json (bridge none, ip-forward/iptables/ip6tables/ipv6/userland-proxy false, local logs 10m x3, no-new-privileges true); dockerd --validate configuration OK. Socket drop-in root:root mode0600. Disabled inactive ubuntu-fan boot service. Docker/containerd remain masked; no daemon activation yet. Routes, rules and forwarding unchanged; four core services active. Initial inspection exit2 due to absent /etc/containerd, corrected inspection. Restricted staging settings are not a production container firewall; host networking and privileged workloads must be prohibited by deployment policy. Next controlled daemon activation and isolated network tests, before external workloads.

- 3.1.4: Docker/containerd/socket unmasked and started, all disabled for boot pending final acceptance. Docker server 29.1.3 API1.52 overlayfs cgroup2 local logging, root-only socket0600, zero containers, host/none networks only. Temporary internal IPv4 bridge created after local route overlap check, IPv6 disabled, inspected and removed. No container packet test or organization-wide subnet verification. Main routes, rules, forwarding and nft baseline unchanged after cleanup, core services active, exit0. No image pulls, published ports or persistent application networks. Next 3.1.5 container forwarding/egress policy design and isolated tests before production networks.

- 3.1.5.1: Isolated network namespace with synthetic app/WAN/VPN dummy interfaces, source subnet policy rule table200, unreachable fallback, nft forward default drop, VPN-only outbound and established return, direct DNS/DoT port drops. nft syntax/apply and route lookups passed; removing VPN default blocked app route while system WAN lookup remained available; restore recovered. Host main routes/rules/nft baseline unchanged, forwarding remains disabled, six services active, exit0. No actual forwarded packets (counters zero), NAT, DNS integration, real containers or live VPN interruption tested. Next 3.1.5.2 veth packet-level lab including NAT, DNS and independent guard drop tests. No production network changes.

- 3.1.5.2: Isolated veth TCP/UDP responders returned VPN before and after route loss; both protocols blocked with unreachable fallback, and independently blocked after removing source rule to force WAN path. nft counters VPN outbound11/550 bytes, return10/500, app drop2/93. PACKET_LAB_OK emitted; original SSH timed out during cleanup because responder processes were not included in trap. Follow-up stopped exactly two isolated responders and verified host routes/rules/nft baseline, forwarding disabled, six services active, zero failed units, exit0. No NAT, DNS packet tests, actual Docker workloads or live VPN outage yet. Next 3.1.5.3 NAT and DNS integration lab; ensure bounded responder lifetime and cleanup.

- 3.1.5.3 partial: isolated TCP/UDP masquerade verified by remote observed source; direct TCP/UDP 53/853 probes blocked but first run exited1 at synthetic DNS test before counter dump. Follow-up demonstrated source-policy return route issue (unreachable without connected subnet in table200), added connected route in isolated table and disabled EDNS for minimal synthetic responder; UDP DNS answer verified, input accept1 packet57 bytes. Follow-up exit0, host routes/rules/nft baseline unchanged, forwarding disabled, six services active. Actual Ariana resolver integration, TCP DNS, independent DNS drop counters and combined retest remain pending; no live changes. Next complete 3.1.5.3 before container kill switch.

- 3.1.5.3.1: Real local resolver UDP/TCP NOERROR AD; isolated veth DNS/DoT port guard blocked TCP/UDP 53/853 with 4 packets186 bytes counted. Temporary cross-namespace socket relay forwarded actual DNS queries to real resolver over UDP and TCP, both NOERROR AD, no host listener added. Both commands exit0, six services active; first verified host routing/nft baseline and forwarding unchanged. Relay is proof of concept, not production bridge DNS integration; combined NAT/DNS retest still pending. No actual container, persistent listener or live VPN outage.

- 3.1.5.3.2: Combined isolated veth routing/NAT/firewall and temporary cross-namespace real resolver relay passed. TCP/UDP remote source NAT verified; real DNS UDP/TCP NOERROR AD; direct 53/853 blocked4 packets186 bytes; VPN outbound5/249, return5/268, masquerade2/93. Connected subnet route in policy table fixed DNS return path. All tracked child processes terminated/waited, exit0 in6.5s, host rules/routes/nft baseline unchanged, forwarding disabled, six services active. 3.1.5.3 laboratory acceptance complete. No production bridge DNS, actual Docker workload, uncached upstream proof or live VPN outage yet. Next 3.1.5.4 container kill switch.

- 3.1.5.4: Isolated veth kill-switch lab. First run TCP host access blocked but exited1 because sysfs network view did not expose lab interface; corrected MAC lookup via ip JSON. Second run verified host UDP drop1/33 bytes, IPv6 host input drop1/53, independent WAN forward drop1/33, VPN route loss unreachable and route recovery. Exit0, host IPv4 rules/main routes/nft unchanged, IPv4/IPv6 forwarding disabled, six services active. IPv6 forwarded traffic, established connection interruption and real Docker/live VPN not tested in this run. No persistent policy installed. Next production pilot requires explicit approval of scoped live firewall/forwarding and rollback plan.

- 3.1.5.5 preflight: Docker active, no images/containers, local pilot subnet available, VPN route and unreachable fallback present. 3.1.5.5.1: Imported local static BusyBox image (~1.15MB), offline nonroot read-only cap-drop-all container passed; staged backup, nft guard and rollback syntax validated. 3.1.5.5.2: Temporary real Docker bridge, source policy, scoped NAT and forwarding guard installed before IPv4 forwarding enabled; independent 40s rescue timer armed. Host curl in actual container network namespace reached external HTTPS via VPN, TLS verify0 HTTP301; nft VPN outbound14/1458 bytes, return13/6335, masquerade1/60. Explicit rollback removed pilot container/network/rules/table and restored IPv4 settings; baseline main routes/rules/nft verified, forwarding0, six services active, exit0 in8.1s. Rescue timer canceled, not independently fired. Guard temporarily denies unrelated forwarding; no existing containers. DNS, live fault injection, actual in-image HTTPS client, persistent configuration and boot tests remain pending. Next live DNS and scoped kill-switch fault tests.

- 3.1.5.5.3: Temporary real Docker bridge with independent table4242 and rescue timer45s. Real resolver relay UDP/TCP NOERROR AD; HTTPS TLS verify0 HTTP301 before and after removing/restoring only pilot VPN route; during loss curl exit7 HTTP000. Direct TCP/UDP53/853 blocked, counters TCP2/120 UDP2/66; DNS input UDP1/80 TCP5/322; VPN outbound30/2996 return29/12799 NAT2/120. Explicit rollback verified baseline rules/main/nft, forwarding0, six services active, exit0 in8.97s. Main VPN and DNS routing untouched. Host tools in container netns, temporary one-query relay, no actual tunnel outage, independent live WAN guard fault or automatic rescue firing tested. Next final pilot acceptance and persistent design.

- 3.1.5.5.4/.4.1: First rescue test raced manual EXIT cleanup (journal confirms concurrent container removal), exit5; marker timer with AccuracySec1s passed. Repeated actual pilot with 15s precise timer and success marker written only after rollback completed; journal confirmed successful service, container/network removed, table4242 empty, baseline rules/main/nft and forwarding0 restored, six services active, exit0 in20.8s. Inspected prior failed unit journal and reset only that failed state; zero failed units. Pilot acceptance conditional: automatic rollback demonstrated but concurrent rollback needs flock/idempotency hardening before persistent deployment. No persistent bridge/DNS or actual tunnel outage tested. Next harden rollback and stage permanent policy before 3.1.6.

- 3.1.5.6: Backed up pilot rollback script and added exclusive flock with 20s wait. Real temporary Docker bridge/container and policy activated with rescue timer armed; two simultaneous rollback calls both succeeded, third repeat succeeded. Baseline rules/main/nft, forwarding0, empty pilot table, no pilot container/network, six services active, zero failed units; exit0 in6.99s. Timer canceled after successful cleanup. Serialization covers cooperating rollback calls only, not arbitrary external Docker changes or partial failure recovery. Persistent DNS relay and boot policy remain pending.

- 3.1.5.7: Staged Python asyncio IPv4 TCP/UDP DNS relay and hardened systemd unit (DynamicUser, bind-service capability, read-only system, memory/task limits). Source subnet check, bounded upstream concurrency and timeouts, fixed local resolver upstream. Python compile and systemd verify passed; temporary loopback service returned NOERROR AD over TCP and UDP, stopped afterward; six existing services active, exit0 in5.5s. Permanent unit not started/enabled; bridge binding, firewall integration, boot ordering, overload and multi-query TCP behavior remain to validate. No external package download.

- 3.1.5.8/.8.1: User requested optional direct server internet per workload. Staged four profile definitions VPN/DIRECT/INTERNAL/CUSTOM, VPN default, no automatic direct fallback, explicit approval for direct/custom. Four candidate subnets passed local route overlap check. Staged nft guard with scoped bridge drops and VPN-only allow/NAT, unrelated forwarding policy unchanged. JSON and nft syntax passed, six services active, forwarding0, no live guard installed, exit0. All profiles disabled; DIRECT/CUSTOM routing, DNS binding per profile, internal isolation and orchestration units still require implementation and tests.

- 3.1.5.8.2: Staged offline Python profile planner, four profile plans passed, six invalid inputs rejected, prefix collapse verified, exit0. All profiles disabled; no live changes. Mandatory Phase 8 Web UI requirement explicitly requested by owner: per-service VPN/DIRECT/INTERNAL/CUSTOM selector, desired versus observed active profile, authorized apply, connection verification, rollback, audit history. Backend must use validated plans and enforce approvals, not arbitrary shell or Docker socket exposure. No automatic VPN-to-DIRECT fallback. Next implement isolated policy executor and test all profiles; planner is not an enforcement engine.

- 3.1.5.8.3: Created isolated namespace-only policy executor lab consuming profile planner. Four source-policy routing tables with unreachable defaults validated VPN, DIRECT, INTERNAL and CUSTOM (explicit direct destination prefix, VPN default). Removing VPN default blocked non-exception routes for VPN/CUSTOM while CUSTOM direct exception remained available; restoration passed. Host main/rules/nft baseline unchanged, forwarding0, six services active, zero failed units, exit0 in3.54s. Dummy interfaces and route lookups only; packet forwarding, NAT, firewall isolation, DNS and live Docker integration remain pending. Next packet-level multiprofile lab.

- 3.1.5.8.4: Isolated mount/network namespace packet lab with six child namespaces and veth pairs. Initial UDP test failed with wildcard responder binding; bound responders to exact test destination addresses and reran successfully. Eleven scenarios x TCP/UDP passed: VPN/DIRECT NAT observed at respective responders, INTERNAL blocked, CUSTOM default VPN and explicit direct exception, cross-profile connection attempt blocked (no destination listener; stronger isolation test pending), simulated VPN route withdrawal, DIRECT and CUSTOM exception continuity, forced main-table WAN fallback blocked by firewall (2 packets/92 bytes). NAT 14 packets/644 bytes. Host baseline unchanged, six services active, zero failed, exit0 in9.28s. Actual WAN/VPN and DNS integration, established-flow restrictions and live orchestration remain pending.

- 3.1.5.8.5: Created security-lab.py from packet lab; restricted established return traffic to expected interface pairs, added per-ingress source subnet validation and direct TCP/UDP 53/853 denial. Verified actual DIRECT listener locally then forced VPN-to-DIRECT route and confirmed TCP/UDP blocked. Spoofed DIRECT source on VPN ingress hit drop counter 1/33 bytes; DNS/DoT TCP 2/120 UDP 2/62; final drop 4/184; NAT14/644. All 13 paired scenarios passed, host baseline unchanged, six services active, zero failed units, exit0 in12.77s. Only VPN ingress spoof tested; existing long-lived connections, profile migration, IPv6 and arbitrary DoH not yet validated. No production changes.

- 3.1.5.8.6: Created switch-lab.py, initial nft inline syntax error exit1 corrected after backup. Isolated quarantine chain priority -100 blocks both directions before policy replacement; TCP/UDP verified blocked during transition, VPN-to-DIRECT and DIRECT-to-VPN passed, injected failure restored VPN policy before release, independent DIRECT unaffected. Host baseline unchanged, six services active, zero failed, exit0 in8.02s. New connections only; existing socket/conntrack migration, validation before releasing workload quarantine, automatic rescue on process death, per-service rather than shared bridge isolation, live Docker and persistent orchestration remain pending.

- 3.1.5.8.7 prerequisite: conntrack absent; Ubuntu package simulation confirms one new package, no upgrades/removals. Installation and connection lifecycle tests pending. Parallel DNS hardening: staged relay-v2.py with TCP task cap and response length/transaction ID validation for TCP/UDP; transient loopback test returned NOERROR AD for both transports. Staged guard unit and Docker dependency drop-in outside active systemd paths; unit and nft syntax passed. Guard idempotence, full multiprofile policy, dependency integration and boot testing pending. Host baseline unchanged, six services active, zero failed, exit0. No production activation.

- 3.1.5.8.7 follow-up: installed Ubuntu conntrack 1.4.8, one new package, no upgrades/removals/restarts, dpkg audit clean. lifecycle-lab.py isolated test: quarantine, delete only target source subnet conntrack entries (2 each direction change), assert zero remaining and independent DIRECT entries preserved; VPN/DIRECT/VPN TCP/UDP probes passed. IPv6 forwarding enabled only in lab, explicit IPv6 drop counter verified with UDP probe. Host IPv4/IPv6 forwarding0, routes/rules/nft baseline unchanged, six services active, zero failed, exit0 7.19s. Existing open sockets, per-container scope, full IPv6 matrix and persistent orchestration still pending.

- 3.1.5.8.7 per-IP follow-up: isolated per-container-lab.py tested two source IPs on same interface, quarantine and conntrack deletion restricted to target /32 (2 entries deleted, zero remaining), peer entry preserved and UDP peer remained functional. IPv6 drop regression passed. Staged DNS template and VPN/DIRECT/CUSTOM environment files, systemd verification passed; INTERNAL has no relay. Shared upstream remains VPN-dependent even for DIRECT. Actual separate container identity, long-lived sockets, bridge DNS bindings and persistent orchestration not yet validated. Host baseline unchanged, six services active, zero failed, exit0 8.84s.

- DIRECT DNS preflight: conventional DNS returned NOERROR AD; interface-bound authenticated TLS probes to Cloudflare, Google and Quad9 failed on DoH443 (reset) and DoT853 (timeout). No plaintext fallback configured. Existing VPN resolver retained; DIRECT DNS independence unresolved. Staged guard-v2.nft adds DIRECT forwarding/NAT and DIRECT/CUSTOM relay input rules; CUSTOM forwarding remains denied pending policy compiler. nft syntax passed, host routes/rules/nft unchanged, six services active, zero failed, exit0. No production activation.

- Policy compiler: compile-policy.py generates scoped CUSTOM forward/return and NAT rules from validated IPv4 exceptions; empty and sample prefix nft syntax pass, default prefix rejected. compiled-lab.py exercises generated policy with isolated interface mapping: 13 paired TCP/UDP scenarios passed including VPN loss, CUSTOM exception, DIRECT, INTERNAL denial and cross-profile isolation; DNS drop counters verified. Existing security/lifecycle regression passed. Host routes/rules/nft unchanged, six services active. Compiler still needs local-network exception validation, per-service identity and transactional live executor; no production activation or four-profile Docker acceptance yet.

- Four-profile Docker preflight: docker-isolation-lab.sh created four real temporary internal networks and nonroot read-only cap-drop-all containers from local image. Each expected IPv4 subnet and absence of default route verified; all removed, rescue timer canceled. Host forwarding remained disabled, routes/rules/nft baseline unchanged, six services active, zero failed, exit0 9.68s. This is isolation/provisioning only, not live egress or full phase3 acceptance. Persistent manager, live routing, DNS and remaining software stack pending.

- manager-lab.py: isolated transaction prototype loads profiles and compiled guard, creates scoped route tables and source rules, verifies all four route lookups, injects failure and removes lab resources. Initial lookup failed because namespace forwarding disabled; backed up script and enabled forwarding only inside isolated namespace. Retest exit0, TRANSACTION_ROLLBACK_OK, host baseline unchanged, forwarding0, six services active, zero failed. Production executor, crash recovery and live Docker egress remain pending.

- Durable journal prototype: atomic fsync state, exclusive lock, dirty transaction detection and reverse-order replay tested successfully. No live network mutations. Production resource ownership and recovery integration pending. PostgreSQL 16 and Python venv package candidates available; not installed.


### 2026-12-30 — Phase 3 / aiagent only
- Temporary co-location pending DATA/NETOPS split. /opt/ariana-core Compose pinned digests, PostgreSQL 16.16 + dedicated n8n login, SCRAM TCP, n8n 3.7.7 readiness HTTP 200. Persistent volumes, Docker local logs 10m x3. Shared isolated loopback only, no published ports or egress. Forwarding remains off, VPN/DNS active.
- ariana-core.service enabled with Docker dependency. Daily 03:15 local ariana-core-backup.timer. /var/backups/ariana/core custom dump SHA256 OK, restored into disposable offline PostgreSQL, 424 migrations on both. Database only, encryption key separate. Retention, offsite recovery and reboot acceptance outstanding.
- /opt/ariana-mcp venv, MCP 1.30.0 pip check, stdio initialize/list/readiness passed with DynamicUser + PrivateNetwork. No equipment tools. Python runner not installed inside n8n; plan separate runner. Container route manager, fail-closed recovery, DIRECT encrypted DNS and panel controls remain pending. Jobs uobocpz6sx n7wqzoz7qr amm51n90uw vjk5ldlkc1.

### 2026-12-30 — aiagent / Phase 3
- Matching external runners 3.7.7 deployed. Python 3.13.18 and JS launchers registered with broker. No workflow execution test yet. Private root-only Unix socket readiness OK.
- Nginx HTTP-01 only on port 80. Let's Encrypt certificate for n8n.erfan-rajaee.ir valid until 2027-03-30. Renewal timer and reload hook enabled. Verified TLS locally, 403 on / and /rest/settings, 404 on HTTP root. No upstream connected to public listener pending explicit management CIDR, trusted proxy configuration and owner setup. Other subdomains unnecessary now.
- Termalin jobs g80c4e6uzz, i9z9fhp1ax, 1mtqv486nv.

### 2026-12-30 — Private owner onboarding over HTTPS
Removed blanket 403. No source IP allowlist. Nginx Basic authentication gates all requests including setup, with request throttling, fixed forwarded headers and Unix socket upstream. Anonymous checks 401 on editor, settings and owner setup, authenticated editor 200. Owner registration and MFA pending. Gate also covers webhooks. No credentials committed.

### 2026-12-30 — aiagent core checks
One password-bearing user, MFA not enrolled. Post-registration database dump checksum OK. Certbot simulated renewal succeeded (oph7kzdeip). Enabled ariana-core-check.timer every two minutes. Checks container status, DB and n8n health, DB network mode, Unix socket readiness, unauthenticated HTTPS 401, certificate lifetime and backup freshness. Existing container restart only on nonzero exit while core active, capped once per service per 30 minutes. Healthy path passed. No live fault injection, reboot or workflow test. No IP allowlist.

### 2026-12-30 — Phase 3 local software checklist
Docker/Compose, PostgreSQL, n8n, Python, MCP stdio readiness, persistent volumes, local backup, bounded logs, systemd and service checks verified on aiagent. No active workflows. Job oho9yjq6ze: SIGKILL exit 137, scheduled check restarted existing runner in 59s, both launchers registered. Initial checker reported failure even after recovery. Updated check-core to wait for both registrations and repeated live kill with immediate systemd check: RUNNERS_REGISTERED and CORE_CHECK_OK. Cleared test cooldown. DB and editor remained running. Job k2dcr1rh27: new dump checksum and isolated tmpfs PostgreSQL restore passed (212 public tables, 424 migrations, one password-bearing account, zero workflows). MCP isolated smoke test passed.
Scope: core software only. No host reboot, DB fault injection, off-host/key recovery or end-to-end workflow tested. No external container egress. Profile recovery/kill switch remains separate network work. MFA not enrolled. Panel route selector deferred.

### 2026-12-30 — Phase 4 / aiagent only
1. Ubuntu management VM and local recovery baseline available. SSH/firewall hardening and separate backup target remain open.
2. OpenVPN, scoped DNS, watchdog and reconnect checks passed in their tested scope. Authenticated API and production container routing remain open.
3. Isolated PostgreSQL/n8n and runners, Python MCP readiness, local backup restore and live runner recovery tested. MFA, offsite recovery and workflow integration outstanding.
4. Deployed /opt/ariana-netops, pyvmomi 9.1.2.0 (job wyvd7pvg1n). Static non-login ariana-monitor fixed D-Bus failure with DynamicUser. Journal supplementary group only in service. No network sockets except AF_UNIX and AF_NETLINK. Timer every five minutes. Atomic mode 0600 /var/lib/ariana-netops/current.json. 13 local command checks returned zero including route, neighbor and VPN state, log metadata only. Four offline tests passed. No remote device authorized or contacted. Linux/SSH gateway, RouterOS HTTPS REST and VMware inventory adapters remain unvalidated on hardware. No active internet/gateway tests, VM control, device credentials or remote registry entries. Remote acceptance requires separately authorized targets and read-only credentials. Phase 4 remains open.

### Phase 4 pilot
ESXi deferred. Direct routes via ens160. Linux SSH and RouterOS SSH TCP reachable. API-SSL TCP reachable but TLS handshake failed. Gateway WinBox TCP reachable only tested on supplied port. No device logins or changes. Separate Ed25519 keys generated on aiagent, host trust and read-only users pending. Manual SSH pilot tested with mocks, disabled without verified credentials. Gateway SSH port unknown. Local collector still isolated. GitHub example uses documentation addresses.

Phase 4 enrollment prep: CentOS 7 and both RouterOS devices use SSH 1010. Corrected RouterOS API 1013 and API-SSL 1014 per operator. Prior TLS test targeted the plain port. Gateway added to manual adapter. Three dedicated public key fingerprints checked locally. Device installation, host fingerprint verification and authenticated tests pending. No API access requested.

Phase 4: operator reported enrollment commands run. Linux and L2TP presented unverified SSH host keys. Gateway SSH refused TCP connection. No trust entries added, no authentication attempted. Awaiting independent fingerprints and gateway SSH status.

Phase 4 recheck: SSH reachable on all three devices. Both router client fingerprints match, host fingerprints pending. CIS1 ED25519 host key differs from console output. No keys trusted or logins attempted.

Phase 4: corrected CIS1 console fingerprint matched and pinned. Public key login successful, off-list id denied. Nine scoped SSH checks via isolated ariana-cis1.service with per-target credentials and five-minute timer. VPN status derived from running services. Remote journal unavailable. kdump failed on target, no changes made there. Both RouterOS host fingerprints pending.

### Phase 4 — scoped acceptance
Both router RSA keys matched previous observations, pinned via authorized TOFU. Read-only SSH authenticated via aiagent. Separate dynamic identities and per-device credentials. Both timer instances enabled at five-minute intervals. Repeated polls confirmed increasing Ethernet counters, active default routes (two on L2TP, one on gateway), CPU, RAM, interface, address, NAT/filter and ARP counts. Fixed initial stats parsing. CIS1 and local checks passed, no failed aiagent units. No router config changes. Passive monitoring does not verify end-to-end Internet. ESXi deferred. CIS1 journal unavailable and kdump previously failed.
Deployment: copy netops/pilot.example.py as pilot.py with local addresses. Each ariana-router@NAME.service needs a service drop-in with IPAddressAllow set to that target /32 and root-owned NAME and known_hosts credentials. State under /var/lib/ariana-router-NAME/current.json. No secrets committed.

### Phase 5 — scoped acceptance
- [x] 1. Ubuntu VM, network and local backups. SSH/firewall review and independent backups remain open.
- [x] 2. OpenVPN, scoped DNS and watchdog. Authenticated API, production egress and network-only failure recovery pending.
- [x] 3. Isolated core, database restore and runner recovery verified. MFA and offsite recovery pending.
- [x] 4. Four monitored systems incl. aiagent. Router host keys pinned by TOFU. CIS1 journal unavailable, kdump failed. ESXi deferred.
- [x] 5. MCP stdio on demand via /opt/ariana-mcp/launch as dedicated non-login ariana-mcp user. Administrator starts fixed launcher. No network, root shell or SSH credentials in server. Per-session snapshots, reconnect for newer data. Reject data older than 600s, runtime 540s, four-second tool wait. Linux load averages, not CPU percent. Local check event metadata only. Request tools default to preview. Explicit preview=false stores pending JSON under /var/lib/ariana-mcp-requests for manual review only. No execution worker. VMware calls explicitly report not enrolled.
- Tests: launch --test passed all 15 contracts and three access denials with separate test queue. venv/bin/python verify.py exercised production launcher with four real snapshots. No external API or n8n binding yet.

### Phase 6 — limited diagnostics
On-demand bridge on aiagent. GPT-4.1-mini Responses tool calls limited to run_diagnostic/check_network for four aliases. Only aggregate route and failure counts leave host. API worker separate UID via VPN table with prohibit fallback, IPv4 only. 4 calls/min and 20 calls/rolling day, two per live run. Host-bound systemd credential. No model access to shell, change queue or keys. n8n workflow imported and published (job lvhz9b88l1). Local real MCP to n8n tests returned review for CIS1 and ok for gateway. Core check and post-deploy backup passed. API transport returned 401 without auth. PostgreSQL 16 compatibility warning. Encrypted credential absent at verification. Live GPT test pending. Only fixed diagnostic requests supported.

### Phase 6 — credential and live verification
Encrypted credential confirmed. OpenAI Responses returned HTTP 429 credit_balance_exhausted, including after reported top-up and delayed retry. Live chain stopped before model output. No automatic retries remain. Real local MCP to n8n retests: CIS1 review, L2TP ok. Four synthetic protocol tests passed including device and action rejection. Sanitized error reporting deployed. Phase remains open until successful paid API calls and verified workflow receipts.

### Phase 6 local mode
/opt/ariana-gpt/local.py 'وضعیت cis1' 'شبکه gateway' accepts fixed Persian/English patterns. No model or key access. Seven real MCP and n8n round trips on four devices, 3 rejected commands, API usage counter unchanged. Workflow receives only run ID and route/failed-unit summary. Live GPT deferred per user.

### Phase 7 — Telegram local mode
Dedicated VPN-only UID and verified TLS using the local VPN resolver. Private messages only, numeric admin ID check, encrypted systemd credential, fixed read-only command broker, 1000-entry local history and expiring manual review confirmation. No changes executed. Four local handler tests verified live MCP and n8n. Unauthorized, group, invalid input and replay tests passed. OpenAI usage unchanged. Public Telegram endpoint reachable. Bot disabled by missing credential condition until /opt/ariana-telegram/set-token installs telegram.cred. Path watcher enabled. getMe, polling and real Telegram replies not yet verified.

Phase 7 live checks: getMe succeeded. Registered admin was bot ID, private management commands denied. Pairing expired without credential update. Added private self ID lookup for this setup state and local root-only set-admin. Awaiting successful personal account authorization and /status delivery. No OpenAI calls.

Phase 7 local acceptance: private ID reply confirmed, corrected personal admin enrolled. Live outbound Telegram test accepted. Inbound authorized diagnostic completed through MCP and n8n with verified response followed by Telegram delivery acknowledgement. No OpenAI calls. Manual review only, no privileged changes. Telegram acceptance is not a read receipt.

### Phase 8 — operating panel
HTTPS ai.erfan-rajaee.ir with separate login, one-hour server sessions, admin and viewers. Live snapshots for four systems, service checks, network, tunnels, alerts, local diagnostics, panel task log, route approval queue and JSON report. VMware deferred. Use root-only initial secret on host and change via Users. Nginx template uses documentation IP.
Live HTTPS tests: denied anonymous and viewer writes, temporary viewer removed, replay denied, local CIS1 query verified. Applied internal, custom /32, direct and VPN policies on GPT UID and checked kernel routes, restored VPN. Telegram remains on VPN. No paid calls. Only new IPv4 lookups for those two service UIDs covered. Existing connections and DNS unchanged. Isolated n8n stack and fixed management paths do not support independent switch yet. No reboot test. Navigation generated for 13 views with sample data, no visual browser validation. Job fi0dq2399i.

### Phase 8 acceptance — aiagent
- Isolated Docker storage and runner networks. Separate slirp4netns IPv4 egress for n8n and combined JS/Python runners, source-based rules and scoped NAT, forwarding stays off. DNS file dns8.conf points to 1.1.1.1. Host addresses in egress.example require deployment-specific substitution. Panel changes affect new flows. Custom route lookup verified, standalone HTTPS to 1.1.1.1 via direct path failed TLS; direct example.com returned 200. No TLS bypass.
- Added timed approval for backup, core check and four inventory refreshes. Backup/check applied successfully. Production browser navigation tested in headless Chromium at 390 and 1440 across 13 pages before and after reboot. Initial lab mount propagation caused temporary cgroup/securityfs failures. Remounted, isolated TAP units with private mount propagation and verified both mounts after reboot. Early DNS check failed then recovered.
- Reboot confirmed by changed boot ID. n8n internal blocked, runner VPN HTTPS 200. Both restored to original internal-only policy after tests. Telegram/GPT remain VPN. Core health and MCP to n8n verified. Backups /var/backups/ariana/phase8b, local rollback script /opt/ariana-core/rollback8. Jobs a170kox1cn, 907ixdjffg, xnxkxk88s8. ESXi and paid GPT still deferred.
### Phase 9 — local monitoring
Enabled ariana-watch.timer (~60 seconds after completion), existing remote snapshots every five minutes, stale threshold 600s. Monitor systemd/Docker, tunnel, resolver, Telegram-path HTTPS, route state, Linux and RouterOS metrics, local repeated error signatures, and daily summary at first sample after 09:00 Tehran. Rule-based findings, no GPT. CIS1 load average only, no remote journals. Gateway route and interface evidence is passive. No destructive tests.
Live test: disposable failed unit then success, duplicate suppression verified. Telegram accepted initial incident, daily report, test failure and recovery, queue 4/4. Chromium 390 and 1440 verified active and resolved states and daily report on authenticated panel. Temporary unit removed. CIS1 kdump remains failed. Telegram outage queues delivery. No automatic remediation.
## Phase 10 — controlled recovery on aiagent (2026-12-30)

Root-owned /opt/ariana-repair/engine (0700), private /var/lib/ariana-repair (0700), systemd units under /etc/systemd/system. Enable ariana-repair.timer and ariana-diagnostic.timer. The former checks failed collectors and the local diagnostic every minute with active timer required, one repair attempt per unit per 30 minutes. Intentional stops are ignored. The latter runs a fixed MCP diagnostic with n8n acknowledgement every 15 minutes. A retry is a fresh diagnostic, never replay of arbitrary business workflows. Stop ariana-repair.timer to suspend automatic repairs. Panel approval is limited to failed ariana-tg in production. Review the exact command and state before approval. Inspect actions.db for outcomes. No arbitrary commands, remote changes or model calls.

Live evidence: isolated loopback faults recovered automatically and after explicit approval #14 (HTTP 200). Immediate repeat suppressed. Rejection, replay, altered/missing command and unauthorized unit refused. Temporary units removed and ports closed. Injected diagnostic unit failure before workflow submission, removed override, started repair cycle, verified auto recovery and N8N_VERIFIED ok. CORE_CHECK_OK. Chromium 390 and 1440 widths. No production outage injected. Stop-on-check-failure rollback applies only to test units. Production failure requires inspection.