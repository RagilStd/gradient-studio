# Gradient Studio — Slide Design System

Template dan design system untuk presentasi 16:9 bergaya "modern creative pitch": latar abu terang, judul grotesk tebal huruf kapital, dan aksen gradien jingga → pink → biru. Pertama dipakai untuk deck **Riset Mira Headhunter Fiverr**.

![Semua layout](previews/all-layouts.png)

## Isi repo

| Folder / file | Isi |
| --- | --- |
| `tokens.json` | Warna, tipografi, spacing, radius, ukuran strip/band |
| `templates/deck.css` | Semua class bersama (strip, band, meta, title, rule, warn, pill, animasi) |
| `templates/layouts.html` | 10 layout siap salin. Buka di browser untuk melihat semuanya |
| `assets/decor/` | Hiasan blur: asterisk pink/kuning, sparkle pink/kuning, bunga pink |
| `assets/wordmarks/` | Contoh wordmark gradien (PITCH DECK, THANK YOU, MIRA HEADHUNTER) |
| `assets/numerals/` | Contoh angka/huruf gradien (A, B, C, 24+, 12, 04, 35%) |
| `assets/placeholder.png` | Placeholder gambar/screenshot |
| `tools/make_wordmark.py` | Generator wordmark & angka gradien sendiri |
| `previews/` | Render PNG tiap layout |

## Prinsip

- **Satu ide per slide.** Judul besar dulu, lalu paling banyak satu blok isi.
- **Gradien sebagai aksen, bukan latar.** Gradien hanya muncul di strip atas, band bawah, garis rule, wordmark, dan angka. Latar tetap abu terang.
- **Huruf kapital semua.** Seluruh slide pakai `text-transform: uppercase`. Tulis teks normal, CSS yang mengubahnya.
- **Hiasan blur sebagai titik fokus.** Maksimal dua hiasan per slide, diletakkan menempel di sudut gambar atau di ruang kosong, tidak di atas teks.
- **Screenshot asli, bukan foto stok.** Gambar diberi bingkai `surface-card` dengan sudut 16px.

## Warna

| Token | Hex | Dipakai untuk |
| --- | --- | --- |
| `surface` | `#F1F1F1` | Latar slide terang |
| `surface-card` | `#FBFBFA` | Bingkai screenshot & panel |
| `surface-inverse` | `#161616` | Slide statement gelap, kartu highlight |
| `ink` | `#1C1C1C` | Judul |
| `ink-body` | `#2A2A2A` | Lead & body |
| `ink-muted` | `#6B6B6B` | Catatan & sumber |
| `ink-meta` | `#8A8A8A` | Label meta di baris atas (dekoratif saja) |
| `accent-on-dark` | `#FF8AC8` | Eyebrow di slide gelap |
| `accent-title` | `#FF1493` | Judul berwarna (≥ 88px saja) |

**Gradien utama (8 stop, arah 90°):**
`#FFE9D6 0%` → `#FF7A1A 12%` → `#FF2222 28%` → `#FF1493 42%` → `#FF8AC8 56%` → `#A7A4EE 70%` → `#4F8EFF 85%` → `#F0F6FF 100%`

**Gradien angka (5 stop):** `#FF7A1A` → `#FF2222` → `#FF1493` → `#A7A4EE` → `#4F8EFF`

**Hiasan:** pink `#FF5CBE`, kuning `#FFDD48`, blur ±16px.

## Tipografi

| Style | Font | Ukuran / line-height | Berat | Tracking |
| --- | --- | --- | --- | --- |
| `title` | Inter Tight | 120 / 0.95 | 700 | −6px |
| `big` | Inter Tight | 88 / 1.0 | 700 | −4px |
| `heading` (h3) | Inter Tight | 40 / 1.05 | 700 | −1px |
| `lead` | Inter | 28 / 1.3 | 400 | 0 |
| `body` | Inter | 24 / 1.32 | 400 | 0 |
| `meta` | Inter | 24 / 1.2 | 400 | −0.5px |

Font dari Google Fonts:
`https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500..800&family=Inter:wght@400;500;600&display=swap`

Wordmark dan angka gradien dibuat sebagai **PNG**, bukan teks CSS, supaya tampil sama di PowerPoint, PDF, dan Claude Slides. Pakai `tools/make_wordmark.py`.

