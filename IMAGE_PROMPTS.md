# Xevanta Technologies: Panduan Generate Gambar Website

Dokumen ini berisi aturan dan prompt untuk membuat gambar website Xevanta dengan AI image generator (Midjourney, DALL·E, Imagen, Firefly, Flux, dan sejenisnya). Prompt ditulis dalam bahasa Inggris karena hasil generator biasanya lebih akurat.

**Urutan prioritas:** 1) Gambar produk, 2) Hero, 3) Ikon 3D kategori, 4) Gambar shipping (opsional).

**Status 14 Desember 2026:** Seluruh **18 gambar** sudah dibuat dengan imagegen bawaan dan dipasang ke website: 9 gambar produk, 4 hero, 3 ikon kategori, dan 2 gambar shipping. Aset final tersimpan di `site/assets/img/`.

**Prompt batch ini:** Menggunakan blok **Prompt** di bawah. Khusus tiga ikon, frasa `isolated on a plain pure white background` diganti menjadi `isolated on a fully transparent background with true alpha, no white backdrop`, dengan opsi `transparent_background: true`. Ikon disimpan sebagai PNG transparan 512 × 512; gambar lainnya dioptimalkan sebagai WebP.

---

## ⭐ PROMPT SIAP TEMPEL

Prompt di bawah ini sudah lengkap: gaya, rasio, dan larangan sudah digabung di dalamnya. **Copy satu blok, paste ke image generator, selesai.**

- **ChatGPT / DALL·E, Gemini / Imagen, Firefly, Leonardo, Ideogram, Flux**: pakai blok **"Prompt"**.
- **Midjourney**: pakai blok **"Midjourney"** (sudah ada `--ar` dan `--no`).
- Setelah jadi: crop/resize ke ukuran di tabel, simpan dengan nama file yang tertulis, taruh di `site/assets/img/`, lalu jalankan `python3 build.py` di folder `site/`.
- Ikon 3D di-generate dengan latar putih polos. Hapus latarnya (misalnya pakai remove.bg) lalu simpan sebagai `.png` transparan.
- Generate ketiga ikon di satu percakapan/sesi yang sama supaya gayanya seragam. Begitu juga 9 gambar produk.

---

### PRIORITAS 1 — PRODUK

#### `product-radio.webp` · 1500 × 1200 px · rasio 5:4

**Prompt**
```
A curated arrangement of radio communication hardware on a dark glossy surface: a compact unbranded two-way radio transceiver with its display switched off, a small RF module circuit board with a metal shielding can, a short whip antenna, SMA and N-type coaxial connectors, and a neatly coiled black coaxial cable, arranged with generous spacing. Centered composition with about 15% empty margin on every side, viewed from a 30-degree top-down angle. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. Image format: landscape 5:4 (slightly wider than tall). Do not include any people, human faces, portraits, eyes, hands, or silhouettes of people, not even in reflections. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be switched off and black. Do not include any text, letters, logos, brand names, serial numbers, labels, certificates, badges, flags, or watermarks. Do not include anything military, camouflage, weapons, or surveillance of people. No cartoon or illustration style, no clutter.
```

<details><summary>Midjourney</summary>

```
A curated arrangement of radio communication hardware on a dark glossy surface: a compact unbranded two-way radio transceiver with its display switched off, a small RF module circuit board with a metal shielding can, a short whip antenna, SMA and N-type coaxial connectors, and a neatly coiled black coaxial cable, arranged with generous spacing. Centered composition with about 15% empty margin on every side, viewed from a 30-degree top-down angle. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. --ar 5:4 --no people, person, face, portrait, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, certificate, badge, flag, military, weapon, surveillance, cartoon, clutter
```

</details>

#### `product-radio-detail-1.webp` · 800 × 500 px · rasio 16:10

**Prompt**
```
Extreme macro close-up of a radio frequency module circuit board with a metal shielding can, a gold-plated SMA connector and tiny surface-mount components, with no readable markings, lit by a cool blue rim light. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. Image format: wide landscape 16:10. Do not include any people, human faces, portraits, eyes, hands, or silhouettes of people, not even in reflections. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be switched off and black. Do not include any text, letters, logos, brand names, serial numbers, labels, certificates, badges, flags, or watermarks. Do not include anything military, camouflage, weapons, or surveillance of people. No cartoon or illustration style, no clutter.
```

