from pathlib import Path
import json, os, re
from html import escape
from urllib.parse import urlsplit
out=Path('dist')
brand='Pure Quality Cleaning Services'
# Business details. Change them here and every page follows.
address='https://www.faraios.com/b/pure-quality-cleaning-services'  # Change this when the site gets its own domain.
phone_shown='060 337 5800'
phone='27603375800'  # Used for calls and WhatsApp. Country code, digits only.
email='pamellachaitezvi@gmail.com'
whatsapp=True
tel='+'+phone
assert re.fullmatch('[1-9][0-9]{8,14}',phone)
base=os.getenv('SITE_URL',address).rstrip('/')
assert base.startswith('https://')
mount=urlsplit(base).path+'/'  # '/' on its own domain, or the folder the site sits in.
noindex=os.getenv('NOINDEX')=='1'  # For test copies.
areas=escape(os.getenv('SERVICE_AREAS','Woodstock, Cape Town'))
pages=[
('','Home','Cleaning Services in Woodstock, Cape Town | Pure Quality','Find cleaning services in Woodstock, Cape Town. Compare house cleaning, deep cleans, move-in and move-out cleans and office cleaning. Plan your visit.'),
('services','Services','House, Deep, Move-Out & Office Cleaning | Pure Quality','See what each cleaning service covers, from bathroom fittings and kitchen surfaces to empty cupboards and shared office spaces.'),
('how-it-works','How it works','How to Plan Your Cleaning Visit | Pure Quality','Find out what to include in a cleaning enquiry, how to compare the scope of your quote and what to prepare before your cleaner arrives.'),
('areas','Service areas','Cleaning in Woodstock, Cape Town | Service Area & Access','Check cleaning availability in Woodstock, Cape Town and plan access for flats, estates, houses and offices before arranging a visit.'),
('contact','Contact','Contact Pure Quality Cleaning Services | Woodstock','Call or email Pure Quality Cleaning Services in Woodstock, Cape Town. Send a cleaning enquiry and discuss availability for your home or office.'),
('quote','Get a quote','Request a Cleaning Quote | Pure Quality Cleaning Services','Prepare a personalised cleaning quote request with your suburb, property size, preferred date and cleaning priorities.'),
('privacy','Privacy','Privacy | Pure Quality Cleaning Services','How Pure Quality Cleaning Services handles the details you share in a cleaning enquiry, and what this website does and does not store.')]
icons=['M3 10 12 3l9 7v11h-7v-7h-4v7H3z','M10 3Q10 12 2 13Q10 14 10 22Q11 14 19 13Q11 12 10 3ZM19 2v6m-3-3h6','M3 7l9-4 9 4v11l-9 4-9-4zM3 7l9 4 9-4m-9 4v11M8 5l9 4','M3 21h18M5 21V3h10v18m0-12h5v12M9 7h2m-2 4h2m-2 4h2']
def icon(d):return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
arrow=icon('M4 12h16m-6-6 6 6-6 6')
logo='<a class="brand" href="./"><img src="assets/mark.svg" alt=""><span>Pure Quality<small>Cleaning Services</small></span></a>'
services=[
('Home cleaning','A regular refresh for busy homes.','Dust accessible surfaces, wipe kitchen counters and sinks, clean bathroom fittings, vacuum carpets and mop hard floors. Tell us which rooms you use most and how often you would like a visit.'),
('Deep cleaning','Extra attention for built-up grime.','Focus on areas a quick clean often misses, such as tile grout, skirting boards, door frames and greasy splashbacks. Mention oven interiors or heavy limescale so these can be priced separately.'),
('Move-in & out','A fresh start before the keys change hands.','Plan the clean after furniture leaves or before boxes arrive. Include empty cupboards, shelves, bathrooms and floors. Share your inspection checklist and handover deadline in advance.'),
('Office cleaning','Care for desks and shared spaces.','Cleaning for desks, washrooms, kitchenettes and shared spaces. Tell us how many of each you have. Agree which desks can be wiped, where rubbish goes and when the team can enter without interrupting work.')]
def btn(label='Get a quote',url='quote/'):return f'<a class="btn" href="{url}">{label}{arrow}</a>'
def cards(full=False):
 s=''
 tag='h2' if full else 'h3'
 for i,(name,short,desc) in enumerate(services):
  href=f'quote/?service={i}' if full else f'services/#clean{i}'
  s+=f'<a class="card" id="clean{i}" href="{href}"><i>{icon(icons[i])}</i><{tag}>{escape(name)}</{tag}><p>{desc if full else short}</p><strong>{"Plan this clean" if full else "Learn more"} {arrow}</strong></a>'
 return '<div class="grid'+(' full' if full else '')+'">'+s+'</div>'
