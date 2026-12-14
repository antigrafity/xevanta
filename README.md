# Xevanta Technologies Ltd. — Company Profile Website

Static website (HTML, CSS, vanilla JS). No framework or build tool is required to host it.

## Structure

```
site/
  index.html, offerings.html, about.html, contact.html   generated pages
  build.py          page generator (edit content/layout here)
  css/style.css     styles
  js/main.js        navigation, scroll effects, enquiry form
  assets/           logo, favicon, icons/ (SVG), img/ (generated images)
IMAGE_PROMPTS.md    prompts and rules for generating website images
design-system/      design system notes (ui-ux-pro-max)
```

## Edit and rebuild

```bash
cd site
python3 build.py
```

## Preview locally

```bash
cd site
python3 -m http.server 8080
# open http://localhost:8080
```

## Before going live

- Set `ENDPOINT` in `site/js/main.js` to a private server/CRM endpoint for the enquiry form. Keep the receiving email address on the server.
- Add server-side validation, rate limiting, CAPTCHA, and attachment scanning on that endpoint.
- Replace the draft Privacy Policy with the final reviewed version.
- Verify the map pin and all content claims (markets, shipping, warranty).