<details><summary>Midjourney</summary>

```
Extreme macro close-up of a radio frequency module circuit board with a metal shielding can, a gold-plated SMA connector and tiny surface-mount components, with no readable markings, lit by a cool blue rim light. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. --ar 16:10 --no people, person, face, portrait, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, certificate, badge, flag, military, weapon, surveillance, cartoon, clutter
```

</details>

#### `product-radio-detail-2.webp` · 800 × 500 px · rasio 16:10

**Prompt**
```
Close-up of several unbranded coaxial RF connectors and antenna bases (SMA, BNC and N-type) standing upright in a neat row on a dark reflective surface, with metallic gold and silver finishes. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. Image format: wide landscape 16:10. Do not include any people, human faces, portraits, eyes, hands, or silhouettes of people, not even in reflections. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be switched off and black. Do not include any text, letters, logos, brand names, serial numbers, labels, certificates, badges, flags, or watermarks. Do not include anything military, camouflage, weapons, or surveillance of people. No cartoon or illustration style, no clutter.
```

<details><summary>Midjourney</summary>

```
Close-up of several unbranded coaxial RF connectors and antenna bases (SMA, BNC and N-type) standing upright in a neat row on a dark reflective surface, with metallic gold and silver finishes. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. --ar 16:10 --no people, person, face, portrait, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, certificate, badge, flag, military, weapon, surveillance, cartoon, clutter
```

</details>

#### `product-imaging.webp` · 1500 × 1200 px · rasio 5:4

**Prompt**
```
A premium arrangement of optical imaging components on a dark glossy surface: an unbranded compact cube-shaped industrial machine-vision camera body with no screen, two precision optical lenses of different sizes, a small camera module with an exposed image sensor, and a metal mounting bracket. Centered composition with about 15% empty margin on every side, three-quarter view, glass elements catching blue reflections. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. Image format: landscape 5:4 (slightly wider than tall). Do not include any people, human faces, portraits, eyes, hands, or silhouettes of people, not even in reflections. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be switched off and black. Do not include any text, letters, logos, brand names, serial numbers, labels, certificates, badges, flags, or watermarks. Do not include anything military, camouflage, weapons, or surveillance of people. No cartoon or illustration style, no clutter.
```

<details><summary>Midjourney</summary>

```
A premium arrangement of optical imaging components on a dark glossy surface: an unbranded compact cube-shaped industrial machine-vision camera body with no screen, two precision optical lenses of different sizes, a small camera module with an exposed image sensor, and a metal mounting bracket. Centered composition with about 15% empty margin on every side, three-quarter view, glass elements catching blue reflections. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. --ar 5:4 --no people, person, face, portrait, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, certificate, badge, flag, military, weapon, surveillance, cartoon, clutter
```

</details>

#### `product-imaging-detail-1.webp` · 800 × 500 px · rasio 16:10

**Prompt**
```
Extreme macro of the front element of a precision camera lens, multi-coated glass showing deep blue and cyan reflections, concentric aperture rings, unbranded lens barrel with no markings. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. Image format: wide landscape 16:10. Do not include any people, human faces, portraits, eyes, hands, or silhouettes of people, not even in reflections. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be switched off and black. Do not include any text, letters, logos, brand names, serial numbers, labels, certificates, badges, flags, or watermarks. Do not include anything military, camouflage, weapons, or surveillance of people. No cartoon or illustration style, no clutter.
```

<details><summary>Midjourney</summary>

```
Extreme macro of the front element of a precision camera lens, multi-coated glass showing deep blue and cyan reflections, concentric aperture rings, unbranded lens barrel with no markings. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. --ar 16:10 --no people, person, face, portrait, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, certificate, badge, flag, military, weapon, surveillance, cartoon, clutter
```

</details>

#### `product-imaging-detail-2.webp` · 800 × 500 px · rasio 16:10

**Prompt**
```
Macro close-up of a bare camera image sensor chip mounted on a small circuit board, the iridescent sensor surface reflecting blue light, fine gold wire bonds, no markings. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. Image format: wide landscape 16:10. Do not include any people, human faces, portraits, eyes, hands, or silhouettes of people, not even in reflections. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be switched off and black. Do not include any text, letters, logos, brand names, serial numbers, labels, certificates, badges, flags, or watermarks. Do not include anything military, camouflage, weapons, or surveillance of people. No cartoon or illustration style, no clutter.
```

