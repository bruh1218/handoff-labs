"""Generate the trade landing pages from index.html (shared styles, header, form, footer).
Run: python3 tools/build_trades.py   (from the repo root)"""
import json, re, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://kugiai.pages.dev"
BRAND = "Kugi AI"
L = open(os.path.join(ROOT, "index.html")).read().split("\n")

def idx(pred, start=0):
    for i in range(start, len(L)):
        if pred(L[i]):
            return i
    raise ValueError("marker not found")

def section(marker):
    """Lines of the <section> whose opening line contains marker, with its preceding <style> block."""
    s = idx(lambda l: l.startswith("<section") and marker in l)
    st = s
    while st > 0 and L[st - 1].strip() != "<style>" and not L[st - 1].startswith("<section") and L[st - 1].strip() != "</section>":
        st -= 1
    if st > 0 and L[st - 1].strip() == "<style>":
        st -= 1
    e = idx(lambda l: l.strip() == "</section>", s)
    return "\n".join(L[st:e + 1])

def css_of(marker):
    s = idx(lambda l: l.startswith("<section") and marker in l)
    st = idx(lambda l: l.strip() == "<style>", max(0, s - 40))
    while True:  # nearest <style> before the section
        nxt = [i for i in range(st + 1, s) if L[i].strip() == "<style>"]
        if not nxt:
            break
        st = nxt[-1]
    return "\n".join(L[st:s])

CHK = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
ICONS = [
    '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/>',
    '<path d="M8 2v4M16 2v4M3 10h18"/><rect x="3" y="4" width="18" height="18" rx="2"/>',
    '<path d="M3 3h18v18H3z"/><path d="M3 9h18M9 21V9"/>',
]
PRICE_FAQ = ("Missed call text back comes in the Starter plan with estimate follow-up and review requests: $297 a month plus a $297 one-time setup. "
             "The 3 founding clients pay $150 a month plus $100 setup, refunded if they leave within 30 days. Any texting or AI fees from your software stay on your own bill.")
SPEED = ("If texting isn't switched on in your software yet, it needs US carrier approval, which runs through your software. "
         "I help you file it on day one; it can add a few days.")

