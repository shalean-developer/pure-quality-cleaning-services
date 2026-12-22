#!/usr/bin/env python3
"""Stand-in for the FaraiOS /index.php front controller. Test use only.

It copies the field layout seen on the development site so the branded page can
be tested without sending an enquiry. It does not test FaraiOS itself.
"""
import os,sys
from urllib.parse import parse_qs
mode=os.path.join(os.path.dirname(os.path.abspath(__file__)),'mode')
broken=open(mode).read() if os.path.exists(mode) else ''
print('Content-Type: text/html; charset=utf-8')
if broken=='500':
    print('Status: 500\n\nerror');sys.exit()
print()
if os.environ['REQUEST_METHOD']=='POST':
    data=parse_qs(sys.stdin.read(int(os.environ.get('CONTENT_LENGTH') or 0)))
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'posts'),'a') as f:f.write(repr(data)+'\n')
    print('<!doctype html><title>Received</title><h1>STUB RECEIVED</h1>')
else:
    action='https://evil.example/contact#enquire' if broken=='evil' else '/b/pure-quality-cleaning-services/contact#enquire'
    print(f'''<!doctype html><title>Native</title><section id="enquire"><form method="post" action="{action}">
<input type="hidden" name="token" value="test-token"><div class="spam-field"><label>Leave blank<input name="website"></label></div>
<div class="enquiry-fields"><label class="enquiry-wide">Your name<input name="name" required></label><label>Email address<input type="email" name="email"></label><label>Phone number<input type="tel" name="phone"></label></div>
<small>Enter an email or phone number.</small><label>What do you need?<textarea name="message" required maxlength="2000"></textarea></label>
<p class="enquiry-privacy">Your details are shared privately. <a href="/privacy.html#enquiries">How this enquiry uses your data</a></p><button type="submit">Send enquiry</button></form></section>''')