<details><summary>Midjourney</summary>

```
Macro close-up of a bare camera image sensor chip mounted on a small circuit board, the iridescent sensor surface reflecting blue light, fine gold wire bonds, no markings. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. --ar 16:10 --no people, person, face, portrait, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, certificate, badge, flag, military, weapon, surveillance, cartoon, clutter
```

</details>

#### `product-general.webp` · 1500 × 1200 px · rasio 5:4

**Prompt**
```
An organized assortment of electronic and industrial technology components on a dark glossy surface: integrated circuit chips, a small printed circuit board assembly, a compact industrial power supply module, terminal blocks and connectors, laid out in a clean grid with even spacing. Top-down view, centered with about 15% empty margin on every side. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. Image format: landscape 5:4 (slightly wider than tall). Do not include any people, human faces, portraits, eyes, hands, or silhouettes of people, not even in reflections. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be switched off and black. Do not include any text, letters, logos, brand names, serial numbers, labels, certificates, badges, flags, or watermarks. Do not include anything military, camouflage, weapons, or surveillance of people. No cartoon or illustration style, no clutter.
```

<details><summary>Midjourney</summary>

```
An organized assortment of electronic and industrial technology components on a dark glossy surface: integrated circuit chips, a small printed circuit board assembly, a compact industrial power supply module, terminal blocks and connectors, laid out in a clean grid with even spacing. Top-down view, centered with about 15% empty margin on every side. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. --ar 5:4 --no people, person, face, portrait, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, certificate, badge, flag, military, weapon, surveillance, cartoon, clutter
```

</details>

#### `product-general-detail-1.webp` · 800 × 500 px · rasio 16:10

**Prompt**
```
Macro of several black integrated circuit chips with silver pins arranged diagonally on a dark reflective surface, with no markings on the chips. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. Image format: wide landscape 16:10. Do not include any people, human faces, portraits, eyes, hands, or silhouettes of people, not even in reflections. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be switched off and black. Do not include any text, letters, logos, brand names, serial numbers, labels, certificates, badges, flags, or watermarks. Do not include anything military, camouflage, weapons, or surveillance of people. No cartoon or illustration style, no clutter.
```

<details><summary>Midjourney</summary>

```
Macro of several black integrated circuit chips with silver pins arranged diagonally on a dark reflective surface, with no markings on the chips. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. --ar 16:10 --no people, person, face, portrait, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, certificate, badge, flag, military, weapon, surveillance, cartoon, clutter
```

</details>

#### `product-general-detail-2.webp` · 800 × 500 px · rasio 16:10

**Prompt**
```
Close-up of an unbranded DIN-rail mounted industrial electronic module and terminal blocks with neatly routed wires, matte grey and black housings, no labels and no screens. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. Image format: wide landscape 16:10. Do not include any people, human faces, portraits, eyes, hands, or silhouettes of people, not even in reflections. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be switched off and black. Do not include any text, letters, logos, brand names, serial numbers, labels, certificates, badges, flags, or watermarks. Do not include anything military, camouflage, weapons, or surveillance of people. No cartoon or illustration style, no clutter.
```

<details><summary>Midjourney</summary>

```
Close-up of an unbranded DIN-rail mounted industrial electronic module and terminal blocks with neatly routed wires, matte grey and black housings, no labels and no screens. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. --ar 16:10 --no people, person, face, portrait, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, certificate, badge, flag, military, weapon, surveillance, cartoon, clutter
```

</details>

---

### PRIORITAS 2 — HERO

#### `hero-home.webp` · 1920 × 1080 px · rasio 16:9

**Prompt**
```
Cinematic wide shot of technology hardware floating in a dark navy space: a radio antenna, an optical camera lens and a circuit board module arranged in a gentle arc in the right third of the frame, connected by thin glowing blue light trails like signal paths, with subtle floating particles. The left half of the frame is empty, plain deep navy, reserved for text. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. Image format: wide landscape 16:9. Do not include any people, human faces, portraits, eyes, hands, or silhouettes of people, not even in reflections. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be switched off and black. Do not include any text, letters, logos, brand names, serial numbers, labels, certificates, badges, flags, or watermarks. Do not include anything military, camouflage, weapons, or surveillance of people. No cartoon or illustration style, no clutter.
```

