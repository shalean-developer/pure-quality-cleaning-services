# Pure Quality Cleaning Services

The website of Pure Quality Cleaning Services, a cleaning business in Woodstock, Cape Town.

It is a standalone static site: seven pages and a 404 page. There is no server, database, login, tracking or API key. The quote and contact forms write a message on the visitor's own device, and the visitor sends it on WhatsApp or by email.

## Run it

You need Python 3. There is nothing to install.

```bash
python3 build.py                          # write the pages to dist/
python3 check.py                          # links, headings, metadata, structured data
python3 -m http.server 8000 -d dist       # http://localhost:8000
python3 tests/test_browser.py             # needs Apache 2.4 and Playwright, run as root
```

Set `AXE_PATH` to `axe.min.js` to include the accessibility checks in the browser tests.

## Change the content

| What | Where |
| --- | --- |
| Domain, phone number, email, WhatsApp on or off | the top of `build.py` |
| Services, page titles, questions, privacy text | `build.py` |
| Homepage sections | `sections.html` |
| Contact page | `contact.html` |
| Colours, type, scripts and images | `dist/assets` |

Do not edit the HTML files in `dist`. Run `python3 build.py` and commit the result.

## Set the domain

Set `domain` at the top of `build.py` once the business has one, then rebuild. This adds the canonical links, social sharing image and `sitemap.xml`, which all need a full address.

The site expects to sit at the root of its domain, not in a subfolder.

## Deploy

**Cloudflare Pages or Netlify**

1. Create a project from this repository. Leave the build command empty and set the output directory to `dist`.
2. Test the temporary address, including one real WhatsApp message and one email from a phone.
3. Add the domain. Change DNS records only when you are ready to go live, and leave any mail (MX) records alone.
4. Submit `sitemap.xml` in Google Search Console.

Both hosts provide HTTPS and read the security headers in `dist/_headers`.

**cPanel or Plesk**

Upload the contents of `dist` to the domain's web folder, including the hidden `.htaccess` file. Turn on the redirect to HTTPS in the hosting panel.

**Roll back**

On Cloudflare Pages or Netlify, choose the previous deployment. On cPanel or Plesk, keep a copy of the old folder and restore it.

## Needs business confirmation

- That 060 337 5800 is on WhatsApp. If it is not, set `whatsapp=False` in `build.py`; the forms then use email only.
- That the email address shown is the one the business wants public.
- The domain name.
- The service list, the service area and the wording of the privacy page.

The kitchen images are AI-generated.
