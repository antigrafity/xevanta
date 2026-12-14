# Xevanta Technologies: Panduan Generate Gambar Website (Ilustrasi)

Semua gambar website memakai **gaya ilustrasi**, bukan foto. Foto lama tidak dihapus dan disimpan di `archive/photos/`.

## Cara pakai

1. Copy satu blok **Prompt** di bawah, lalu paste ke image generator (ChatGPT/DALL·E, Gemini, Firefly, Leonardo, Ideogram, Flux). Untuk Midjourney pakai blok **Midjourney**.
2. Crop/resize hasilnya ke ukuran yang tertulis, lalu simpan dengan nama file yang sama ke `site/assets/img/`.
3. Jalankan `python3 build.py` di folder `site/`, lalu push ke GitHub. Vercel otomatis deploy.

Slot yang gambarnya belum ada tetap memakai tampilan ikon. Gambar bisa ditambah satu per satu.
Generate semua gambar dalam satu sesi supaya gaya ilustrasinya seragam.

## Aturan wajib

| No | Aturan |
|----|--------|
| 1 | Harus ilustrasi. Bukan foto dan bukan render 3D yang terlihat nyata. |
| 2 | Tidak ada wajah, orang, karakter, atau siluet orang. |
| 3 | Tidak ada layar yang menampilkan software atau dashboard. Layar cukup berupa bidang gelap polos. |
| 4 | Tidak ada teks, logo, merek, label, sertifikat, badge, atau bendera. |
| 5 | Tidak ada nuansa militer, senjata, atau pengintaian. |
| 6 | Produk generik yang sesuai kategori yang dijual: radio, modul RF, antena, konektor, lensa, modul kamera, sensor, dan komponen elektronik. |

## Palet warna

| Peran | Hex |
|------|-----|
| Navy gelap (latar) | `#050c26` / `#0b1a4a` |
| Biru utama | `#1a63d6` |
| Biru terang | `#2f86ff` |
| Aksen cyan | `#5cc8ff` |

## ⭐ PROMPT SIAP TEMPEL

---

### PRIORITAS 1 — PRODUK

#### `product-radio.webp` · 1500 × 1200 px · rasio 5:4

**Prompt**
```
An illustrated set of radio communication hardware: a simplified two-way radio with a blank dark display, a small circuit board module, a short antenna, a few coaxial connectors and a coiled cable, arranged with generous spacing on a dark navy background. Centered composition with about 15% empty margin on every side. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. Image format: landscape 5:4. Do not include any people, human faces, characters, hands, or silhouettes of people. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be a plain dark shape. Do not include any text, letters, logos, brand names, labels, certificates, badges, flags, or watermarks. Do not include anything military, weapons, or surveillance of people. Not a photograph, no photorealism.
```

<details><summary>Midjourney</summary>

```
An illustrated set of radio communication hardware: a simplified two-way radio with a blank dark display, a small circuit board module, a short antenna, a few coaxial connectors and a coiled cable, arranged with generous spacing on a dark navy background. Centered composition with about 15% empty margin on every side. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. --ar 5:4 --no people, face, character, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, badge, flag, military, weapon, surveillance, photo, photorealistic
```

</details>

#### `product-radio-detail-1.webp` · 800 × 500 px · rasio 16:10

**Prompt**
```
A close-up illustration of a stylized radio frequency circuit board with a metal shielding cover and a gold connector, simple geometric components, dark navy background. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. Image format: wide landscape 16:10. Do not include any people, human faces, characters, hands, or silhouettes of people. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be a plain dark shape. Do not include any text, letters, logos, brand names, labels, certificates, badges, flags, or watermarks. Do not include anything military, weapons, or surveillance of people. Not a photograph, no photorealism.
```

<details><summary>Midjourney</summary>

```
A close-up illustration of a stylized radio frequency circuit board with a metal shielding cover and a gold connector, simple geometric components, dark navy background. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. --ar 16:10 --no people, face, character, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, badge, flag, military, weapon, surveillance, photo, photorealistic
```

</details>

#### `product-radio-detail-2.webp` · 800 × 500 px · rasio 16:10