<details><summary>Midjourney</summary>

```
Cinematic wide shot of technology hardware floating in a dark navy space: a radio antenna, an optical camera lens and a circuit board module arranged in a gentle arc in the right third of the frame, connected by thin glowing blue light trails like signal paths, with subtle floating particles. The left half of the frame is empty, plain deep navy, reserved for text. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. --ar 16:9 --no people, person, face, portrait, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, certificate, badge, flag, military, weapon, surveillance, cartoon, clutter
```

</details>

#### `hero-offerings.webp` · 1920 × 640 px · rasio 3:1

**Prompt**
```
Wide panoramic banner of neatly arranged electronic components, RF connectors and optical lenses on a dark reflective surface, low camera angle. All objects are on the right side; the left side fades into empty, plain deep navy reserved for text. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. Image format: ultra-wide panoramic banner 3:1. Do not include any people, human faces, portraits, eyes, hands, or silhouettes of people, not even in reflections. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be switched off and black. Do not include any text, letters, logos, brand names, serial numbers, labels, certificates, badges, flags, or watermarks. Do not include anything military, camouflage, weapons, or surveillance of people. No cartoon or illustration style, no clutter.
```

<details><summary>Midjourney</summary>

```
Wide panoramic banner of neatly arranged electronic components, RF connectors and optical lenses on a dark reflective surface, low camera angle. All objects are on the right side; the left side fades into empty, plain deep navy reserved for text. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. --ar 3:1 --no people, person, face, portrait, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, certificate, badge, flag, military, weapon, surveillance, cartoon, clutter
```

</details>

#### `hero-about.webp` · 1920 × 640 px · rasio 3:1

**Prompt**
```
Wide panoramic view of a modern Hong Kong commercial skyline at blue hour seen from a distance, buildings softly out of focus, no signage or readable text on buildings. The right side is brighter; the left side is dark, plain and empty, reserved for text. Deep navy and blue color palette (#050c26, #0b1a4a, #1a63d6) with subtle cyan highlights (#5cc8ff), cinematic, photorealistic, ultra detailed. Image format: ultra-wide panoramic banner 3:1. Do not include any people, human faces, portraits, eyes, hands, or silhouettes of people, not even in reflections. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be switched off and black. Do not include any text, letters, logos, brand names, serial numbers, labels, certificates, badges, flags, or watermarks. Do not include anything military, camouflage, weapons, or surveillance of people. No cartoon or illustration style, no clutter.
```

<details><summary>Midjourney</summary>

```
Wide panoramic view of a modern Hong Kong commercial skyline at blue hour seen from a distance, buildings softly out of focus, no signage or readable text on buildings. The right side is brighter; the left side is dark, plain and empty, reserved for text. Deep navy and blue color palette (#050c26, #0b1a4a, #1a63d6) with subtle cyan highlights (#5cc8ff), cinematic, photorealistic, ultra detailed. --ar 3:1 --no people, person, face, portrait, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, certificate, badge, flag, military, weapon, surveillance, cartoon, clutter
```

</details>

#### `hero-contact.webp` · 1920 × 640 px · rasio 3:1

**Prompt**
```
Wide panoramic banner of a minimal dark desk surface with an unbranded sealed cardboard shipping box, a coiled coaxial cable and a camera lens resting beside it, no paper documents. All objects are on the right side; the left side is empty, plain deep navy reserved for text. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. Image format: ultra-wide panoramic banner 3:1. Do not include any people, human faces, portraits, eyes, hands, or silhouettes of people, not even in reflections. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be switched off and black. Do not include any text, letters, logos, brand names, serial numbers, labels, certificates, badges, flags, or watermarks. Do not include anything military, camouflage, weapons, or surveillance of people. No cartoon or illustration style, no clutter.
```

<details><summary>Midjourney</summary>

```
Wide panoramic banner of a minimal dark desk surface with an unbranded sealed cardboard shipping box, a coiled coaxial cable and a camera lens resting beside it, no paper documents. All objects are on the right side; the left side is empty, plain deep navy reserved for text. Premium commercial product photography, studio lighting, deep navy blue background with a gradient from #0b1a4a to #050c26, cool blue rim light (#1a63d6) with a subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean minimal composition, high-end B2B technology catalogue look, photorealistic, ultra detailed. --ar 3:1 --no people, person, face, portrait, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, certificate, badge, flag, military, weapon, surveillance, cartoon, clutter
```

