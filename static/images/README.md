# Portfolio image assets

Put image files in this folder. These are the suggested filenames used by the portfolio's environment settings:

| Purpose | Filename | Suggested format |
|---|---|---|
| Browser favicon | `favicon.png` | PNG, square 64×64 or 128×128 |
| Your portrait | `profile-photo.jpg` | JPG or WebP, portrait |
| Header brand mark/logo | `logo.png` | PNG or SVG |
| ScarZ Signals project cover | `scarz-signals-cover.webp` | WebP, landscape 1200×700 |
| ScarZ Forex AI project cover | `scarz-forex-ai-cover.webp` | WebP, landscape 1200×700 |
| Digital Read project cover | `digital-read-cover.webp` | WebP, landscape 1200×700 |
| Qavzuno project cover | `qavzuno-cover.webp` | WebP, landscape 1200×700 |
| ScarZ POS project cover | `scarz-pos-cover.webp` | WebP, landscape 1200×700 |
| Kampala Link Shipping project cover | `kampala-link-shipping-cover.webp` | WebP, landscape 1200×700 |

After uploading a file here, set its matching Dokploy environment variable to its public site path, for example:

```env
FAVICON_URL=/static/images/favicon.png
PROFILE_IMAGE_URL=/static/images/profile-photo.jpg
LOGO_URL=/static/images/logo.png
SCARZ_SIGNALS_IMAGE_URL=/static/images/scarz-signals-cover.webp
SCARZ_FOREX_AI_IMAGE_URL=/static/images/scarz-forex-ai-cover.webp
DIGITAL_READ_IMAGE_URL=/static/images/digital-read-cover.webp
QAVZUNO_IMAGE_URL=/static/images/qavzuno-cover.webp
SCARZ_POS_IMAGE_URL=/static/images/scarz-pos-cover.webp
KLS_IMAGE_URL=/static/images/kampala-link-shipping-cover.webp
```

You can instead set any of these variables to a public HTTPS image URL from Cloudinary or another image host. Keep the images publicly readable; do not use private or expiring links. The local files are served by Flask under `/static/images/`.

Use WebP for project covers to keep the page fast. Keep your original high-resolution copies elsewhere.
