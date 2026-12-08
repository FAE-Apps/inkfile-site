"""Builds Inkfile's public pages from the app repo's legal text.

Usage: python3 build.py <path to the sittings repo>
Rebuild after any change to docs/legal/*.md in the app repo, so the web copy matches the in-app copy.
"""
import html
import pathlib
import re
import sys

import markdown

APP = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '../sittings')
OUT = pathlib.Path(__file__).parent
EMAIL = 'mike@formeragencyexecs.com'
NAME = 'Inkfile: Tattoo Records'


def page(title, sub, body):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(sub)} · {html.escape(NAME)}</title><link rel="stylesheet" href="style.css"></head><body><main>
<header><img src="icon.png" alt=""><div><h1>{html.escape(title)}</h1><small>{html.escape(sub)}</small></div></header>
{body}
<nav><a href="index.html">Support</a><a href="privacy.html">Privacy Policy</a><a href="terms.html">Terms of Use</a></nav>
</main></body></html>
"""


def legal(name):
    text = (APP / 'docs' / 'legal' / f'{name}.md').read_text()
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    meta = dict(line.split(': ', 1) for line in m.group(1).splitlines())
    body = markdown.markdown(text[m.end():], extensions=['extra'])
    head = f'<p class="muted">Version {meta["version"]} · effective {meta["effective"]}</p>'
    return meta['title'], head + body


for name in ('privacy', 'terms'):
    title, body = legal(name)
    (OUT / f'{name}.html').write_text(page('Inkfile', title, body))

support = f"""<p>Inkfile keeps a tattoo artist's studio records on their own iPhone: clients, multi-session projects, deposits, consent forms signed at the counter, and procedure records with ink and needle lot numbers.</p>
<h2>Contact</h2>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>. We usually reply within two business days. Please don't send client records or health information by email.</p>
<h2>Common questions</h2>
<p><strong>What does Pro cost, and what's free?</strong><br>Inkfile Pro is $9.99 a month or $79 a year, with a 14-day free trial for new subscribers. Without Pro, every record you've made stays viewable and exportable, and safety notices keep working.</p>
<p><strong>How do I cancel or change my subscription?</strong><br>Go to <a href="https://apps.apple.com/account/subscriptions">your App Store subscriptions</a>, or in the app open the Pro screen and tap Manage subscription. Cancel at least 24 hours before the period ends to avoid the next charge; Pro stays on until the end of the period you paid for.</p>
<p><strong>I bought Pro on another device. How do I get it here?</strong><br>Open the Pro screen and tap Restore purchases while signed in with the same Apple ID.</p>
<p><strong>Where are my records stored?</strong><br>Only on your device, encrypted. They aren't in iCloud or device backups, and we never receive them. Use Settings › Backup &amp; export to keep your own encrypted backup.</p>
<p><strong>Does Inkfile give legal or medical advice?</strong><br>No. Inkfile is a record-keeping tool. Consent and aftercare templates are starting points; you decide what your state or county requires.</p>
"""
(OUT / 'index.html').write_text(page('Inkfile', 'Support', support))
(OUT / 'support.html').write_text(page('Inkfile', 'Support', support))
print('built', sorted(p.name for p in OUT.glob('*.html')))