def steps(items):
 return ''.join(f'<article><b>0{i+1}</b><div><h2>{h}</h2><p>{p}</p></div></article>' for i,(h,p) in enumerate(items))
def faq(items):
 return '<section class="wrap narrow"><h2>Common questions</h2>'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in items)+'</section>'
def intro(k,h,p):return f'<section class="intro"><div class="wrap"><div class="eyebrow">{k}</div><h1>{h}</h1><p>{p}</p></div></section>'
home=f'''<section class="hero"><img src="assets/kitchen.webp" srcset="assets/kitchen-720.webp 720w, assets/kitchen.webp 1440w" sizes="(max-width:760px) 100vw, 68vw" alt="Cleaner wiping a sunlit kitchen counter with a microfibre cloth" width="1440" height="960" fetchpriority="high"><div class="wrap"><div class="eyebrow">Woodstock, Cape Town</div><h1>A cleaner space.<br><em>A lighter day.</em></h1><p>Come home to clean floors, sparkling bathrooms and a kitchen ready for dinner. We clean homes and offices in Woodstock, Cape Town, from weekly visits to one-off deep cleans.</p><div class="actions">{btn()}<a class="outline" href="#services">Explore services {icon('M12 4v16m-6-6 6 6 6-6')}</a></div></div></section>
<section id="services" class="wrap"><div class="eyebrow">Our services</div><div class="line"><h2>What can we clean for you?</h2><a href="services/">View all services {arrow}</a></div>{cards()}</section>'''+faq([('Which clean should I choose?','Choose home cleaning for everyday upkeep. If grease or soap residue has built up over time, start with a deep clean. For an empty property, choose a move-in or move-out clean.'),('How much will my clean cost?','The size of your space, its condition and any extras affect the quote. Include your room count and priorities so the quote reflects the work involved.'),('Can I request a particular day?','Yes. Include your preferred date and an alternative if you have one. Wait for confirmation before making access arrangements.')])
before,after=Path('sections.html').read_text().split('<!--services-->')
home=home.replace('<section id="services"',before+'<section id="services"').replace('<section class="wrap narrow">',after+'<section class="wrap narrow questions">')
home=home.replace('</details></section>','</details><details><summary>Do I need to provide cleaning products?</summary><p>Confirm who will bring products and equipment when you request a quote. Mention any products you prefer for sensitive surfaces.</p></details><details><summary>Do you clean flats in Woodstock?</summary><p>Yes. Include your floor number, lift access and visitor parking arrangements in your enquiry. Keep entry codes private until the visit is confirmed.</p></details><details><summary>Does an enquiry confirm my booking?</summary><p>No. Agree on the date, time and price with Pure Quality before treating a visit as booked.</p></details></section>')
service=intro('Services','Choose your clean.','Compare the tasks below and pick the closest match. You can add specific rooms or extra tasks to your request.')+'<section class="wrap">'+cards(True)+'</section>'
how=intro('How it works','Plan your cleaning visit.','From the first room count to the final walk-through, here’s how to make the most of your clean.')+'<section class="wrap narrow">'+steps([('Describe your space','Start with your suburb, number of rooms and preferred date. Flag special surfaces such as natural stone, pets in the home and any rooms to skip.'),('Review your quote','Check the tasks, price, supplies and arrival window together. If you want the inside of the fridge cleaned, for example, ask for it to be listed before you confirm.'),('Prepare for the visit','Clear loose items from floors and worktops. Arrange access with reception or security, secure pets and point out your top priorities when the cleaner arrives.'),('Walk through together','Check the agreed areas while the cleaner is still there. If you need regular visits, use this first clean to decide which tasks to repeat each time.')])+'</section>'
area=intro('Service areas','Cleaning in Woodstock.',('We serve '+areas+'. Check your preferred date before booking.') if areas else 'Tell us your suburb and town so we can check travel time and availability for your preferred day.')+'<section class="wrap narrow">'+steps([('Houses and townhouses','Include your nearest cross street in Woodstock and a nearby landmark if your street is hard to find. Mention any restrictions on parking or loading equipment.'),('Flats and gated estates','Let us know if visitors need advance registration or if lift access is limited. Keep entry codes private until your visit is confirmed.'),('Offices and business parks','Include the business park or district, floor number and visitor hours. Mention whether reception needs to arrange access outside office hours.')])+btn('Check my area','quote/?area=1')+'</section>'
options=''.join(f'<option>{escape(n)}</option>' for n,_,_ in services)
channels='WhatsApp or email' if whatsapp else 'email'
def result():
 """The review panel. site.js fills in the message and the links."""
 wa=f'<a class="btn" id="send-whatsapp" target="_blank" rel="noopener">Send on WhatsApp {arrow}</a> ' if whatsapp else ''
 return f'''<div id="result" tabindex="-1" role="region" aria-labelledby="result-title" hidden><h2 id="result-title">Check your message</h2><pre></pre><p>Nothing has been sent yet. Choose how to send it, then press send in {channels}.</p><div class="send">{wa}<a class="btn{" alt" if whatsapp else ""}" id="send-email">Send by email</a> <button type="button" class="btn alt" id="copy">Copy message</button></div></div>'''