**Prompt**
```
An illustration of several stylized coaxial connectors and antenna bases standing in a neat row, gold and silver tones, dark navy background. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. Image format: wide landscape 16:10. Do not include any people, human faces, characters, hands, or silhouettes of people. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be a plain dark shape. Do not include any text, letters, logos, brand names, labels, certificates, badges, flags, or watermarks. Do not include anything military, weapons, or surveillance of people. Not a photograph, no photorealism.
```

<details><summary>Midjourney</summary>

```
An illustration of several stylized coaxial connectors and antenna bases standing in a neat row, gold and silver tones, dark navy background. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. --ar 16:10 --no people, face, character, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, badge, flag, military, weapon, surveillance, photo, photorealistic
```

</details>

#### `product-imaging.webp` · 1500 × 1200 px · rasio 5:4

**Prompt**
```
An illustrated set of optical imaging components: a simplified cube-shaped industrial camera body with no screen, two camera lenses of different sizes, a small camera module with a sensor and a mounting bracket, arranged with generous spacing on a dark navy background. Centered composition with about 15% empty margin on every side. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. Image format: landscape 5:4. Do not include any people, human faces, characters, hands, or silhouettes of people. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be a plain dark shape. Do not include any text, letters, logos, brand names, labels, certificates, badges, flags, or watermarks. Do not include anything military, weapons, or surveillance of people. Not a photograph, no photorealism.
```

<details><summary>Midjourney</summary>

```
An illustrated set of optical imaging components: a simplified cube-shaped industrial camera body with no screen, two camera lenses of different sizes, a small camera module with a sensor and a mounting bracket, arranged with generous spacing on a dark navy background. Centered composition with about 15% empty margin on every side. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. --ar 5:4 --no people, face, character, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, badge, flag, military, weapon, surveillance, photo, photorealistic
```

</details>

#### `product-imaging-detail-1.webp` · 800 × 500 px · rasio 16:10

**Prompt**
```
A close-up illustration of a stylized camera lens front with concentric rings and blue-cyan glass reflections, dark navy background. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. Image format: wide landscape 16:10. Do not include any people, human faces, characters, hands, or silhouettes of people. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be a plain dark shape. Do not include any text, letters, logos, brand names, labels, certificates, badges, flags, or watermarks. Do not include anything military, weapons, or surveillance of people. Not a photograph, no photorealism.
```

<details><summary>Midjourney</summary>

```
A close-up illustration of a stylized camera lens front with concentric rings and blue-cyan glass reflections, dark navy background. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. --ar 16:10 --no people, face, character, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, badge, flag, military, weapon, surveillance, photo, photorealistic
```

</details>

#### `product-imaging-detail-2.webp` · 800 × 500 px · rasio 16:10

**Prompt**
```
An illustration of a stylized image sensor chip on a small circuit board, with a glossy blue sensor surface, dark navy background. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. Image format: wide landscape 16:10. Do not include any people, human faces, characters, hands, or silhouettes of people. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be a plain dark shape. Do not include any text, letters, logos, brand names, labels, certificates, badges, flags, or watermarks. Do not include anything military, weapons, or surveillance of people. Not a photograph, no photorealism.
```

<details><summary>Midjourney</summary>

```
An illustration of a stylized image sensor chip on a small circuit board, with a glossy blue sensor surface, dark navy background. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. --ar 16:10 --no people, face, character, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, badge, flag, military, weapon, surveillance, photo, photorealistic
```

</details>

#### `product-general.webp` · 1500 × 1200 px · rasio 5:4

**Prompt**
```
An illustrated assortment of electronic components: microchips, a small circuit board, a compact power supply module, terminal blocks and connectors, laid out in a clean grid with even spacing on a dark navy background. Centered with about 15% empty margin on every side. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. Image format: landscape 5:4. Do not include any people, human faces, characters, hands, or silhouettes of people. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be a plain dark shape. Do not include any text, letters, logos, brand names, labels, certificates, badges, flags, or watermarks. Do not include anything military, weapons, or surveillance of people. Not a photograph, no photorealism.
```