</details>

---

### PRIORITAS 3 — IKON 3D KATEGORI

#### `icon-radio.png` · 512 × 512 px · rasio 1:1

**Prompt**
```
A stylized radio transceiver with a short antenna emitting two small curved signal waves. 3D rendered icon, soft glossy plastic and brushed metal materials, rounded friendly geometry, blue (#1a63d6) and white with a small cyan (#5cc8ff) accent, soft studio lighting from the top-left, subtle shadow under the object, isolated on a plain pure white background, centered with empty space around it, part of a consistent icon set. Image format: square 1:1. Do not include any people, faces, characters, text, letters, numbers, logos, or screens with interfaces.
```

<details><summary>Midjourney</summary>

```
A stylized radio transceiver with a short antenna emitting two small curved signal waves. 3D rendered icon, soft glossy plastic and brushed metal materials, rounded friendly geometry, blue (#1a63d6) and white with a small cyan (#5cc8ff) accent, soft studio lighting from the top-left, subtle shadow under the object, isolated on a plain pure white background, centered with empty space around it, part of a consistent icon set. --ar 1:1 --no people, face, character, text, letters, numbers, logo, screen interface
```

</details>

#### `icon-imaging.png` · 512 × 512 px · rasio 1:1

**Prompt**
```
A stylized camera lens with visible aperture blades and a glass reflection. 3D rendered icon, soft glossy plastic and brushed metal materials, rounded friendly geometry, blue (#1a63d6) and white with a small cyan (#5cc8ff) accent, soft studio lighting from the top-left, subtle shadow under the object, isolated on a plain pure white background, centered with empty space around it, part of a consistent icon set. Image format: square 1:1. Do not include any people, faces, characters, text, letters, numbers, logos, or screens with interfaces.
```

<details><summary>Midjourney</summary>

```
A stylized camera lens with visible aperture blades and a glass reflection. 3D rendered icon, soft glossy plastic and brushed metal materials, rounded friendly geometry, blue (#1a63d6) and white with a small cyan (#5cc8ff) accent, soft studio lighting from the top-left, subtle shadow under the object, isolated on a plain pure white background, centered with empty space around it, part of a consistent icon set. --ar 1:1 --no people, face, character, text, letters, numbers, logo, screen interface
```

</details>

#### `icon-general.png` · 512 × 512 px · rasio 1:1

**Prompt**
```
A stylized microchip with pins on all four sides and a softly glowing core. 3D rendered icon, soft glossy plastic and brushed metal materials, rounded friendly geometry, blue (#1a63d6) and white with a small cyan (#5cc8ff) accent, soft studio lighting from the top-left, subtle shadow under the object, isolated on a plain pure white background, centered with empty space around it, part of a consistent icon set. Image format: square 1:1. Do not include any people, faces, characters, text, letters, numbers, logos, or screens with interfaces.
```

<details><summary>Midjourney</summary>

```
A stylized microchip with pins on all four sides and a softly glowing core. 3D rendered icon, soft glossy plastic and brushed metal materials, rounded friendly geometry, blue (#1a63d6) and white with a small cyan (#5cc8ff) accent, soft studio lighting from the top-left, subtle shadow under the object, isolated on a plain pure white background, centered with empty space around it, part of a consistent icon set. --ar 1:1 --no people, face, character, text, letters, numbers, logo, screen interface
```

</details>

---

### PRIORITAS 4 — SHIPPING (OPSIONAL)

#### `ship-air.webp` · 1200 × 800 px · rasio 3:2

**Prompt**
```
An unbranded cargo aircraft with plain white livery parked on an airport apron at blue hour, plain cargo containers nearby, empty apron. Deep navy and blue color palette (#050c26, #0b1a4a, #1a63d6) with subtle cyan highlights (#5cc8ff), cinematic, photorealistic, ultra detailed. Image format: landscape 3:2. Do not include any people, human faces, portraits, eyes, hands, or silhouettes of people, not even in reflections. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be switched off and black. Do not include any text, letters, logos, brand names, serial numbers, labels, certificates, badges, flags, or watermarks. Do not include anything military, camouflage, weapons, or surveillance of people. No cartoon or illustration style, no clutter.
```

