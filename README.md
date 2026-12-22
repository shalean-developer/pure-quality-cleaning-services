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
| Site address, phone number, email, WhatsApp on or off | the top of `build.py` |
| Services, page titles, questions, privacy text | `build.py` |
| Homepage sections | `sections.html` |
| Contact page | `contact.html` |
| Colours, type, scripts and images | `dist/assets` |

Do not edit the HTML files in `dist`. Run `python3 build.py` and commit the result.

## Site address

The site is currently built for `https://www.faraios.com/b/pure-quality-cleaning-services`. It is a plain folder of files there and does not use the FaraiOS app.

To move to its own domain, change `address` at the top of `build.py` to `https://www.example.co.za`, run `python3 build.py`, and upload `dist` to the new site. Redirect the old folder to the new domain so that visitors and search rankings follow.

For a test copy that search engines ignore:

```bash
SITE_URL=https://www.dev.faraios.com/b/pure-quality-cleaning-services NOINDEX=1 python3 build.py
```

Run `python3 build.py` again afterwards, so that `dist` holds the live version.

## Deploy

**Current address, in Plesk**

1. Download a copy of `public/b/pure-quality-cleaning-services`, then delete that folder.
2. Upload the contents of `dist` to a new folder with the same name. Include the hidden `.htaccess` file.
3. Open every page, then send one real WhatsApp message and one email from a phone.
4. Submit the site's `sitemap.xml` address in Google Search Console.

**Its own domain, on Cloudflare Pages or Netlify**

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

- The service list, the service area and the wording of the privacy page.

The kitchen images are AI-generated.