TRADES = [
 dict(slug="missed-call-text-back-hvac", label="HVAC", option="HVAC", plural="HVAC companies",
  title="Missed Call Text Back for HVAC Companies | Kugi AI",
  desc="Missed call text back for HVAC companies: no-heat and no-cool calls get a text in seconds, urgent calls reach your on-call tech, and quotes get followed up.",
  h1="Missed call text back for HVAC companies",
  lede="Your techs are in attics and on rooftops, so calls still get answered. Every missed call gets a text in seconds, urgent ones reach your on-call tech, and booked jobs land in your schedule.",
  software="Works with ServiceTitan, Housecall Pro and Jobber",
  co="Ridgeline HVAC", ava="RH",
  aria="Sample text conversation: a missed call at 8:52 PM gets an automatic text, the customer replies that their furnace is blowing cold air, and the on-call tech is alerted to call back within 10 minutes.",
  convo=[("sys","Missed call · 8:52 PM"),("out","Sorry we missed you! This is Ridgeline HVAC's assistant. What's going on, and what's the address?"),("t r","8:52 PM"),("in","Furnace is blowing cold air and it's 30 degrees out. 22 Elm Ave."),("t","8:54 PM"),("out","That sounds urgent. I've alerted our on-call tech, who will call you within 10 minutes."),("in","Thank you!!")],
  toast=("On-call tech alerted","No heat · 22 Elm Ave"),
  pains=[("On the job","Techs in attics, crawl spaces and on rooftops can't pick up, so callers try the next company on Google."),
         ("After hours","No-heat and no-cool calls come at night and on weekends, when the office line goes to voicemail."),
         ("Big quotes","System replacement estimates go cold when nobody has time to follow up.")],
  cards=[("Answer every call",["Missed call text back with AI intake","Urgent words alert your on-call tech","After-hours calls get a reply, not voicemail","Web and Google leads answered within a minute"]),
         ("Close replacement quotes",["Estimate follow-up on day 2, 5 and 10","Stops the moment the customer replies","Financing and rebate questions sent to you","Deposit requests on approved quotes"]),
         ("Fill the slow season",["Spring and fall tune-up reminders","Maintenance plan renewals and billing","Review requests to every customer after each job","Rebooking asks for past customers"]),
         ("Run the office",["Booked jobs added to your schedule","On-my-way texts from your techs","Payments synced to QuickBooks","A monthly report on calls caught and jobs booked"])],
  build=dict(viz=[("out","Sorry we missed you! What's going on, and what's the address?"),("in","No heat upstairs. 22 Elm Ave."),("out","On-call tech alerted. Expect a call in 10 minutes.")],
             who="HVAC company, 8 techs · fictional", h3="Missed-call rescue",
             p='After-hours and on-the-job calls never hit voicemail. Urgent words like "no heat" page the on-call tech right away.',
             stack="Set up in Jobber: Receptionist text-back and urgent-call routing",
             gets=["Every missed call answered by text within seconds, day or night.","Emergencies routed to the on-call tech, with the address and problem already collected.","Routine requests offered two appointment times and booked straight into the schedule.","A monthly report showing calls caught, jobs booked and anything that needed a person."]),
  faqs=[("Does it work with ServiceTitan, Housecall Pro or Jobber?","In most cases, yes. I set up the job software you already use, so booked calls land in your schedule. The free audit confirms exactly what your plan allows, and if your plan lacks a feature, I show you the cheapest fix before you pay anything."),
        ("What happens with emergency calls?",'Words like "no heat", "no cool" or "water leak" alert your on-call tech right away. If someone mentions a gas smell or carbon monoxide alarm, the reply first tells them to leave the house and call their gas company or 911.'),
        ("Can it send tune-up reminders?","Yes, to customers who agreed to get texts from you. Everyone else gets tune-up reminders by email. Every text says it's from your company and honors STOP."),
        ("How much does it cost for an HVAC company?",PRICE_FAQ),
        ("How fast can it be running?","Most HVAC companies are live within two weeks of the audit. "+SPEED)]),
 dict(slug="missed-call-text-back-plumbers", label="Plumbing", option="Plumbing", plural="plumbers",
  title="Missed Call Text Back for Plumbers | Kugi AI",
  desc="Missed call text back for plumbers: leak and no-water calls get a text in seconds, your on-call plumber gets alerted, and water heater and repipe quotes get followed up.",
  h1="Missed call text back for plumbers",
  lede="You can't answer with your hands under a sink. Every missed call gets a text in seconds, leaks and burst pipes reach your on-call plumber, and booked jobs land in your schedule.",
  software="Works with Housecall Pro, Jobber and ServiceTitan",
  co="Bright Path Plumbing", ava="BP",
  aria="Sample text conversation: a missed call at 7:10 AM gets an automatic text, the customer replies that their water heater is leaking, and the on-call plumber is alerted to call back within 15 minutes.",
  convo=[("sys","Missed call · 7:10 AM"),("out","Sorry we missed you! This is Bright Path Plumbing's assistant. What's going on, and what's the address?"),("t r","7:10 AM"),("in","Water heater is leaking all over the garage. 9 Pine Ct."),("t","7:11 AM"),("out","Sorry about that! If it's safe, turn off the cold-water valve on top of the heater. Our on-call plumber will call you within 15 minutes."),("in","Done, thank you")],
  toast=("On-call plumber alerted","Leak · 9 Pine Ct"),
  pains=[("Hands full","Plumbers under sinks and in crawl spaces can't pick up, so the caller tries the next plumber on the list."),
         ("Burst pipes","Leak and flooding calls come at 2 AM and on holidays. Whoever replies first gets the job."),
         ("Big quotes","Water heater, repipe and sewer line estimates go cold while everyone is out on calls.")],
  cards=[("Answer every call",["Missed call text back with AI intake","Leak, flood and no-water words alert the on-call plumber","After-hours calls get a reply, not voicemail","Web, Google and LSA leads answered within a minute"]),
         ("Close big quotes",["Water heater, repipe and sewer line follow-up on day 2, 5 and 10","Stops the moment the customer replies","Financing questions sent to you","Deposit requests on approved quotes"]),
         ("Bring customers back",["Water heater flush and drain maintenance reminders, with consent","Review requests to every customer after each job","Rebooking asks for past customers","Seasonal frozen-pipe tips by email"]),
         ("Run the office",["Booked jobs added to your schedule","On-my-way texts from your plumbers","Payments synced to QuickBooks","A monthly report on calls caught and jobs booked"])],
  build=dict(viz=[("out","Hi Dana, any questions on the water heater quote?"),("in","Can you do Thursday morning?"),("out","Booked! Thursday at 8 AM. See you then.")],
             who="Plumbing company, 5 trucks · fictional", h3="Estimate chaser",
             p="Quotes for water heaters, repipes and sewer lines get friendly follow-ups on day 2, 5 and 10, and stop the moment the customer replies.",
             stack="Set up in Housecall Pro: automatic estimate follow-ups",
             gets=["Every quote followed up without anyone having to remember.","Replies land in one inbox, and yes-answers turn into booked jobs.","Leak and no-water calls routed to the on-call plumber with the address collected.","A monthly report showing quotes won, calls caught and jobs booked."]),
  faqs=[("Does it work with Housecall Pro, Jobber or ServiceTitan?","In most cases, yes. I set up the job software you already use, so booked calls land in your schedule. The free audit confirms exactly what your plan allows, and if your plan lacks a feature, I show you the cheapest fix before you pay anything."),
        ("What about emergency calls at 2 AM?",'Words like "burst", "flooding" or "no water" alert your on-call plumber right away. The reply can share one safe first step, like shutting off the main water valve, while help is on the way.'),
        ("Will quote follow-ups feel pushy?","No. It's three short, friendly messages over ten days, in wording you approve, and it stops the moment the customer replies."),
        ("How much does it cost for a plumbing company?",PRICE_FAQ),
        ("How fast can it be running?","Most plumbing companies are live within two weeks of the audit. "+SPEED)]),
 dict(slug="missed-call-text-back-roofers", label="Roofing", option="Roofing", plural="roofers",
  title="Missed Call Text Back for Roofers | Kugi AI",
  desc="Missed call text back for roofers: storm calls get a text in seconds asking for photos and the address, inspections get booked, and estimates get followed up.",
  h1="Missed call text back for roofers",
  lede="Your crews are on roofs, not phones. Every missed call gets a text in seconds, storm-damage leads send photos before anyone climbs a ladder, and inspections land in your schedule.",
  software="Works with JobNimbus, AccuLynx and Jobber",
  co="Summit Ridge Roofing", ava="SR",
  aria="Sample text conversation: a missed call at 4:40 PM gets an automatic text, the homeowner reports storm damage and sends photos, and an inspection is added to the schedule.",
  convo=[("sys","Missed call · 4:40 PM"),("out","Sorry we missed you! This is Summit Ridge Roofing's assistant. What happened, and what's the address?"),("t r","4:40 PM"),("in","Storm tore off shingles and there's a leak in the bedroom. 14 Birch Rd."),("t","4:42 PM"),("out","Sorry to hear that. Can you text 2 or 3 photos of the damage? We'll get you on the inspection list."),("in","Sent 3 photos")],
  toast=("Inspection booked","Storm damage · 3 photos"),
  pains=[("On the roof","Crews on a roof can't answer, and homeowners with a leak call the next roofer right away."),
         ("Storm weeks","After hail or wind, calls spike overnight. The first company to reply books the inspection."),
         ("Long estimates","Replacement quotes take weeks to decide, and follow-up slips while crews are busy.")],
  cards=[("Answer every call",["Missed call text back with AI intake","Photo and address intake by text","Storm-week overflow handled automatically","Web and Google leads answered within a minute"]),
         ("Close more estimates",["Estimate follow-up on day 2, 5 and 10","Stops the moment the homeowner replies","Reminders before inspections and appointments","Deposit requests on signed jobs"]),
         ("Reviews and referrals",["Review requests to every customer after each job","Referral asks to happy homeowners","Annual roof check reminders, with consent","Photo updates when a job is done"]),
         ("Run the office",["Inspections added to JobNimbus, AccuLynx or Jobber","On-my-way texts from your crews","Payments synced to QuickBooks","A monthly report on calls caught and jobs booked"])],
  build=dict(viz=[("out","Can you text 2 or 3 photos of the damage?"),("in","Sent 3 photos"),("out","Got them. A roofer will confirm your inspection time tonight.")],
             who="Roofing company, 3 crews · fictional", h3="Storm-week photo intake",
             p="After a storm, every caller gets a text asking for photos and the address. Leads arrive sorted by urgency, with pictures, before anyone climbs a ladder.",
             stack="Set up in JobNimbus: Engage texting and stage automations",
             gets=["Every storm call answered by text within seconds, even on the busiest day.","Photos and addresses collected before the inspection, so crews arrive prepared.","Estimates followed up until the homeowner decides.","A monthly report showing calls caught, inspections booked and jobs won."]),
  faqs=[("Does it work with JobNimbus, AccuLynx or Jobber?","In most cases, yes. I set up the software you already use, so inspections land in your schedule. The free audit confirms exactly what your plan allows, and if your plan lacks a feature, I show you the cheapest fix before you pay anything."),
        ("Can it keep up during storm weeks?","Yes. Every caller gets a text within seconds no matter how many come in, and leads are sorted so active leaks reach you first."),
        ("Do you handle insurance claims?","No. I don't give insurance or claims advice. The automations only keep homeowners updated and remind them of the inspections and appointments you set."),
        ("How much does it cost for a roofing company?",PRICE_FAQ),
        ("How fast can it be running?","Most roofing companies are live within two weeks of the audit. "+SPEED)]),
]

