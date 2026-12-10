"""Generate privacy.html and terms.html with the site's header, styles and footer.
Run: python3 tools/build_legal.py   (from the repo root)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_trades import L, idx, SITE, ROOT

UPDATED = "December 10, 2026"
PAGES = {
 "privacy": ("Privacy Policy", "How Kugi AI handles the details you send through the audit form.", f"""
<p>This page explains what Kugi AI collects on this website and what happens to it. Last updated {UPDATED}.</p>
<h2>What we collect</h2>
<p>Only what you type into the audit request form: your name, company, email, trade, and anything optional you add, such as a phone number, the job software you use, a message, and the best time to reach you.</p>
<h2>How we use it</h2>
<p>To reply about your free audit and, if you become a client, to set up and run the automations you agreed to. We don't add you to a mailing list or send marketing texts without asking first.</p>
<h2>Who else handles it</h2>
<p>Form submissions are delivered by Formspree, which passes them to our inbox. This site is hosted on Cloudflare. We may use privacy-friendly analytics that count visits without identifying you. We never sell or rent your details.</p>
<h2>Client data</h2>
<p>When we set up automations for a client, their customer data stays in the client's own accounts (job software, email, review profiles). We access it only through our own user seat, to set up, monitor and fix their automations, and our access is removed when the service ends.</p>
<h2>Keeping and deleting</h2>
<p>We keep form messages only as long as needed to reply and keep a record of our conversation. To see, correct or delete what you've sent, ask through the form and we'll handle it within 30 days.</p>
<h2>Questions</h2>
<p>Send any privacy question through the <a href="/#contact">contact form</a>.</p>
"""),
 "terms": ("Terms of Service", "The plain-language terms for Kugi AI audits and automation services.", f"""
<p>These terms cover this website and Kugi AI's services. Last updated {UPDATED}. Each client also signs a short written agreement before work starts; if the two differ, the signed agreement wins.</p>
<h2>Who we are</h2>
<p>Kugi AI is run by an independent contractor who sets up and manages automations for small businesses. We're not your employee, and you're not locked into our tools.</p>
<h2>Free audit</h2>
<p>The 20-minute audit is free and comes with no obligation. Any quote we give afterwards is fixed for 30 days.</p>
<h2>Services and pricing</h2>
<p>Plans and prices are listed on the <a href="/#pricing">pricing section</a>. Setup fees are paid before setup starts. Monthly fees cover monitoring, fixes and the monthly report. Software subscriptions, add-ons, texting and AI usage are billed to you directly by those providers.</p>
<h2>Term and cancelling</h2>
<p>Plans run month to month, and you can cancel with 30 days' notice. We suggest giving it about 60 days before judging results. Founding clients get their setup fee back if they cancel within the first 30 days; otherwise setup fees aren't refundable once setup has started.</p>
<h2>Your accounts</h2>
<p>Everything we set up lives in accounts you own. You add us as a user; we never ask for your own login. When the service ends, you keep the accounts and the automations, and we remove our access.</p>
<h2>Texting and compliance</h2>
<p>We set up texting to follow US texting rules: carrier registration through your software, clear sender identification and STOP handling. You're responsible for having your customers' consent where the law requires it, and for the content you approve.</p>
<h2>Limits</h2>
<p>We work hard to keep automations running, but third-party services can fail. We fix problems within 1 business day once we know about them. Our total liability is limited to the fees you paid in the previous 3 months.</p>
<h2>Questions</h2>
<p>Ask anything about these terms through the <a href="/#contact">contact form</a>.</p>
"""),
}

def build(slug):
    title, desc, body = PAGES[slug]
    url = f"{SITE}/{slug}"
    hi = idx(lambda l: "fonts.googleapis.com/css2" in l)
    head = "\n".join(L[:hi + 1])
    head = re.sub(r"<title>.*?</title>", f"<title>{title} | Kugi AI</title>", head)
    head = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{desc}">', head)
    head = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{title} | Kugi AI">', head)
    head = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{desc}">', head)
    head = head.replace(f'<link rel="canonical" href="{SITE}/">', f'<link rel="canonical" href="{url}">')
    head = head.replace(f'<meta property="og:url" content="{SITE}/">', f'<meta property="og:url" content="{url}">')
    s0 = idx(lambda l: l.strip() == "<style>")
    mi = idx(lambda l: l.startswith("<main"))
    top = "\n".join(L[s0:mi])
    top = top.replace('<a class="logo" href="#top">', '<a class="logo" href="/">')
    for a in ["services", "work", "why", "pricing", "faq", "contact"]:
        top = top.replace(f'href="#{a}"', f'href="/#{a}"')
    main = f'''<main id="top">
<style>.legal{{max-width:72ch;padding-block:72px 96px}}.legal h1{{font-size:clamp(32px,5vw,44px);line-height:1.1;margin-bottom:16px}}.legal h2{{font-size:20px;margin:32px 0 8px}}.legal p{{color:var(--soft);margin-bottom:12px}}.legal .note{{font-size:14px;margin-top:32px}}</style>
<article class="wrap legal">
<h1>{title}</h1>
{body.strip()}
<p class="note">These pages describe how Kugi AI works in plain language. They are not legal advice.</p>
</article>
</main>'''
    ti = idx(lambda l: l.strip() == "</main>")
    tail = "\n".join(L[ti + 1:])
    tail = tail.replace('<a class="logo" href="#top">', '<a class="logo" href="/">')
    for a in ["services", "work", "why", "pricing", "faq", "contact"]:
        tail = tail.replace(f'href="#{a}"', f'href="/#{a}"')
    return "\n".join([head, top, main, tail])

if __name__ == "__main__":
    for slug in PAGES:
        html = build(slug)
        assert "handoff" not in html.lower()
        open(os.path.join(ROOT, slug + ".html"), "w").write(html)
        print("wrote", slug + ".html", len(html))