<details><summary>Midjourney</summary>

```
An unbranded cargo aircraft with plain white livery parked on an airport apron at blue hour, plain cargo containers nearby, empty apron. Deep navy and blue color palette (#050c26, #0b1a4a, #1a63d6) with subtle cyan highlights (#5cc8ff), cinematic, photorealistic, ultra detailed. --ar 3:2 --no people, person, face, portrait, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, certificate, badge, flag, military, weapon, surveillance, cartoon, clutter
```

</details>

#### `ship-sea.webp` · 1200 × 800 px · rasio 3:2

**Prompt**
```
Aerial view of a container port at blue hour with stacks of plain unmarked shipping containers and a cargo ship, empty quays. Deep navy and blue color palette (#050c26, #0b1a4a, #1a63d6) with subtle cyan highlights (#5cc8ff), cinematic, photorealistic, ultra detailed. Image format: landscape 3:2. Do not include any people, human faces, portraits, eyes, hands, or silhouettes of people, not even in reflections. Do not include any screens showing software, user interfaces, dashboards, charts, numbers, code, or maps; any display must be switched off and black. Do not include any text, letters, logos, brand names, serial numbers, labels, certificates, badges, flags, or watermarks. Do not include anything military, camouflage, weapons, or surveillance of people. No cartoon or illustration style, no clutter.
```

<details><summary>Midjourney</summary>

```
Aerial view of a container port at blue hour with stacks of plain unmarked shipping containers and a cargo ship, empty quays. Deep navy and blue color palette (#050c26, #0b1a4a, #1a63d6) with subtle cyan highlights (#5cc8ff), cinematic, photorealistic, ultra detailed. --ar 3:2 --no people, person, face, portrait, hands, silhouette, screen interface, dashboard, chart, code, text, letters, logo, brand, label, watermark, certificate, badge, flag, military, weapon, surveillance, cartoon, clutter
```

</details>

---

# Referensi lengkap (aturan, tabel slot, checklist)

## 1. Cara pakai

1. Ambil prompt dari bagian **⭐ PROMPT SIAP TEMPEL** di atas.
2. Pilih hasil terbaik, lalu cek dengan **Checklist** (bagian 8).
3. Simpan dengan **nama file persis** seperti di tabel ke folder:
   `site/assets/img/`
4. Jalankan dari folder `site/`:
   ```bash
   python3 build.py
   ```
   Website otomatis memakai gambar yang ada. Slot yang filenya belum ada tetap memakai visual ikon yang sekarang, jadi gambar bisa ditambahkan satu per satu.

Format yang dibaca: `.webp` (diutamakan), `.jpg`, `.png`. Ikon kategori wajib `.png` transparan.

---

## 2. Aturan wajib (tidak boleh dilanggar)

| No | Aturan | Alasan |
|----|--------|--------|
| 1 | **Tidak ada wajah manusia.** Juga tidak ada orang, siluet orang, tangan dengan detail wajah di pantulan, atau manekin berwajah. Tangan bersarung boleh hanya kalau benar-benar perlu, dan sebaiknya dihindari. | Permintaan klien |
| 2 | **Tidak menampilkan software atau dashboard dengan jelas.** Tidak ada layar berisi UI, grafik, angka, kode, peta digital, atau tampilan aplikasi. Kalau ada perangkat berlayar, layarnya harus **mati/gelap** atau **blur total** tanpa elemen yang bisa dibaca. | Permintaan klien |
| 3 | **Tidak ada teks, logo, atau merek.** Tidak ada nama merek, logo pabrikan, nomor seri yang terbaca, atau label kemasan bermerek di produk. | Dokumen Rev4 melarang menampilkan nama pabrikan atau klaim otorisasi tanpa izin |
| 4 | **Tidak ada sertifikat, badge, bendera negara, atau stempel "approved/certified".** | Dokumen Rev4: klaim sertifikasi harus terverifikasi |
| 5 | **Tampilan komersial dan industrial yang netral.** Hindari nuansa militer/taktis (warna loreng, senjata, drone tempur, seragam), adegan pengintaian/CCTV yang mengarah ke orang, atau suasana rahasia. | Bagian compliance dokumen Rev4: deskripsi bisnis harus netral dan sesuai barang sebenarnya |
| 6 | **Produk harus generik dan masuk akal**, mewakili kategori yang benar-benar dijual: radio, modul RF, antena, konektor, lensa, modul kamera, sensor, dan komponen elektronik. | Gambar tidak boleh menjanjikan produk yang tidak ditawarkan |