<details><summary>Midjourney</summary>

```
An illustrated assortment of electronic components: microchips, a small circuit board, a compact power supply module, terminal blocks and connectors, laid out in a clean grid with even spacing on a dark navy background. Centered with about 15% empty margin on every side. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. --ar 5:4 --no people, face, character, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, badge, flag, military, weapon, surveillance, photo, photorealistic
```

</details>

#### `product-general-detail-1.webp` · 800 × 500 px · rasio 16:10

**Prompt**
```
An illustration of several stylized black microchips with silver pins arranged diagonally, dark navy background. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. Image format: wide landscape 16:10. Do not include any people, human faces, characters, hands, or silhouettes of people. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be a plain dark shape. Do not include any text, letters, logos, brand names, labels, certificates, badges, flags, or watermarks. Do not include anything military, weapons, or surveillance of people. Not a photograph, no photorealism.
```

<details><summary>Midjourney</summary>

```
An illustration of several stylized black microchips with silver pins arranged diagonally, dark navy background. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. --ar 16:10 --no people, face, character, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, badge, flag, military, weapon, surveillance, photo, photorealistic
```

</details>

#### `product-general-detail-2.webp` · 800 × 500 px · rasio 16:10

**Prompt**
```
An illustration of a stylized industrial electronic module on a mounting rail with terminal blocks and neat wires, grey and blue tones, no screens, dark navy background. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. Image format: wide landscape 16:10. Do not include any people, human faces, characters, hands, or silhouettes of people. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be a plain dark shape. Do not include any text, letters, logos, brand names, labels, certificates, badges, flags, or watermarks. Do not include anything military, weapons, or surveillance of people. Not a photograph, no photorealism.
```

<details><summary>Midjourney</summary>

```
An illustration of a stylized industrial electronic module on a mounting rail with terminal blocks and neat wires, grey and blue tones, no screens, dark navy background. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. --ar 16:10 --no people, face, character, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, badge, flag, military, weapon, surveillance, photo, photorealistic
```

</details>

---

### PRIORITAS 2 — HERO

#### `hero-home.webp` · 1920 × 1080 px · rasio 16:9

**Prompt**
```
A wide illustration of technology hardware floating in deep navy space: a radio antenna, a camera lens and a circuit board module arranged in a gentle arc in the right third of the frame, connected by thin glowing blue signal lines with small dots. The left half of the frame is empty, plain deep navy, reserved for text. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. Image format: wide landscape 16:9. Do not include any people, human faces, characters, hands, or silhouettes of people. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be a plain dark shape. Do not include any text, letters, logos, brand names, labels, certificates, badges, flags, or watermarks. Do not include anything military, weapons, or surveillance of people. Not a photograph, no photorealism.
```

<details><summary>Midjourney</summary>

```
A wide illustration of technology hardware floating in deep navy space: a radio antenna, a camera lens and a circuit board module arranged in a gentle arc in the right third of the frame, connected by thin glowing blue signal lines with small dots. The left half of the frame is empty, plain deep navy, reserved for text. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. --ar 16:9 --no people, face, character, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, badge, flag, military, weapon, surveillance, photo, photorealistic
```

</details>

#### `hero-offerings.webp` · 1920 × 640 px · rasio 3:1

**Prompt**
```
A wide panoramic illustration of neatly arranged electronic components, connectors and camera lenses. All objects are on the right side; the left side fades into empty, plain deep navy reserved for text. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. Image format: ultra-wide panoramic banner 3:1. Do not include any people, human faces, characters, hands, or silhouettes of people. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be a plain dark shape. Do not include any text, letters, logos, brand names, labels, certificates, badges, flags, or watermarks. Do not include anything military, weapons, or surveillance of people. Not a photograph, no photorealism.
```

<details><summary>Midjourney</summary>

```
A wide panoramic illustration of neatly arranged electronic components, connectors and camera lenses. All objects are on the right side; the left side fades into empty, plain deep navy reserved for text. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. --ar 3:1 --no people, face, character, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, badge, flag, military, weapon, surveillance, photo, photorealistic
```

