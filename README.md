# Pure Quality Cleaning Services
Six pages for Woodstock, Cape Town. Run `python3 build.py`, `python3 check.py` and `python3 -m http.server 8000 -d dist`. No third-party dependencies. Edit the page copy in build.py and styles in dist/assets. The kitchen image is AI-generated.

## FaraiOS handoff
The proposed mount is /b/pure-quality-cleaning-services/ on www.faraios.com. The old sample slug is marked for retirement. Confirm the real business profile and resolve routing before publishing. Serve dist as a directory with index.html and trailing slashes. Set SITE_URL to the confirmed public base before rebuilding if the mount changes. Include the five final URLs in the platform sitemap and verify canonical responses after launch.

Confirm the service menu with the business. Quote drafts stay in the browser. Set WHATSAPP to a verified public international number (digits only) at build time to enable user-initiated WhatsApp handoff. No booking or FaraiOS enquiry API is connected. No account credentials belong here.

## Development site
Run `python3 dev.py` in the repository root to generate `../pure-quality-merged.zip`. This is the Plesk deployment package for the dev host only. Extract it under dev.faraios.com/public/b. The build includes noindex pages under pure-quality-cleaning-services and a single redirect file in the old pure-quality folder. The scoped contact.conf maps GET requests at the extensionless contact URL to the new design. The server renders the original form on the same route for same-origin requests carrying the X-Pure-Quality-Form header and handles all POST requests. The browser keeps the form action and token intact. The private preview links to the dev contact page. The quote planner is separate. Extract pq-contact-route.zip under public/b to update only the contact page.
