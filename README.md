# Pure Quality Cleaning Services

Six static pages and a 404 page for a cleaning business in Woodstock, Cape Town. They are served at `/b/pure-quality-cleaning-services/` on FaraiOS. There is no database, login or API in this repository, and no credentials belong here. FaraiOS supplies the enquiry form and stores enquiries. The kitchen images are AI-generated.

## Build and test

| Command | Result |
| --- | --- |
| `python3 build.py && python3 check.py` | Builds the production pages in `dist` and checks them |
| `python3 dev.py` | Builds all three release packages, then leaves `dist` as the production build |
| `python3 tests/test_browser.py` | Serves the production package from Apache and tests it in Chromium |

The build needs only Python. The browser tests need Apache 2.4 and Playwright, and run as root. Set `AXE_PATH` to `axe.min.js` to include the accessibility checks. Set `PACKAGE=pure-quality-merged.zip` to test the development package instead.

Edit page copy in `build.py`, `sections.html` and `contact.html`. Edit styles and scripts in `dist/assets`. Do not edit the generated HTML.

Build settings: `SITE_URL` (public address), `NOINDEX=1` (hide from search engines), `CUSTOMER_HELP=1` (show the customer help link), `SERVICE_AREAS`, and `WHATSAPP` (a verified number, digits only, to add a WhatsApp button to the quote page).

## Packages

| File | Use |
| --- | --- |
| `pure-quality-production.zip` | Full site for www.faraios.com. Indexable, with a sitemap |
| `pure-quality-merged.zip` | Full site for www.dev.faraios.com. Marked noindex |
| `pq-contact-route.zip` | Contact page and shared styles only, for www.dev.faraios.com |

The full packages also hold one redirect file for the old `/b/pure-quality/` address.

## How the enquiry form works

`.htaccess` (from `contact.conf`) serves the branded page for normal visits to `/contact`. It passes every POST, and any request with the `X-Pure-Quality-Form` header, to the FaraiOS `/index.php`. `contact.js` uses that header to fetch the FaraiOS form, with its token, and place it in the page. If that fails, visitors see an email link.

The page ships as `contact-page.html`. Do not upload a `contact/` folder: Apache can then redirect `/contact` to `/contact/`, which drops posted enquiries.

The quote page prepares a summary in the browser and sends nothing. "Continue to enquiry form" carries it across in that browser tab only.

See [RELEASE.md](RELEASE.md) before deploying.
