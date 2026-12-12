from pathlib import Path
import json, os, re
from html import escape
out=Path('dist')
brand='Pure Quality Cleaning Services'
base=os.getenv('SITE_URL','https://www.faraios.com/b/pure-quality-cleaning-services').rstrip('/')
phone=os.getenv('WHATSAPP','')
if phone: assert re.fullmatch('[1-9][0-9]{8,14}',phone)
areas=escape(os.getenv('SERVICE_AREAS','Woodstock, Cape Town'))
pages=[
('','Home','Cleaning Services in Woodstock, Cape Town | Pure Quality','Find cleaning services in Woodstock, Cape Town. Compare house cleaning, deep cleans, move-in and move-out cleans and office cleaning. Plan your visit.'),
('services','Services','House, Deep, Move-Out & Office Cleaning | Pure Quality','See what each cleaning service covers, from bathroom fittings and kitchen surfaces to empty cupboards and shared office spaces.'),
('how-it-works','How it works','How to Plan Your Cleaning Visit | Pure Quality','Find out what to include in a cleaning enquiry, how to compare the scope of your quote and what to prepare before your cleaner arrives.'),
('areas','Service areas','Cleaning in Woodstock, Cape Town | Service Area & Access','Check cleaning availability in Woodstock, Cape Town and plan access for flats, estates, houses and offices before arranging a visit.'),
('contact','Contact','Contact Pure Quality Cleaning Services | Woodstock','Call or email Pure Quality Cleaning Services in Woodstock, Cape Town. Send a cleaning enquiry and discuss availability for your home or office.'),
('quote','Get a quote','Request a Cleaning Quote | Pure Quality Cleaning Services','Prepare a personalised cleaning quote request with your suburb, property size, preferred date and cleaning priorities.')]
icons=['M3 10 12 3l9 7v11h-7v-7h-4v7H3z','M10 3Q10 12 2 13Q10 14 10 22Q11 14 19 13Q11 12 10 3ZM19 2v6m-3-3h6','M3 7l9-4 9 4v11l-9 4-9-4zM3 7l9 4 9-4m-9 4v11M8 5l9 4','M3 21h18M5 21V3h10v18m0-12h5v12M9 7h2m-2 4h2m-2 4h2']
def icon(d):return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
arrow=icon('M4 12h16m-6-6 6 6-6 6')
logo='<a class="brand" href="./"><img src="assets/mark.svg" alt=""><span>Pure Quality<small>Cleaning Services</small></span></a>'
services=[
('Home cleaning','A regular refresh for busy homes.','Dust accessible surfaces, wipe kitchen counters and sinks, clean bathroom fittings, vacuum carpets and mop hard floors. Tell us which rooms you use most and how often you would like a visit.'),
('Deep cleaning','Extra attention for built-up grime.','Focus on areas a quick clean often misses, such as tile grout, skirting boards, door frames and greasy splashbacks. Mention oven interiors or heavy limescale so these can be priced separately.'),
('Move-in & out','A fresh start before the keys change hands.','Plan the clean after furniture leaves or before boxes arrive. Include empty cupboards, shelves, bathrooms and floors. Share your inspection checklist and handover deadline in advance.'),
('Office cleaning','Care for desks and shared spaces.','Specify the number of desks, washrooms and kitchenettes. Agree which desks can be wiped, where rubbish goes and when the team can enter without interrupting work.')]
def btn(label='Get a quote',url='quote/'):return f'<a class="btn" href="{url}">{label}{arrow}</a>'
def cards(full=False):
 s=''
 for i,(name,short,desc) in enumerate(services):
  href=f'quote/?service={i}' if full else f'services/#clean{i}'
  s+=f'<a class="card" id="clean{i}" href="{href}"><i>{icon(icons[i])}</i><h3>{name}</h3><p>{desc if full else short}</p><strong>{"Plan this clean" if full else "Learn more"} {arrow}</strong></a>'
 return '<div class="grid'+(' full' if full else '')+'">'+s+'</div>'