</details>

#### `hero-about.webp` · 1920 × 640 px · rasio 3:1

**Prompt**
```
A wide panoramic illustration of a stylized modern city skyline inspired by Hong Kong at dusk, simple geometric buildings, no signage or text on buildings. The right side is brighter; the left side is dark, plain and empty, reserved for text. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. Image format: ultra-wide panoramic banner 3:1. Do not include any people, human faces, characters, hands, or silhouettes of people. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be a plain dark shape. Do not include any text, letters, logos, brand names, labels, certificates, badges, flags, or watermarks. Do not include anything military, weapons, or surveillance of people. Not a photograph, no photorealism.
```

<details><summary>Midjourney</summary>

```
A wide panoramic illustration of a stylized modern city skyline inspired by Hong Kong at dusk, simple geometric buildings, no signage or text on buildings. The right side is brighter; the left side is dark, plain and empty, reserved for text. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. --ar 3:1 --no people, face, character, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, badge, flag, military, weapon, surveillance, photo, photorealistic
```

</details>

#### `hero-contact.webp` · 1920 × 640 px · rasio 3:1

**Prompt**
```
A wide panoramic illustration of a sealed shipping box, a coiled cable and a camera lens resting on a simple surface, with a thin signal line connecting them. All objects are on the right side; the left side is empty, plain deep navy reserved for text. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. Image format: ultra-wide panoramic banner 3:1. Do not include any people, human faces, characters, hands, or silhouettes of people. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be a plain dark shape. Do not include any text, letters, logos, brand names, labels, certificates, badges, flags, or watermarks. Do not include anything military, weapons, or surveillance of people. Not a photograph, no photorealism.
```

<details><summary>Midjourney</summary>

```
A wide panoramic illustration of a sealed shipping box, a coiled cable and a camera lens resting on a simple surface, with a thin signal line connecting them. All objects are on the right side; the left side is empty, plain deep navy reserved for text. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. --ar 3:1 --no people, face, character, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, badge, flag, military, weapon, surveillance, photo, photorealistic
```

</details>

---

### PRIORITAS 3 — IKON KATEGORI (opsional, sudah ada)

#### `icon-radio.png` · 512 × 512 px · rasio 1:1

**Prompt**
```
A stylized radio transceiver with a short antenna emitting two small curved signal waves. Flat 3D-style icon illustration, simple rounded shapes, blue (#1a63d6) and white with a small cyan (#5cc8ff) accent, soft shading, isolated on a plain pure white background, centered with empty space around it, part of a consistent icon set, not photorealistic. Image format: square 1:1. Do not include any people, faces, characters, text, letters, numbers, logos, or screens with interfaces.
```

<details><summary>Midjourney</summary>

```
A stylized radio transceiver with a short antenna emitting two small curved signal waves. Flat 3D-style icon illustration, simple rounded shapes, blue (#1a63d6) and white with a small cyan (#5cc8ff) accent, soft shading, isolated on a plain pure white background, centered with empty space around it, part of a consistent icon set, not photorealistic. --ar 1:1 --no people, face, character, text, letters, numbers, logo, screen interface, photorealistic
```

</details>

#### `icon-imaging.png` · 512 × 512 px · rasio 1:1

**Prompt**
```
A stylized camera lens with visible aperture blades. Flat 3D-style icon illustration, simple rounded shapes, blue (#1a63d6) and white with a small cyan (#5cc8ff) accent, soft shading, isolated on a plain pure white background, centered with empty space around it, part of a consistent icon set, not photorealistic. Image format: square 1:1. Do not include any people, faces, characters, text, letters, numbers, logos, or screens with interfaces.
```

<details><summary>Midjourney</summary>

```
A stylized camera lens with visible aperture blades. Flat 3D-style icon illustration, simple rounded shapes, blue (#1a63d6) and white with a small cyan (#5cc8ff) accent, soft shading, isolated on a plain pure white background, centered with empty space around it, part of a consistent icon set, not photorealistic. --ar 1:1 --no people, face, character, text, letters, numbers, logo, screen interface, photorealistic
```

</details>