---

## 3. Style Block (sudah termasuk di prompt siap tempel)

```
premium commercial product photography, studio lighting, deep navy blue background (#0b1a4a to #050c26 gradient), cool blue rim light (#1a63d6) with subtle cyan accent glow (#5cc8ff), soft reflections on a dark glossy surface, shallow depth of field, crisp macro detail, clean and minimal composition, high-end B2B technology catalogue aesthetic, photorealistic, 8k
```

**Palet warna website** (supaya gambar menyatu dengan desain):

| Peran | Hex |
|------|-----|
| Navy gelap (latar) | `#050c26` / `#0b1a4a` |
| Biru utama | `#1a63d6` |
| Biru terang | `#2f86ff` |
| Aksen cyan (glow tipis saja) | `#5cc8ff` |
| Netral logam | aluminium, gunmetal, hitam matte |

---

## 4. Negative Prompt (sudah termasuk di prompt siap tempel)

Untuk generator yang punya kolom negative prompt, isi dengan teks ini. Untuk yang tidak punya (misalnya DALL·E), tambahkan kalimat "Do not include …" di akhir prompt.

```
people, person, human, face, faces, portrait, eyes, head, silhouette of a person, crowd, hands with visible skin, mannequin, reflection of a person, screen with user interface, dashboard, software UI, charts, graphs, numbers on screen, code, website, app interface, digital map on screen, readable text, letters, words, typography, logo, brand name, trademark, watermark, serial number, label, certificate, badge, flag, military, camouflage, weapon, tactical gear, combat drone, surveillance of people, CCTV pointing at people, cartoon, illustration, low quality, blurry product, distorted, extra parts, messy cables, cluttered background
```

---

## 5. PRIORITAS 1: Gambar produk

Gambar produk dipakai di dua tempat:
- **Home** sebagai foto di atas kartu kategori. Foto otomatis di-crop jadi 16:10 di tengah.
- **Offerings** sebagai panel visual besar (5:4) ditambah 2 foto detail kecil (16:10).

**Aturan komposisi:** subjek di **tengah** dengan ruang kosong sekitar 15% di semua sisi, supaya tetap aman setelah di-crop. Semua gambar produk memakai pencahayaan dan latar yang **sama** agar terlihat satu set katalog.

| File | Ukuran | Rasio | Dipakai di |
|------|--------|-------|-----------|
| `product-radio.webp` | 1500 × 1200 | 5:4 | Kartu Home dan panel Offerings |
| `product-radio-detail-1.webp` | 800 × 500 | 16:10 | Thumbnail Offerings |
| `product-radio-detail-2.webp` | 800 × 500 | 16:10 | Thumbnail Offerings |
| `product-imaging.webp` | 1500 × 1200 | 5:4 | Kartu Home dan panel Offerings |
| `product-imaging-detail-1.webp` | 800 × 500 | 16:10 | Thumbnail Offerings |
| `product-imaging-detail-2.webp` | 800 × 500 | 16:10 | Thumbnail Offerings |
| `product-general.webp` | 1500 × 1200 | 5:4 | Kartu Home dan panel Offerings |
| `product-general-detail-1.webp` | 800 × 500 | 16:10 | Thumbnail Offerings |
| `product-general-detail-2.webp` | 800 × 500 | 16:10 | Thumbnail Offerings |

### 5.1 Radio Communication Equipment & Components

### 5.2 Camera & Optical Imaging Equipment and Components

> Hindari kamera CCTV/dome yang mengarah ke ruang publik atau orang. Pilih bentuk "industrial / machine vision" agar nuansanya teknis dan netral (aturan 5).

### 5.3 General Technology Supplies

---

## 6. PRIORITAS 2: Hero

Teks hero ada di **sisi kiri**. Website memberi overlay gelap dari kiri ke kanan, jadi **subjek utama harus di sepertiga kanan** dan sisi kiri dibiarkan gelap dan polos.