def steps(items):
 return ''.join(f'<article><b>0{i+1}</b><div><h2>{h}</h2><p>{p}</p></div></article>' for i,(h,p) in enumerate(items))
def faq(items):
 return '<section class="wrap narrow"><h2>Common questions</h2>'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in items)+'</section>'
def intro(k,h,p):return f'<section class="intro"><div class="wrap"><div class="eyebrow">{k}</div><h1>{h}</h1><p>{p}</p></div></section>'
home=f'''<section class="hero"><img src="assets/kitchen.webp" alt="Cleaner wiping a sunlit kitchen counter with a microfibre cloth" width="1440" height="960" fetchpriority="high"><div class="wrap"><div class="eyebrow">Woodstock, Cape Town</div><h1>A cleaner space.<br><em>A lighter day.</em></h1><p>Come home to clean floors, sparkling bathrooms and a kitchen ready for dinner. We clean homes and offices in Woodstock, Cape Town, from weekly visits to one-off deep cleans.</p><div class="actions">{btn()}<a class="outline" href="#services">Explore services {icon('M12 4v16m-6-6 6 6 6-6')}</a></div></div></section>
<section id="services" class="wrap"><div class="eyebrow">Our services</div><div class="line"><h2>What can we clean for you?</h2><a href="services/">View all services {arrow}</a></div>{cards()}</section>'''+faq([('Which clean should I choose?','Choose home cleaning for everyday upkeep. If grease or soap residue has built up over time, start with a deep clean. For an empty property, choose a move-in or move-out clean.'),('How much will my clean cost?','The size of your space, its condition and any extras affect the quote. Include your room count and priorities so the quote reflects the work involved.'),('Can I request a particular day?','Yes. Include your preferred date and an alternative if you have one. Wait for confirmation before making access arrangements.')])
before,after=Path('sections.html').read_text().split('<!--services-->')
home=home.replace('<section id="services"',before+'<section id="services"').replace('<section class="wrap narrow">',after+'<section class="wrap narrow questions">')
home=home.replace('</details></section>','</details><details><summary>Do I need to provide cleaning products?</summary><p>Confirm who will bring products and equipment when you request a quote. Mention any products you prefer for sensitive surfaces.</p></details><details><summary>Do you clean flats in Woodstock?</summary><p>Yes. Include your floor number, lift access and visitor parking arrangements in your enquiry. Keep entry codes private until the visit is confirmed.</p></details><details><summary>Does an enquiry confirm my booking?</summary><p>No. Agree on the date, time and price with Pure Quality before treating a visit as booked.</p></details></section>')
service=intro('Services','Choose your clean.','Compare the tasks below and pick the closest match. You can add specific rooms or extra tasks to your request.')+'<section class="wrap">'+cards(True)+'</section>'
how=intro('How it works','Plan your cleaning visit.','From the first room count to the final walk-through, here’s how to make the most of your clean.')+'<section class="wrap narrow">'+steps([('Describe your space','Start with your suburb, number of rooms and preferred date. Flag special surfaces such as natural stone, pets in the home and any rooms to skip.'),('Review your quote','Check the tasks, price, supplies and arrival window together. If you want the inside of the fridge cleaned, for example, ask for it to be listed before you confirm.'),('Prepare for the visit','Clear loose items from floors and worktops. Arrange access with reception or security, secure pets and point out your top priorities when the cleaner arrives.'),('Walk through together','Check the agreed areas while the cleaner is still there. If you need regular visits, use this first clean to decide which tasks to repeat each time.')])+'</section>'
area=intro('Service areas','Cleaning in Woodstock.',('We serve '+areas+'. Check your preferred date before booking.') if areas else 'Tell us your suburb and town so we can check travel time and availability for your preferred day.')+'<section class="wrap narrow">'+steps([('Houses and townhouses','Include your nearest cross street in Woodstock and a nearby landmark if your street is hard to find. Mention any restrictions on parking or loading equipment.'),('Flats and gated estates','Let us know if visitors need advance registration or if lift access is limited. Keep entry codes private until your visit is confirmed.'),('Offices and business parks','Include the business park or district, floor number and visitor hours. Mention whether reception needs to arrange access outside office hours.')])+btn('Check my area','quote/?area=1')+'</section>'
options=''.join(f'<option>{n}</option>' for n,_,_ in services)
contact=intro('Contact','Plan your quote.','Choose a clean and describe your space. You can review your request before sharing it.')+f'''<section class="wrap narrow"><form data-phone="{phone}"><label>Cleaning service<select name="service">{options}<option>Help me choose</option></select></label><label>Town and suburb<input required maxlength="90" name="area" placeholder="Your area"></label><label>Property size<input required maxlength="90" name="size" placeholder="e.g. 2 bedrooms, 1 bathroom"></label><label>Preferred date (optional)<input type="date" name="day"></label><label class="wide">Cleaning priorities (optional)<textarea maxlength="600" name="notes" placeholder="Rooms, extra tasks or a preferred frequency"></textarea></label><button class="btn">Prepare request {arrow}</button></form><noscript>Enable JavaScript to prepare your request.</noscript><div id="result" hidden><h2>Your quote request</h2><pre></pre><p>Nothing has been sent. {'Review and send on WhatsApp.' if phone else 'Copy your request and paste it into the <a class="under" href="contact/#enquire">enquiry form</a>.'}</p><button class="btn" id="copy">Copy request</button> <a id="send" class="btn" hidden>Open WhatsApp</a></div></section>'''
for idx,(slug,name,title,desc) in enumerate(pages):
 root='../' if slug else './'
 url=base+'/'+(slug+'/' if slug else '')
 nav=''.join(f'<a href="{s+"/" if s else "./"}"'+(' aria-current="page"' if i==idx else '')+f'>{n}</a>' for i,(s,n,*_) in enumerate(pages[:5]))
 if idx==5: contact=contact.replace('</p></div></section>','</p><a class="under" href="tel:0603375800">Call 060 337 5800</a></div></section>',1)
 body=[home,service,how,area,Path("contact.html").read_text(),contact][idx]
 if idx<4:body+=f'<aside><h2>Ready for a fresh start?</h2>{btn()}</aside>'
 html=f'''<header class="wrap">{logo}<nav id="links">{nav}</nav>{btn()}<button id="menu" aria-expanded="false" aria-controls="links" aria-label="Toggle navigation">{icon('M3 6h18M3 12h18M3 18h18')}</button></header><main>{body}</main><footer><div class="wrap">{logo}<nav>{nav}</nav><span>Powered by <a href="https://www.faraios.com/">FaraiOS</a></span></div></footer>'''
 if slug:html=re.sub('((?:src|href)=")(?!https:|tel:|mailto:|#)',r'\1../',html).replace('.././"','../"')
 data={'@context':'https://schema.org','@type':'ContactPage' if idx==4 else 'WebPage','name':title,'description':desc,'url':url,'isPartOf':{'@type':'WebSite','name':brand,'url':base+'/'},'about':{'@type':'Organization','name':brand,'url':base+'/'}}
 if idx==1:data['mainEntity']=[{'@type':'Service','name':n,'areaServed':'Woodstock, Cape Town','description':d,'provider':data['about']} for n,_,d in services]
 dest=out/slug
 dest.mkdir(exist_ok=True)
 extra='<link rel="stylesheet" href="../assets/contact.css">' if idx==4 else ''
 (dest/'index.html').write_text(f'''<!doctype html><html lang="en-ZA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:image" content="{base}/assets/kitchen.webp"><link rel="icon" href="{root}assets/mark.svg"><link rel="stylesheet" href="{root}assets/site.css">{extra}<script type="application/ld+json">{json.dumps(data)}</script><script defer src="{root}assets/site.js"></script></head><body>{html}</body></html>''')
(out/'sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+base+'/'+(s+'/' if s else '')+'</loc></url>' for s,*_ in pages)+'</urlset>')
