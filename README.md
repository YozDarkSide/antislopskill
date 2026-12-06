![anti-slop.skill banner](assets/antislop-banner.svg)

# anti-slop

Dibuat oleh **Alwi Mubrom** ([`@YozDarkSide`](https://github.com/YozDarkSide)).

**Language / Bahasa:** [Bahasa Indonesia](#bahasa-indonesia) · [English](#english)

---

<a id="bahasa-indonesia"></a>

## Bahasa Indonesia

`anti-slop` adalah paket skill lintas agen AI untuk **Antigravity**, **Claude** (Claude Code & Claude.ai), dan **GPT** (Codex CLI & ChatGPT) yang memaksa AI bekerja seperti desainer, penulis, dan programmer manusia beneran. Tidak ada template pasaran, tidak ada bahasa kaku khas robot, dan tidak ada kode bertele-tele yang belum dites.

### Kenapa Skill Ini Dibuat?

Secara bawaan, banyak agen AI punya tiga kebiasaan buruk saat diberi tugas:
1. **Desain seragam**: meniru gaya situs SaaS populer (gradien gelap, kartu bento tiga kolom, angka statistik palsu, tombol bertumpuk) padahal tidak diminta.
2. **Tulisan terasa buatan mesin**: pakai kata sambung klise, kalimat yang panjangnya seragam semua, dan gaya bahasa kaku seperti makalah.
3. **Kode panjang dan berisiko**: bikin class berlapis untuk hal sederhana, nambah fitur yang tidak diminta, pakai sintaks lawas, tidak mengetes hasil akhirnya, lalu meninggalkan sampah `__pycache__` atau file log.

Skill ini mengunci perilaku agen lewat kombinasi instruksi `SKILL.md`, panduan referensi terperinci, dan dua script audit lokal.

---

### Tiga Pilar Aturan

#### 1. Anti-Slop Desain

![Preview Before After Anti-Slop Desain](assets/preview-design.png)

Agen wajib membangun tampilan dari nol berdasarkan kebutuhan nyata pengguna, bukan meniru situs lain.

- **Tanpa referensi luar**: dilarang membuka, menyalin, atau meniru gaya dari situs, UI kit, atau produk tertentu ("ala Linear", "mirip Stripe", dan sejenisnya).
- **Sederhana dan tenang**: utamakan ruang kosong yang lega, hierarki ukuran huruf yang jelas, dan alur kerja yang langsung masuk akal.
- **Batasi palet dan komponen**: cukup 1 warna latar, 1 warna permukaan kartu, 1 warna teks utama, 1 teks sekunder, dan 1 warna aksen.
- **Hanya bangun yang diminta**: tidak boleh menyelipkan badge hiasan, angka metrik fiktif, kartu fitur tambahan, atau animasi ramai yang tidak pernah diminta pengguna.
- **Alur kerja desain** (detail ada di [skills/anti-slop/references/design-rules.md](skills/anti-slop/references/design-rules.md)):
  1. Catat daftar layar, input, dan tombol yang diminta pengguna.
  2. Tentukan satu titik fokus utama di setiap layar.
  3. Susun tata letak dan jarak dulu sebelum memberi warna atau hiasan.
  4. Lakukan *cut pass*: hapus elemen apa pun yang kalau dibuang tidak merusak fungsi utama.

#### 2. Anti-Slop Teks

![Preview Before After Anti-Slop Teks](assets/preview-text.png)

Semua penjelasan atau draf tulisan harus terdengar hidup, langsung, dan enak dibaca oleh manusia, tetap sopan tanpa menggurui.

- **Bahasa ngobrol yang natural**: hindari gaya birokratis atau akademis kecuali pengguna memang meminta dokumen resmi. Sesuaikan ragam bahasa dengan gaya bicara pengguna.
- **Tulis ulang murni dari nol**: susun kalimat dengan kata-kata sendiri tanpa mengambil potongan frasa dari artikel atau dokumentasi luar, supaya tingkat kemiripan teks (*similarity*) tetap serendah mungkin (target jauh di bawah 10% pada pemeriksa seperti Turnitin).
- **Hapus sidik jari tulisan AI**:
  - Variasikan panjang kalimat secara tajam (*burstiness*): campur kalimat pendek 3–6 kata dengan kalimat penjelasan yang lebih panjang.
  - Jangan mengulang kata pembuka yang sama di tiga kalimat berturut-turut.
  - Dilarang memakai pola kontras klise seperti `Bukan hanya X, melainkan Y` atau `It's not just X, it's Y`.
  - Buang pembuka basa-basi (`Tentu, berikut adalah...`, `Di era digital saat ini...`) dan paragraf penutup (`Kesimpulannya...`). Langsung jawab ke inti, lalu berhenti saat poin sudah selesai.
- Daftar lengkap frasa terlarang Bahasa Indonesia & Inggris tersedia di [skills/anti-slop/references/text-rules.md](skills/anti-slop/references/text-rules.md).

#### 3. Anti-Slop Coding

![Preview Before After Anti-Slop Coding](assets/preview-code.png)

Kode harus dirancang sendiri, ramping, memakai versi terbaru, dan terbukti berjalan sebelum diserahkan ke pengguna.

- **Logika murni tanpa copas**: susun alur algoritma dan penanganan kasus tepi (*edge case*) sendiri sesuai konteks masalah.
- **Kunci cakupan (*strict scope lock*)**: ubah atau tambah HANYA bagian yang diminta. Dilarang merapikan kode lain yang tidak disentuh, menambah fitur inisiatif sendiri, atau membuat file baru di luar tugas. Jika melihat peluang perbaikan atau bug di luar permintaan, tanyakan persetujuan pengguna terlebih dahulu sebelum menyentuhnya.
- **Sederhanakan logika**: pecah percabangan bersarang dengan *early return*, ganti blok berulang menjadi tabel data atau fungsi kecil, dan hindari pembuatan class/abstraksi berlebihan tanpa menghilangkan fungsi yang diminta.
- **Standar versi terbaru**: gunakan sintaks modern dan API aktif (misalnya Python 3.12+ dengan `pathlib` dan *type hints*, JS/TS modern tanpa `var`, CSS Grid/Flex modern).
- **Wajib verifikasi nyata**: jalankan cek sintaks, *linter*, unit test, atau eksekusi program setelah edit terakhir untuk memastikan nol error dan nol bug. Jika lingkungan chat tidak memiliki terminal/eksekusi kode, beri tahu secara terbuka bagian mana yang belum bisa dijalankan.
- **Bebas cache setelah selesai**: jalankan Python dengan `python -B` dan bersihkan `__pycache__`, `.pyc`, `.pytest_cache`, `.ruff_cache`, `.mypy_cache`, serta log sementara sebelum menutup tugas. Aturan lengkap ada di [skills/anti-slop/references/coding-rules.md](skills/anti-slop/references/coding-rules.md).

---

### Referensi Script Bawaan

Skill ini menyertakan dua script Python (tanpa library eksternal, cukup Python 3.10+):

1. **`skills/anti-slop/scripts/audit_text.py`**: memeriksa draf teks atau Markdown (blok kode otomatis dilewati) dari frasa AI Indonesia/Inggris, pola kontras klise, pengulangan pembuka kalimat, dan panjang kalimat yang terlalu seragam.
   ```bash
   python -B skills/anti-slop/scripts/audit_text.py path/ke/draf.md
   ```
   - Exit code `0`: lolos (`PASS: no AI-slop patterns detected.`).
   - Exit code `1`: ditemukan pelanggaran lengkap dengan nomor kalimatnya.

2. **`skills/anti-slop/scripts/clean_cache.py`**: menghapus folder dan file cache hasil pengetesan (`__pycache__`, `*.pyc`, `*.pyo`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache`, `.parcel-cache`, `.turbo`, `.eslintcache`) tanpa menyentuh `.git`, `node_modules`, atau `.venv`.
   ```bash
   # Cek daftar cache dulu tanpa menghapus
   python -B skills/anti-slop/scripts/clean_cache.py . --dry-run

   # Hapus cache secara langsung
   python -B skills/anti-slop/scripts/clean_cache.py .
   ```

---

### Struktur Repository

```text
antislopskill/
├── assets/                          # Banner & gambar preview Before/After
├── plugin.json                      # Manifest plugin Antigravity (Always On)
├── rules/
│   └── AGENTS.md                    # Aturan otomatis aktif di tiap balasan plugin
├── skills/
│   └── anti-slop/                   # Folder skill standar (agentskills.io)
│       ├── SKILL.md                 # Instruksi utama 3 pilar
│       ├── references/
│       │   ├── design-rules.md      # Aturan desain orisinal & cut-pass checklist
│       │   ├── text-rules.md        # Aturan bahasa hidup & daftar kata terlarang (ID/EN)
│       │   └── coding-rules.md      # Aturan scope lock, simplifikasi, verifikasi, & cache
│       └── scripts/
│           ├── audit_text.py        # Script audit pola teks AI & variasi kalimat
│           └── clean_cache.py       # Script pembersih cache & artefak verifikasi
├── PORTABLE_SYSTEM_PROMPT.md        # Versi siap copas untuk Custom Instructions / CLAUDE.md / AGENTS.md
├── LICENSE                          # Lisensi MIT
└── README.md                        # Dokumentasi bilingual (ID & EN)
```

---

### Cara Pasang di Tiap Agen AI

#### 1. Antigravity
- **Sebagai Plugin Global (disarankan, otomatis menyala & tampil di menu Plugins)**: clone atau salin seluruh isi repo ini ke `~/.gemini/config/plugins/anti-slop/`.
- **Per project**: salin folder `skills/anti-slop/` ke `.agents/skills/anti-slop/` dan `rules/AGENTS.md` ke `.agents/rules/AGENTS.md` (atau `AGENTS.md` di root project).

#### 2. Claude (Claude Code & Claude.ai)
- **Claude Code (per project)**: taruh `skills/anti-slop/` di `.claude/skills/anti-slop/`.
- **Claude Code (global)**: taruh `skills/anti-slop/` di `~/.claude/skills/anti-slop/`. Untuk aturan teks dan coding yang selalu aktif di tiap giliran, salin isi [PORTABLE_SYSTEM_PROMPT.md](PORTABLE_SYSTEM_PROMPT.md) ke `CLAUDE.md`.
- **Claude.ai (Web/Desktop)**: kompres folder `skills/anti-slop/` menjadi `.zip`, lalu unggah lewat **Capabilities → Skills**. Untuk chat project biasa, tempel [PORTABLE_SYSTEM_PROMPT.md](PORTABLE_SYSTEM_PROMPT.md) ke **Project Instructions**.

#### 3. GPT (Codex CLI & ChatGPT)
- **OpenAI Codex CLI**: salin `skills/anti-slop/` ke `.agents/skills/anti-slop/` (project) atau `~/.agents/skills/anti-slop/` (global). Bisa juga memasukkan [PORTABLE_SYSTEM_PROMPT.md](PORTABLE_SYSTEM_PROMPT.md) ke `AGENTS.md`.
- **ChatGPT / Custom GPT**: tempel isi [PORTABLE_SYSTEM_PROMPT.md](PORTABLE_SYSTEM_PROMPT.md) ke **Custom Instructions** akun atau bagian **Instructions** di Custom GPT.

---

### Pembuat & Lisensi

Dikembangkan dan dipelihara oleh **Alwi Mubrom** ([`@YozDarkSide`](https://github.com/YozDarkSide)) di bawah [Lisensi MIT](LICENSE).

---

<a id="english"></a>

## English

`anti-slop` is a cross-agent skill package built for **Antigravity**, **Claude** (Claude Code & Claude.ai), and **GPT** (Codex CLI & ChatGPT). It forces AI agents to stop producing copy-paste SaaS layouts, stiff robotic prose, and bloated untested code.

### Why This Skill Exists

Left on default settings, AI agents usually fall into three predictable habits:
1. **Template-cloned UI**: copying dark purple gradients, 3-column bento grids, fake uptime metrics, and unrequested badges.
2. **Machine-sounding prose**: repeating textbook transitions, keeping every sentence roughly the same length, and padding replies with hollow intros and summaries.
3. **Bloated, unverified code**: building unnecessary classes, sneaking in unrequested features, leaning on outdated syntax, skipping real test execution, and leaving `__pycache__` or temporary logs behind.

This repository fixes those habits through a portable `SKILL.md` standard, detailed reference checklists, and two zero-dependency local audit scripts.

---

### The Three Core Pillars

#### 1. Anti-Slop Design

![Before After Anti-Slop Design Preview](assets/preview-design.png)

Every interface must be designed from first principles for the exact task requested, without borrowing from existing websites.

- **Zero external references**: never browse, clone, or draw inspiration from external websites, UI kits, or named products.
- **Simple and calm**: think like an independent human designer. Prioritize generous whitespace, clear typography scale, and clean alignment.
- **Restrained palette**: stick to 1 background, 1 surface, 1 primary ink, 1 muted text tone, and 1 accent color.
- **Only what was asked**: do not add decorative pills, fake stats, unrequested hero sections, or distracting animations.
- **Workflow** (full checklist in [skills/anti-slop/references/design-rules.md](skills/anti-slop/references/design-rules.md)):
  1. List only the views, inputs, and actions the user requested.
  2. Pick one clear focal point per screen.
  3. Lock layout structure and spacing before applying visual styling.
  4. Run a cut pass: delete any element whose removal does not break the requested function.

#### 2. Anti-Slop Text

![Before After Anti-Slop Text Preview](assets/preview-text.png)

All user-facing text should read like a real person talking directly to the reader: clear, warm, respectful, and never stiff.

- **Live conversational tone**: drop formal textbook phrasing unless the user explicitly asks for an academic or legal document. Match the user's language and register.
- **Written fresh from scratch**: express ideas in original phrasing without lifting wording from docs or articles, keeping text similarity minimal (targeting well under 10% on similarity checkers such as Turnitin).
- **Remove AI statistical fingerprints**:
  - Vary sentence length sharply (*burstiness*): mix short 3–6 word lines with longer 15–22 word thoughts.
  - Never start three consecutive sentences with the same word or bullet structure.
  - Ban contrast crutches such as `It's not just X, it's Y` or `Bukan hanya X, melainkan Y`.
  - Skip filler openers (`Certainly, here is...`) and wrap-up conclusions (`In summary...`). Start on the point and stop once it is made.
- Full banned phrase lists (English & Indonesian) live in [skills/anti-slop/references/text-rules.md](skills/anti-slop/references/text-rules.md).

#### 3. Anti-Slop Coding

![Before After Anti-Slop Coding Preview](assets/preview-code.png)

Code must be reasoned out independently, kept concise, written in current idioms, and verified before delivery.

- **Original logic**: design the algorithm and edge-case handling yourself rather than copying snippets from external sites.
- **Strict scope lock**: edit or add ONLY what the user requested. Never refactor untouched files, add bonus features, or make unrequested edits. If you spot a separate bug or worthwhile improvement, ask the user for approval first before changing it.
- **Simplify logic**: flatten deep nesting with early returns, collapse repeated branches into small lookup tables or helpers, and avoid speculative abstractions without losing any requested behavior.
- **Modern versions only**: use current stable syntax and APIs (such as Python 3.12+ with `pathlib` and type hints, modern ES/TS without `var`, modern CSS Grid/Flex).
- **Mandatory verification**: run syntax checks, type checks, linters, tests, or live execution after your final edit so you know it runs with zero bugs or errors. If your environment has no execution runtime, state honestly what was not run.
- **Zero cache left behind**: run Python with `python -B` and delete `__pycache__`, `.pyc`, `.pytest_cache`, `.ruff_cache`, `.mypy_cache`, and temp logs before finishing. Full protocol in [skills/anti-slop/references/coding-rules.md](skills/anti-slop/references/coding-rules.md).

---

### Included Scripts

Both scripts use Python's standard library only (Python 3.10+):

1. **`skills/anti-slop/scripts/audit_text.py`**: scans drafts or Markdown files (automatically ignoring fenced code blocks) for banned Indonesian/English AI phrases, contrast crutches, repeated sentence openers, and low burstiness.
   ```bash
   python -B skills/anti-slop/scripts/audit_text.py path/to/draft.md
   ```
   - Exit `0`: clean (`PASS: no AI-slop patterns detected.`).
   - Exit `1`: lists every flagged sentence and rule violation.

2. **`skills/anti-slop/scripts/clean_cache.py`**: removes leftover test/verification caches (`__pycache__`, `*.pyc`, `*.pyo`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache`, `.parcel-cache`, `.turbo`, `.eslintcache`) while skipping `.git`, `node_modules`, and `.venv`.
   ```bash
   # Preview targets without deleting
   python -B skills/anti-slop/scripts/clean_cache.py . --dry-run

   # Delete cache items
   python -B skills/anti-slop/scripts/clean_cache.py .
   ```

---

### Installation Guide

#### 1. Antigravity
- **Global Plugin (recommended, always on & visible in Plugins UI)**: clone or copy the entire repository into `~/.gemini/config/plugins/anti-slop/`.
- **Per project**: copy `skills/anti-slop/` into `.agents/skills/anti-slop/` and `rules/AGENTS.md` into `.agents/rules/AGENTS.md` (or `AGENTS.md` at your project root).

#### 2. Claude (Claude Code & Claude.ai)
- **Claude Code (project)**: copy `skills/anti-slop/` into `.claude/skills/anti-slop/`.
- **Claude Code (global)**: copy `skills/anti-slop/` into `~/.claude/skills/anti-slop/`, and add [PORTABLE_SYSTEM_PROMPT.md](PORTABLE_SYSTEM_PROMPT.md) to `CLAUDE.md` so prose and coding rules apply on every turn.
- **Claude.ai (Web/Desktop)**: zip the `skills/anti-slop/` folder and upload it under **Capabilities → Skills**, or paste [PORTABLE_SYSTEM_PROMPT.md](PORTABLE_SYSTEM_PROMPT.md) into **Project Instructions**.

#### 3. GPT (Codex CLI & ChatGPT)
- **OpenAI Codex CLI**: copy `skills/anti-slop/` into `.agents/skills/anti-slop/` or `~/.agents/skills/anti-slop/`, and optionally place [PORTABLE_SYSTEM_PROMPT.md](PORTABLE_SYSTEM_PROMPT.md) in `AGENTS.md`.
- **ChatGPT / Custom GPT**: paste [PORTABLE_SYSTEM_PROMPT.md](PORTABLE_SYSTEM_PROMPT.md) into **Custom Instructions** or your Custom GPT's **Instructions** box.

---

### Author & License

Created and maintained by **Alwi Mubrom** ([`@YozDarkSide`](https://github.com/YozDarkSide)) under the [MIT License](LICENSE).