#### `icon-general.png` · 512 × 512 px · rasio 1:1

**Prompt**
```
A stylized microchip with pins on all four sides and a softly glowing core. Flat 3D-style icon illustration, simple rounded shapes, blue (#1a63d6) and white with a small cyan (#5cc8ff) accent, soft shading, isolated on a plain pure white background, centered with empty space around it, part of a consistent icon set, not photorealistic. Image format: square 1:1. Do not include any people, faces, characters, text, letters, numbers, logos, or screens with interfaces.
```

<details><summary>Midjourney</summary>

```
A stylized microchip with pins on all four sides and a softly glowing core. Flat 3D-style icon illustration, simple rounded shapes, blue (#1a63d6) and white with a small cyan (#5cc8ff) accent, soft shading, isolated on a plain pure white background, centered with empty space around it, part of a consistent icon set, not photorealistic. --ar 1:1 --no people, face, character, text, letters, numbers, logo, screen interface, photorealistic
```

</details>

---

### PRIORITAS 4 — SHIPPING (opsional)

#### `ship-air.webp` · 1200 × 800 px · rasio 3:2

**Prompt**
```
An illustration of a plain white cargo airplane with no markings flying over simple cargo containers, dusk sky. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. Image format: landscape 3:2. Do not include any people, human faces, characters, hands, or silhouettes of people. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be a plain dark shape. Do not include any text, letters, logos, brand names, labels, certificates, badges, flags, or watermarks. Do not include anything military, weapons, or surveillance of people. Not a photograph, no photorealism.
```

<details><summary>Midjourney</summary>

```
An illustration of a plain white cargo airplane with no markings flying over simple cargo containers, dusk sky. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. --ar 3:2 --no people, face, character, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, badge, flag, military, weapon, surveillance, photo, photorealistic
```

</details>

#### `ship-sea.webp` · 1200 × 800 px · rasio 3:2

**Prompt**
```
An illustration of a container ship with stacks of plain unmarked containers at a simple port, dusk sky. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. Image format: landscape 3:2. Do not include any people, human faces, characters, hands, or silhouettes of people. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be a plain dark shape. Do not include any text, letters, logos, brand names, labels, certificates, badges, flags, or watermarks. Do not include anything military, weapons, or surveillance of people. Not a photograph, no photorealism.
```

<details><summary>Midjourney</summary>

```
An illustration of a container ship with stacks of plain unmarked containers at a simple port, dusk sky. Flat vector illustration with soft gradients and clean geometric shapes, simplified and stylized (not photorealistic, not a photo, not 3D realistic render), limited color palette of deep navy (#050c26, #0b1a4a), blue (#1a63d6, #2f86ff), light cyan accents (#5cc8ff) and white, subtle glow lines, plenty of negative space, modern corporate B2B technology illustration style, consistent line weight, crisp edges. --ar 3:2 --no people, face, character, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, badge, flag, military, weapon, surveillance, photo, photorealistic
```

</details>

---

## Catatan komposisi

- **Produk:** objek di tengah, dengan ruang kosong sekitar 15% di semua sisi. Di Home, gambar di-crop jadi 16:10.
- **Hero:** objek di sepertiga kanan, sisi kiri gelap dan polos untuk teks.
- **Ikon:** generate di latar putih, hapus latarnya (misalnya pakai remove.bg), lalu simpan sebagai PNG transparan 256 × 256.

## Checklist sebelum dipakai

- [ ] Terlihat seperti ilustrasi, bukan foto.
- [ ] Tidak ada wajah, orang, atau karakter.
- [ ] Tidak ada layar berisi UI, angka, grafik, atau kode.
- [ ] Tidak ada teks, huruf palsu, logo, atau watermark.
- [ ] Warna sesuai palet dan gayanya sama dengan gambar lain.
- [ ] Nama file dan ukuran sesuai.

## Optimasi file

Simpan sebagai WebP kualitas 80 (`cwebp -q 80 input.png -o site/assets/img/nama.webp`). Target ukuran: hero ≤ 300 KB, produk ≤ 200 KB, detail ≤ 90 KB.