# Buttons start disabled so that, without JavaScript, details never end up in the address bar.
def submit(label):return f'<button type="submit" class="btn" disabled>{label} {arrow}</button>'
noscript=f'<noscript><p>This form needs JavaScript. Please call <a class="under" href="tel:{tel}">{phone_shown}</a> or email <a class="under" href="mailto:{email}">{email}</a>.</p></noscript>'
private='<p class="note">Your details go into a message that you send yourself. This website does not store them. <a class="under" href="privacy/">Privacy</a></p>'
contact=intro('Get a quote','Plan your quote.','Choose a clean and describe your space. You can check your message before you send it.').replace('</p></div></section>',f'</p><a class="under" href="tel:{tel}">Call {phone_shown}</a></div></section>',1)+f'''<section class="wrap narrow"><form data-enquiry data-phone="{phone if whatsapp else ''}" data-email="{email}" data-subject="Cleaning quote request" data-greeting="Hello Pure Quality, please confirm availability and pricing."><label class="wide">Your name<input required maxlength="80" name="name" autocomplete="name" data-label="Name"></label><label>Cleaning service<select name="service" data-label="Service">{options}<option>Help me choose</option></select></label><label>Town and suburb<input required maxlength="90" name="area" placeholder="Your area" data-label="Area"></label><label>Property size<input required maxlength="90" name="size" placeholder="e.g. 2 bedrooms, 1 bathroom" data-label="Property size"></label><label>Preferred date (optional)<input type="date" name="day" data-label="Preferred date"></label><label class="wide">Cleaning priorities (optional)<textarea maxlength="600" name="notes" placeholder="Rooms, extra tasks or a preferred frequency" data-label="Priorities"></textarea></label><div class="wide">{private}{submit('Prepare request')}</div></form>{noscript}{result()}</section>'''
enquiry=f'''<form data-enquiry data-phone="{phone if whatsapp else ''}" data-email="{email}" data-subject="Cleaning enquiry" data-greeting="Hello Pure Quality, I have a cleaning enquiry."><label>Your name<input required maxlength="80" name="name" autocomplete="name" data-label="Name"></label><label>What do you need?<textarea required maxlength="800" name="message" data-label="Enquiry"></textarea></label><div>{private}{submit('Prepare message')}</div></form>{noscript}{result()}'''
reach=Path('contact.html').read_text().replace('<!--enquiry-->',enquiry).replace('{tel}',tel).replace('{phone}',phone_shown).replace('{email}',email)
home=home.replace('{tel}',tel).replace('{phone}',phone_shown)
privacy=intro('Privacy','Your details, in plain terms.','What happens to the information you share when you ask us about a clean.')+f'''<section class="wrap narrow prose">
<h2>What this website stores</h2><p>Nothing you type. The quote and contact forms write a message on your own device. It only reaches us when you press send in {channels}.</p><p>This website sets no cookies and uses no advertising or visitor tracking. The company that hosts it may keep short technical logs, such as the network address of each visit, to keep the service secure.</p>
<h2>What we receive</h2><p>If you send the message, we receive what it contains: your name, your area, the details of your space and your request, plus the phone number or email address you send it from. We use this to answer you, prepare a quote and arrange the clean.</p><p>Please leave out entry codes, identity numbers and payment details.</p>
<h2>Services you use to reach us</h2><p>Messages travel through {"WhatsApp or your email provider" if whatsapp else "your email provider"}, which handles them under its own privacy terms.</p>
<h2>Your choices</h2><p>You can ask what we hold about you, ask us to correct it or ask us to delete it. Call <a class="under" href="tel:{tel}">{phone_shown}</a> or email <a class="under" href="mailto:{email}">{email}</a>. If we do not resolve a concern, you can contact South Africa’s <a class="under" href="https://inforegulator.org.za/">Information Regulator</a>.</p></section>'''
org={'@type':'LocalBusiness','name':brand,'telephone':tel,'email':email,'areaServed':'Woodstock, Cape Town'}
org.update({'@id':base+'/#business','url':base+'/','image':base+'/assets/share.jpg','logo':base+'/assets/mark.svg'})