## Grid & struktur slide

- Kanvas **1920 × 1080**, margin **128px** di semua sisi.
- **Strip** gradien 14px di tepi atas setiap slide.
- **Meta bar** di y = 32px: dua label kiri, satu label kanan, 24px abu.
- **Band** gradien 98px di tepi bawah (y = 982px). Dipakai di slide isi, tidak di cover dan penutup.
- Wordmark besar di cover/penutup: x = 40, y = 812, lebar 1840px.

## Komponen (class di `deck.css`)

| Class | Fungsi |
| --- | --- |
| `.strip`, `.band` | Strip atas & band bawah bergradien |
| `.meta` + `.m` / `.mr` | Baris label atas (kiri / kanan) |
| `.title`, `.big`, `.h` | Judul 120px, pernyataan 88px, heading 40px |
| `.lead`, `.sub`, `.t`, `.note` | Teks lead, subjudul cover, body, catatan |
| `.rule` | Garis gradien 3px pemisah item |
| `.shot` | Bingkai screenshot (`surface-card`, radius 16) |
| `.warn` | Kartu gelap untuk highlight atau peringatan |
| `.pill` | Pill kata kunci di slide gelap |
| `.deco` | Hiasan blur (posisi absolut) |
| `.steps` | Daftar bernomor 24px |
| `.rise` | Animasi masuk (fade + naik 24px), atur urutan dengan `--i` |

## Layout (`templates/layouts.html`)

| # | Layout | Kapan dipakai |
| --- | --- | --- |
| 01 | Cover | Judul, subjudul, dua label kanan, wordmark gradien besar |
| 02 | Split | Gambar + kartu gelap di kiri, judul dan daftar bergaris di kanan |
| 03 | Steps | 4 langkah berjajar + panel gambar lebar |
| 04 | Big number | Satu angka gradien besar + dua kondisi |
| 05 | Grid 2×2 | Empat poin + hiasan besar |
| 06 | Stats + images | Empat angka gradien + dua gambar bertumpuk |
| 07 | Options A/B/C | Tiga pilihan rata tengah, tinggi judul & teks disamakan |
| 08 | Process 5 | Lima langkah berulang |
| 09 | Statement (dark) | Satu pernyataan besar, kutipan, pill |
| 10 | Closing | Kalimat penutup + wordmark THANK YOU |

## Cara pakai

**Di Claude (Slides):** minta "buat deck pakai design system Gradient Studio". Kalau design system ini sudah tersimpan di akun Claude-mu, Claude akan mengambil token dan aturannya dari sana.

**Manual (HTML):** salin `templates/deck.css` dan section yang dibutuhkan dari `layouts.html`. Ganti path gambar ke asset kamu.

**PowerPoint / Canva / Figma:** pakai tabel warna & tipografi di atas, impor PNG dari `assets/`, dan buat strip/band sebagai persegi panjang bergradien 8 stop.

**Wordmark atau angka baru:**

```bash
pip install pillow
python3 tools/make_wordmark.py "JUDUL BARU" assets/wordmarks/judul-baru.png
python3 tools/make_wordmark.py "48%" assets/numerals/48pct.png --short --size 260 --tracking -0.04
```

Script default memakai Inter Display Black. Kalau font itu tidak ada di komputermu, unduh Inter dari rsms.me/inter atau berikan font tebal lain lewat `--font`.

## Do & don't

- ✅ Satu warna judul per slide. Pakai `accent-title` hanya untuk cover.
- ✅ Kolom yang sejajar diberi `min-height` pada judul dan teks supaya garis bawahnya rata.
- ✅ Screenshot di-crop rapat, hanya bagian yang dibahas.
- ❌ Jangan taruh teks body di atas gradien atau di atas hiasan blur.
- ❌ Jangan pakai `ink-meta` atau `accent-title` untuk teks isi: kontrasnya di bawah 4.5:1.
- ❌ Jangan lebih dari dua hiasan per slide.

## Kredit

Arah visual terinspirasi dari template Canva "Abu-Abu Modern Pitch Deck Bisnis Kreatif". Foto stok dari template itu tidak disertakan. Semua aset di repo ini (hiasan, wordmark, angka) dibuat ulang dengan `tools/make_wordmark.py` dan Pillow.