| File | Ukuran | Rasio | Halaman |
|------|--------|-------|---------|
| `hero-home.webp` | 1920 × 1080 | 16:9 | Home |
| `hero-offerings.webp` | 1920 × 640 | 3:1 | Offerings |
| `hero-about.webp` | 1920 × 640 | 3:1 | About |
| `hero-contact.webp` | 1920 × 640 | 3:1 | Contact |

**`hero-about`**
```
Wide panoramic view of a modern Hong Kong commercial skyline at blue hour seen from a distance, no visible people, no readable signage, buildings softly out of focus, deep navy and blue tones, the right side brighter, the left side dark and empty for text, photorealistic
--ar 3:1
```
> Pastikan tidak ada papan nama, logo gedung, atau teks yang terbaca (aturan 3).

---

## 7. PRIORITAS 3: Ikon 3D kategori

Ikon 3D menggantikan ikon garis di **3 kartu kategori** (Home). Ikon kecil lain di website (sekitar 48 ikon SVG) **tetap SVG**. Ikon itu sudah konsisten, tajam di semua ukuran, dan ringan. Mencampur ikon 3D dengan ikon garis di area yang sama akan terlihat tidak konsisten.

| File | Ukuran | Format |
|------|--------|--------|
| `icon-radio.png` | 512 × 512 | PNG transparan |
| `icon-imaging.png` | 512 × 512 | PNG transparan |
| `icon-general.png` | 512 × 512 | PNG transparan |

> Generate ketiganya dalam **satu sesi / seed yang sama** supaya gaya material dan pencahayaannya identik. Kalau generator tidak bisa membuat latar transparan, generate di latar putih polos lalu hapus latarnya (misalnya dengan remove.bg atau Photoshop).

---

## 8. PRIORITAS 4 (opsional): Shipping

Dipakai sebagai latar gelap kartu Air Freight dan Sea Freight di halaman About.

| File | Ukuran | Rasio |
|------|--------|-------|
| `ship-air.webp` | 1200 × 800 | 3:2 |
| `ship-sea.webp` | 1200 × 800 | 3:2 |

**`ship-air`**
```
Unbranded cargo aircraft on an airport apron at blue hour, cargo containers nearby, no people, no airline logos or livery text, cinematic, deep navy and blue tones, photorealistic
--ar 3:2
```

**`ship-sea`**
```
Aerial view of a container port at blue hour with stacked plain shipping containers and a cargo ship, no readable text or company logos on containers or ship, no people visible, deep navy and blue tones, photorealistic
--ar 3:2
```

---

## 9. Checklist sebelum dipakai

Periksa setiap gambar dengan zoom 100%:

- [ ] Tidak ada wajah, orang, atau siluet orang, termasuk di pantulan permukaan mengkilap.
- [ ] Tidak ada layar yang menampilkan UI, dashboard, angka, grafik, atau kode. Layar harus mati atau blur total.
- [ ] Tidak ada teks, huruf "palsu" hasil AI, logo, merek, nomor seri, atau watermark.
- [ ] Tidak ada nuansa militer, senjata, atau pengintaian.
- [ ] Produk terlihat masuk akal: tidak ada bagian ganda, kabel nyambung ke udara, atau pin yang meleleh.
- [ ] Latar navy dan pencahayaan konsisten dengan gambar lain di set yang sama.
- [ ] Hero: sisi kiri cukup gelap dan polos untuk teks.
- [ ] Produk: subjek di tengah dan tidak terpotong setelah crop 16:10.
- [ ] Ukuran dan nama file sesuai tabel.

## 10. Optimasi file

- Simpan sebagai **WebP kualitas 80**. Target ukuran: hero ≤ 300 KB, produk utama ≤ 200 KB, detail ≤ 90 KB, ikon PNG ≤ 60 KB.
- Konversi cepat (perlu `cwebp`, bisa dipasang lewat `brew install webp`):
  ```bash
  cwebp -q 80 input.png -o site/assets/img/product-radio.webp
  ```
- Jangan upload gambar dengan resolusi jauh di atas ukuran di tabel, karena halaman jadi lambat.

## 11. Catatan hak pakai

Cek lisensi generator yang dipakai untuk penggunaan komersial. Gambar AI juga tidak boleh meniru desain produk merek tertentu secara persis.
