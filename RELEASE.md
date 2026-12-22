# Release checklist

## Must be true before production

1. **FaraiOS publishes the business.** On 22 December 2026 the production address showed "This business page has been retired". The enquiry form cannot work until the business is active under the slug `pure-quality-cleaning-services` on www.faraios.com.
2. **Enquiries can be sent.** On 22 December 2026 the development site answered a submitted enquiry with the hosting server's 403 page. Look for that request in the Plesk domain's Apache error log and its web application firewall (ModSecurity) log. Fix the cause and check that the production host does not share it.
3. **One test enquiry succeeds on development.** Confirm the success message, the stored record and the notification email. Submit one without an email address or phone number and confirm it is rejected with a clear message.
4. **The business confirms** its service list, phone number, email address and service area.

## Deploy

Use development first, with `pure-quality-merged.zip`. Repeat on production with `pure-quality-production.zip`.

1. Run `python3 dev.py` and `python3 tests/test_browser.py` on the commit being released.
2. In Plesk File Manager, download a copy of `public/b/pure-quality-cleaning-services` and `public/b/pure-quality`, if they exist. This is the backup.
3. Delete the old `public/b/pure-quality-cleaning-services/contact` folder. Leaving it in place can break enquiries.
4. Extract the package into `public/b`. Show hidden files and confirm that both `.htaccess` files arrived.
5. Add the six addresses in `sitemap.xml` to the main FaraiOS sitemap, or submit this sitemap in Search Console (production only).

## Check after deploying

- All six pages load over HTTPS, with no console errors.
- `/contact` and `/contact/` both show the form, not just the email link.
- A mistyped address shows the branded "We can't find that page".
- `/b/pure-quality/services` redirects to the new services page.
- Page source has `noindex` on development and does not have it on production.
- Response headers include `Content-Security-Policy`. If they are missing, Plesk is serving static files through nginx, and the headers must be set there.
- Send one test enquiry.

## Roll back

Delete the two folders in `public/b` and restore the backup copies. There are no database changes to undo. To return to the previous source, revert the release commit and run `python3 dev.py`.