def esc_attr(s): return s.replace('"', "&quot;")

def build(t):
    url = f"{SITE}/{t['slug']}"
    others = [o for o in TRADES if o is not t]
    ld = {"@context":"https://schema.org","@graph":[
      {"@type":"Service","@id":url+"#service","name":t["h1"],"serviceType":"Missed call text back and AI automation","url":url,
       "description":t["desc"],"areaServed":{"@type":"Country","name":"United States"},
       "audience":{"@type":"BusinessAudience","name":t["plural"]},
       "provider":{"@type":"ProfessionalService","@id":SITE+"/#business","name":BRAND,"url":SITE+"/"},
       "offers":{"@type":"Offer","name":"Starter","price":"297","priceCurrency":"USD","description":"Missed call text back, estimate follow-up and review requests, $297 setup, month to month"}},
      {"@type":"BreadcrumbList","itemListElement":[
       {"@type":"ListItem","position":1,"name":"Home","item":SITE+"/"},
       {"@type":"ListItem","position":2,"name":t["label"],"item":url}]},
      {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in t["faqs"]]}]}

    hi = idx(lambda l: "fonts.googleapis.com/css2" in l)
    head = "\n".join(L[:hi + 1])
    head = re.sub(r"<title>.*?</title>", f"<title>{t['title'].replace('&','&amp;')}</title>", head)
    head = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{esc_attr(t["desc"])}">', head)
    head = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{esc_attr(t["title"])}">', head)
    head = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{esc_attr(t["desc"])}">', head)
    head = head.replace(f'<link rel="canonical" href="{SITE}/">', f'<link rel="canonical" href="{url}">')
    head = head.replace(f'<meta property="og:url" content="{SITE}/">', f'<meta property="og:url" content="{url}">')
    assert url in head
    head += '\n<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False) + '\n</script>'

    s0 = idx(lambda l: l.strip() == "<style>")
    hs = idx(lambda l: l.startswith('<section class="hero"'))
    top = "\n".join(L[s0:hs])
    top = top.replace('<a class="logo" href="#top">', '<a class="logo" href="/">')
    for a in ["services", "work", "why", "pricing", "faq"]:
        top = top.replace(f'<a href="#{a}">', f'<a href="/#{a}">')
    top = top.replace('<main id="top">', '<main id="top">\n<style>.crumb{font-size:14px;color:var(--soft);margin-bottom:14px}.crumb a{color:var(--soft)}.crumb a:hover{color:var(--navy)}</style>')

    thread = []
    for k, v in t["convo"]:
        if k == "sys": thread.append(f'<span class="sys">{v}</span>')
        elif k.startswith("t"): thread.append(f'<span class="{k}">{v}</span>')
        else: thread.append(f'<div class="b {k}">{v}</div>')
    hero = f'''<section class="hero" aria-labelledby="h-hero">
  <div class="wrap hgrid">
    <div>
      <nav class="crumb" aria-label="Breadcrumb"><a href="/">Home</a> / {t['label']}</nav>
      <h1 id="h-hero">{t['h1']}</h1>
      <p class="lede">{t['lede']}</p>
      <div class="acts"><a class="btn pri" href="#contact">Request a free 20-minute audit</a><a class="btn sec" href="#how">See how it works</a></div>
      <ul class="checks">
        <li>{CHK}Live in about 14 days</li>
        <li>{CHK}{t['software']}</li>
        <li>{CHK}Month to month, no long contract</li>
      </ul>
    </div>
    <div class="stage">
      <div class="phone" role="img" aria-label="{esc_attr(t['aria'])}">
        <div class="screen">
          <div class="sbar"><div class="ava" aria-hidden="true">{t['ava']}</div><div><b>{t['co']}</b><span>Automated assistant</span></div></div>
          <div class="thread" aria-hidden="true">
            {chr(10).join('            ' + x for x in thread).lstrip()}
          </div>
        </div>
      </div>
      <div class="toast card" aria-hidden="true"><span class="dot"><svg class="ic" viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></svg></span><div><b>{t['toast'][0]}</b><span>{t['toast'][1]}</span></div></div>
      <p class="cap">Sample conversation for illustration</p>
    </div>
  </div>
</section>'''

    works = section('class="works"')
    stats_css = css_of('aria-labelledby="h-stats"')
    pains = f'''<section class="band tint" aria-labelledby="h-pain">
  <div class="wrap">
    <div class="head"><h2 id="h-pain">Where {t['label'].lower() if t['label']!='HVAC' else 'HVAC'} leads slip away</h2><p>The calls you can't take are usually the jobs worth the most.</p></div>
    <div class="stats">
''' + "\n".join(f'      <div class="stat card"><b>{b}</b><p>{p}</p></div>' for b, p in t["pains"]) + '''
    </div>
  </div>
</section>'''
    stats = "\n".join(L[idx(lambda l: 'aria-labelledby="h-stats"' in l):idx(lambda l: l.strip()=="</section>", idx(lambda l: 'aria-labelledby="h-stats"' in l))+1])
    svc_css = css_of('id="services"')
    cards = "\n".join(
        f'      <div class="card"><div class="tile"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{ICONS[i]}</svg></div><h3>{h}</h3><ul>' + "".join(f"<li>{x}</li>" for x in items) + "</ul></div>"
        for i, (h, items) in enumerate(t["cards"]))
    other_links = " and ".join(f'<a href="/{o["slug"]}">{o["plural"]}</a>' for o in others)
    svc = f'''<section class="band tint" id="services" aria-labelledby="h-svc">
  <div class="wrap">
    <div class="head"><h2 id="h-svc">What I set up for {t['plural']}</h2><p>Missed call text back first, then whatever your audit shows is costing you the most.</p></div>
    <div class="svc">
{cards}
    </div>
    <div class="note card"><p><b>Another trade?</b> The same setup works for {other_links}, and any home service business. <a href="/">See everything {BRAND} sets up</a>.</p><a class="btn sec" href="#contact">Request a free audit</a></div>
  </div>
</section>'''
    how = section('aria-labelledby="h-how"').replace('aria-labelledby="h-how"', 'id="how" aria-labelledby="h-how"', 1)
    build_css = css_of('id="work"') + '\n<style>.builds.one{grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:center}.builds.one .why{display:grid;gap:14px}.builds.one .why p{color:var(--soft)}@media(max-width:980px){.builds.one{grid-template-columns:minmax(0,1fr)}}</style>'
    b = t["build"]
    viz = "".join(f'<div class="b {k}"' + (' style="justify-self:end"' if k == "out" else "") + f">{v}</div>" for k, v in b["viz"])
    work = f'''<section class="band" id="work" aria-labelledby="h-work">
  <div class="wrap">
    <div class="head"><h2 id="h-work">Sample build: {t['co']}</h2><p>A demonstration workflow for a fictional company, so you can see exactly how it runs. Real client results will replace it.</p></div>
    <div class="builds one">
      <article class="build card">
        <div class="viz" aria-hidden="true">{viz}</div>
        <div class="bbody"><p class="who">{b['who']}</p><h3>{b['h3']}</h3><p>{b['p']}</p><p class="stack">{b['stack']}</p></div>
      </article>
      <div class="why">
        <h3>What the owner gets</h3>
''' + "\n".join(f"        <p>{g}</p>" for g in b["gets"]) + '''
      </div>
    </div>
  </div>
</section>'''
    pricing = f'''<section class="band tint" id="pricing" aria-labelledby="h-price">
  <div class="wrap">
    <div class="head"><h2 id="h-price">Pricing for {t['plural']}</h2></div>
    <div class="note card"><p><b>Missed call text back is in the Starter plan:</b> $297 a month plus a $297 one-time setup, with estimate follow-up and review requests included. The 3 founding clients pay $150 a month plus $100 setup, refunded if they leave within 30 days. Month to month. Software and texting fees stay on your own bill.</p><a class="btn sec" href="/#pricing">See all plans</a></div>
  </div>
</section>'''
    faq_css = css_of('id="faq"')
    items = "\n".join(f'      <details class="card"{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(t["faqs"]))
    owner = "HVAC owners" if t["label"] == "HVAC" else t["plural"].capitalize()
    faq = f'''<section class="band" id="faq" aria-labelledby="h-faq">
  <div class="wrap faq">
    <div class="head"><h2 id="h-faq">Questions {owner} ask</h2><p>Something else on your mind? Ask it in the form and I'll answer in my reply.</p></div>
    <div class="list">
{items}
    </div>
  </div>
</section>'''
    contact = section('id="contact"')
    opt = f"<option>{t['option']}</option>"
    assert opt in contact, opt
    contact = contact.replace(opt, f"<option selected>{t['option']}</option>", 1)
    contact = contact.replace('value="New audit request: Kugi AI (home page)"', f'value="New audit request: Kugi AI ({t["label"]} page)"')
    contact = contact.replace('<input type="hidden" name="page" value="Home page">', f'<input type="hidden" name="page" value="{t["label"]} page">')
    assert f'{t["label"]} page' in contact
    tail = "\n".join(L[idx(lambda l: l.strip() == "</main>"):])
    tail = tail.replace('<a class="logo" href="#top">', '<a class="logo" href="/">')
    for a in ["services", "work", "why", "pricing", "faq", "contact"]:
        tail = tail.replace(f'href="#{a}"', f'href="/#{a}"')
    tail = tail.replace('<li><a href="/#contact">Request a free audit</a></li>', '<li><a href="#contact">Request a free audit</a></li>')
    return "\n".join([head, top, hero, works, stats_css, pains, stats, svc_css, svc, how, build_css, work, pricing, faq_css, faq, contact, tail])

if __name__ == "__main__":
    for t in TRADES:
        html = build(t)
        assert "handoff" not in html.lower()
        for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            json.loads(m)
        open(os.path.join(ROOT, t["slug"] + ".html"), "w").write(html)
        print("wrote", t["slug"] + ".html", len(html))