def page(body,idx,title,desc,path,prefix,data=None):
 """Wrap page content in the shared head, header and footer. prefix points at the site root."""
 nav=''.join(f'<a href="{s+"/" if s else "./"}"'+(' aria-current="page"' if i==idx else '')+f'>{n}</a>' for i,(s,n,*_) in enumerate(pages[:5]))
 html=f'''<a class="skip" href="#main">Skip to content</a><header class="wrap">{logo}<nav id="links" aria-label="Main">{nav}</nav>{btn()}<button type="button" id="menu" aria-expanded="false" aria-controls="links" aria-label="Toggle navigation">{icon('M3 6h18M3 12h18M3 18h18')}</button></header><main id="main" tabindex="-1">{body}</main><footer><div class="wrap">{logo}<nav aria-label="Footer">{nav}</nav><div class="legal"><a href="tel:{tel}">{phone_shown}</a><a href="mailto:{email}">{email}</a><a href="privacy/">Privacy</a><span>Pure Quality Cleaning Services, Woodstock, Cape Town</span></div></div></footer>'''
 # Relative links and assets are written from the site root; point them there.
 if prefix!='./':html=re.sub('((?:src|href)=")(?!https:|tel:|mailto:|#|/)(?:\\./)?',lambda m:m[1]+prefix,html)
 meta=''
 if data is None or noindex:meta='<meta name="robots" content="noindex">'
 if data is not None:
  meta+=f'''<meta property="og:site_name" content="{brand}"><meta property="og:locale" content="en_ZA"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image">'''
  meta+=f'''<link rel="canonical" href="{base+path}"><meta property="og:url" content="{base+path}"><meta property="og:image" content="{base}/assets/share.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Cleaner wiping a sunlit kitchen counter">'''
  meta+=f'<script type="application/ld+json">{json.dumps(data)}</script>'
 extra=f'<link rel="stylesheet" href="{prefix}assets/contact.css">' if idx==4 else ''
 return f'''<!doctype html><html lang="en-ZA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}</title><meta name="description" content="{escape(desc)}"><meta name="theme-color" content="#007e73">{meta}<link rel="icon" href="{prefix}assets/mark.svg"><link rel="stylesheet" href="{prefix}assets/site.css">{extra}<script defer src="{prefix}assets/site.js"></script></head><body>{html}</body></html>'''

for idx,(slug,name,title,desc) in enumerate(pages):
 path='/'+(slug+'/' if slug else '')
 body=[home,service,how,area,reach,contact,privacy][idx]
 if idx<4:body+=f'<aside aria-label="Get a quote"><h2>Ready for a fresh start?</h2>{btn()}</aside>'
 data={'@context':'https://schema.org','@type':'ContactPage' if idx==4 else 'WebPage','name':title,'description':desc,'inLanguage':'en-ZA','about':org}
 if idx==1:data['mainEntity']=[{'@type':'Service','name':n,'areaServed':'Woodstock, Cape Town','description':d,'provider':{'@type':'LocalBusiness','name':brand}} for n,_,d in services]
 data.update({'url':base+path,'isPartOf':{'@type':'WebSite','name':brand,'url':base+'/'}})
 if idx:data['breadcrumb']={'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':base+'/'},{'@type':'ListItem','position':2,'name':name,'item':base+path}]}
 dest=out/slug
 dest.mkdir(exist_ok=True)
 (dest/'index.html').write_text(page(body,idx,title,desc,path,'../' if slug else './',data))
missing=intro('Page not found','We can’t find that page.','The link may be old or mistyped. Head back to the homepage, or call us and we’ll help.')+f'<section class="wrap narrow"><div class="actions">{btn("Go to the homepage","./")}<a class="outline" href="tel:{tel}">Call {phone_shown}</a></div></section>'
# The 404 page answers at any depth, so its links start at the site's full path.
(out/'404.html').write_text(page(missing,None,'Page not found | Pure Quality Cleaning Services','This page could not be found.','',mount))
# Search engines only read robots.txt at the top of a domain.
if mount=='/':(out/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n')
else:(out/'robots.txt').unlink(missing_ok=True)
(out/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+base+'/'+(s+'/' if s else '')+'</loc></url>' for s,*_ in pages)+'</urlset>')
(out/'.htaccess').write_text(Path('htaccess.txt').read_text().replace('{mount}',mount).replace('{slugs}','|'.join(s for s,*_ in pages if s)))
