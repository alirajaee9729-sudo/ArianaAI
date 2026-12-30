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
