#!/usr/bin/env python3
"""gen_pages.py — build template-v2 pages for Chai Caafi (t_d9d62a9d, 2026-12-02).
Reuses the header/footer blocks lifted verbatim from index.html so the identical-NAP
footer gate passes by construction. Hand-written: index.html. Clone source:
ortaya-coffee-matcha/gen_pages.py (pho-mai-mai lineage)."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
ORIGIN = "https://chai-caafi-demo.up.railway.app"
BUILT = "2026-12-02"

idx = open(os.path.join(PUB, "index.html"), encoding="utf-8").read()
m = re.search(r"(<header class=\"site\">[\s\S]*?</header>)", idx)
header = m.group(1)
m = re.search(r"(<footer class=\"site\">[\s\S]*?</footer>)", idx)
footer = m.group(1)

def head(title, desc, canonical, og_title, og_desc, ld_blocks):
    ld = "".join(f'<script type="application/ld+json">\n{blk}\n</script>\n' for blk in ld_blocks)
    return f'''<!DOCTYPE html>
<!-- BUILT-{BUILT} -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{ORIGIN}{canonical}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Chai Caafi">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{og_desc}">
<meta property="og:url" content="{ORIGIN}{canonical}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/style.css">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
{header}
<main id="main">
{main}
</main>
{footer}
</body>
</html>
'''

MAP_IFRAME = ('<iframe src="https://www.google.com/maps?q=20704%20Ashburn%20Rd,%20Ashburn,%20VA%2020147&amp;output=embed" '
              'title="Map showing Chai Caafi at 20704 Ashburn Road in Ashburn, Virginia"></iframe>')

def crumb(b):
    return f'<p class="crumbs"><a href="/">Home</a> · {b}</p>'

def bld(name, pos2):
    return json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":f"{ORIGIN}/"},
        {"@type":"ListItem","position":2,"name":name,"item":f"{ORIGIN}/{pos2}"}]}, ensure_ascii=False)

PROVIDER = {"@type":"CafeOrCoffeeShop","name":"Chai Caafi","telephone":"+170****8096","email":"mailto:chaicaafi@gmail.com",
            "address":{"@type":"PostalAddress","streetAddress":"20704 Ashburn Road","addressLocality":"Ashburn","addressRegion":"VA","postalCode":"20147","addressCountry":"US"}}

def infocard(h3):
    return f'''
      <div class="infocard">
        <h3>{h3}</h3>
        <dl>
          <dt>Address</dt><dd>20704 Ashburn Road<br>Ashburn, VA 20147<br>Historic Ashburn Mill, Old Ashburn</dd>
          <dt>Email</dt><dd><a href="mailto:chaicaafi@gmail.com">chaicaafi@gmail.com</a></dd>
          <dt>Find online</dt><dd><a href="https://www.instagram.com/chaicaafi/" rel="noopener">Instagram</a> · <a href="https://www.facebook.com/people/Chai-Caafi/61584773490920/" rel="noopener">Facebook</a></dd>
          <dt>Hours</dt><dd>Just opened — check the Google Maps listing or email the shop for today's hours</dd>
        </dl>
      </div>'''

def mapband(h3):
    return '''
<section class="band dark">
  <div class="wrap">
    <div class="mapgrid">
      <div class="mapframe">''' + MAP_IFRAME + '''</div>''' + infocard(h3) + '''
    </div>
  </div>
</section>
'''

pages = {}

# ---- menu hub ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Menu") + '''
    <h1>The opening menu.</h1>
    <p class="lead">Chai the long way, espresso with cardamom running through it, and a kitchen that fries and bakes fresh every day — halal-certified and ready to go. Today's specials and prices are on the board at the counter; email the shop for anything specific.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="msec">
      <h2>Chai &amp; Tea</h2>
      <p class="sub">Slow-simmered on the stove, the way chai is meant to be made.</p>
      <div class="mitem"><div><span class="mname">Elaichi Chai</span><p class="mdesc">Cardamom chai, slow-simmered with whole milk — the house flagship.</p></div></div>
      <div class="mitem"><div><span class="mname">Peshawari Chai</span><p class="mdesc">Rich, fragrant chai slow-simmered the Peshawari way.</p></div></div>
      <div class="mitem"><div><span class="mname">Kashmiri Chai</span><p class="mdesc">Traditional pink Kashmiri chai, made with whole milk and garnished with pistachios.</p></div></div>
      <div class="mitem"><div><span class="mname">Pershwari Kehwa</span><p class="mdesc">Green tea with a hint of cardamom — light and clean.</p></div></div>
    </div>

    <div class="msec">
      <h2>Coffee &amp; Espresso</h2>
      <p class="sub">For the coffee side of the family — cardamom is our signature.</p>
      <div class="mitem"><div><span class="mname">Elaichi Latte</span><p class="mdesc">Two shots of espresso with cardamom-flavored milk.</p></div></div>
      <div class="mitem"><div><span class="mname">Cardamom Espresso Lattes</span><p class="mdesc">Specialty cardamom espresso drinks, hot or iced — South Asian flavors in coffee form.</p></div></div>
    </div>

    <div class="msec">
      <h2>Cold, Shakes &amp; Juice</h2>
      <p class="sub">Fresh, cold, and built to order.</p>
      <div class="mitem"><div><span class="mname">Smoothies &amp; Shakes</span><p class="mdesc">Blended fresh — the shake menu leans desi.</p></div></div>
      <div class="mitem"><div><span class="mname">Fresh Juices</span><p class="mdesc">Pressed for the grab-and-go crowd.</p></div></div>
    </div>

    <div class="msec">
      <h2>Bakes &amp; Bites</h2>
      <p class="sub">Made fresh daily — pair any of it with a cup.</p>
      <div class="mitem"><div><span class="mname">Samosas</span><p class="mdesc">Warm and flaky, out of the kitchen every day. The chai's best friend.</p></div></div>
      <div class="mitem"><div><span class="mname">Croissants &amp; Buns</span><p class="mdesc">Baked fresh — for the morning stop and the afternoon wind-down.</p></div></div>
      <div class="mitem"><div><span class="mname">Light Bites</span><p class="mdesc">Small plates that pair naturally with the chai program.</p></div></div>
    </div>

    <div class="msec">
      <h2>Better-For-You &amp; Family</h2>
      <p class="sub">The shop's own description: nutritious whole-food ingredients, prepared fresh and ready to go.</p>
      <div class="mitem"><div><span class="mname">Healthy Wraps</span><p class="mdesc">Whole-food wraps built for lunch on the run.</p></div></div>
      <div class="mitem"><div><span class="mname">High-Protein Snacks</span><p class="mdesc">Desi flavors, gym-friendly ambitions.</p></div></div>
      <div class="mitem"><div><span class="mname">Family-Friendly Menu</span><p class="mdesc">Options the kids actually order — halal-certified across the menu.</p></div></div>
    </div>
  </div>
</section>
''' + mapband("Find the counter")
menu_ld = json.dumps({
  "@context":"https://schema.org","@type":"Menu","name":"Chai Caafi Menu",
  "description":"The opening menu at Chai Caafi in Ashburn, Virginia — slow-simmered chai, cardamom espresso lattes, fresh bakes and bites, halal-certified and ready to go.",
  "url":f"{ORIGIN}/menu","hasMenuSection":[
    {"@type":"MenuSection","name":"Chai & Tea","item":[{"@type":"MenuItem","name":"Elaichi Chai","description":"Cardamom chai, slow-simmered with whole milk."},
      {"@type":"MenuItem","name":"Peshawari Chai","description":"Rich, fragrant chai slow-simmered the Peshawari way."},
      {"@type":"MenuItem","name":"Kashmiri Chai","description":"Traditional pink Kashmiri chai with whole milk and a pistachio garnish."},
      {"@type":"MenuItem","name":"Pershwari Kehwa","description":"Green tea with a hint of cardamom."}]},
    {"@type":"MenuSection","name":"Coffee & Espresso","item":[{"@type":"MenuItem","name":"Elaichi Latte","description":"Two shots of espresso with cardamom-flavored milk."},
      {"@type":"MenuItem","name":"Cardamom Espresso Lattes","description":"Specialty cardamom espresso drinks, hot or iced."}]},
    {"@type":"MenuSection","name":"Cold, Shakes & Juice","item":[{"@type":"MenuItem","name":"Smoothies & Shakes","description":"Blended fresh."},
      {"@type":"MenuItem","name":"Fresh Juices","description":"Pressed for the grab-and-go crowd."}]},
    {"@type":"MenuSection","name":"Bakes & Bites","item":[{"@type":"MenuItem","name":"Samosas","description":"Warm and flaky, made daily."},
      {"@type":"MenuItem","name":"Croissants & Buns","description":"Baked fresh."},
      {"@type":"MenuItem","name":"Light Bites","description":"Small plates that pair with chai."}]},
    {"@type":"MenuSection","name":"Better-For-You & Family","item":[{"@type":"MenuItem","name":"Healthy Wraps","description":"Whole-food wraps built for lunch on the run."},
      {"@type":"MenuItem","name":"High-Protein Snacks","description":"Desi flavors, high protein."},
      {"@type":"MenuItem","name":"Family-Friendly Menu","description":"Options the kids actually order."}]}
  ]}, ensure_ascii=False)
pages["menu.html"] = head(
    "Chai, Coffee, Bakes &amp; Halal Bites — Chai Caafi, Ashburn VA",
    "The opening menu at Chai Caafi in Ashburn, VA — elaichi and Peshawari chai, pink Kashmiri chai, cardamom espresso lattes, samosas, croissants, wraps, shakes, and juices. Halal-certified, made fresh.",
    "/menu",
    "The opening menu — Chai Caafi, Ashburn VA",
    "Slow-simmered chai, cardamom espresso lattes, fresh samosas and bakes, halal-certified and ready to go — in the Historic Ashburn Mill.",
    [menu_ld, bld("Menu","menu")])

# ---- detail 1: chai & coffee ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Chai &amp; Coffee") + '''
    <h1>Chai slow-simmered. Espresso pulled proper.</h1>
    <p class="lead">The drinks program, start to finish: elaichi and Peshawari chai from the stove, pink Kashmiri chai garnished with pistachio, kehwa for the purists, and cardamom espresso lattes for the coffee crowd.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div class="prose">
        <p>Real chai takes time, and Chai Caafi takes the time. Elaichi chai and Peshawari chai are slow-simmered on the stove — tea, milk, cardamom, and patience — not powder stirred into hot water.</p>
        <p>The pink one is the showstopper. Kashmiri chai is brewed the traditional way until it turns that rosy pink, finished with whole milk and a pistachio garnish. It looks like dessert and drinks like an afternoon well spent.</p>
        <div class="pull">Never had Kashmiri chai? Start pink. Whole milk, pistachio on top — this is the cup people drive from Loudoun for.</div>
        <p>If your heart belongs to espresso, nobody here will ask you to choose: the elaichi latte is two shots of espresso poured over cardamom-flavored milk, and the specialty cardamom espresso lattes put South Asian flavor into every coffee order. Shakes, smoothies, and fresh juices cover the cold side.</p>
        <p>And it doesn't stop at the counter: interactive barista workshops on espresso extraction and latte art are coming to the mill — learn how the shot in your elaichi latte gets pulled.</p>
        <p class="ctas">
          <a class="btn" href="/menu">See the full menu</a>
          <a class="btn-ghost" href="mailto:chaicaafi@gmail.com">Email the shop</a>
        </p>
      </div>
      <aside class="sidecard">
        <h3>Order this</h3>
        <ul class="orderlist">
          <li><div><b>Kashmiri Chai</b><br><span>pink, whole milk, pistachio</span></div></li>
          <li><div><b>Elaichi Chai</b><br><span>slow-simmered cardamom</span></div></li>
          <li><div><b>Elaichi Latte</b><br><span>two shots + cardamom milk</span></div></li>
          <li><div><b>Pershwari Kehwa</b><br><span>green tea, hint of cardamom</span></div></li>
        </ul>
        <a class="btn" href="mailto:chaicaafi@gmail.com">Ask about workshops</a>
        <a class="btn-ghost" href="/baithak-ashburn">Then sit on the baithak →</a>
      </aside>
    </div>
  </div>
</section>
''' + mapband("Find the chai bar")
pages["chai-coffee-ashburn.html"] = head(
    "Kashmiri Chai &amp; Cardamom Lattes — Chai Caafi, Ashburn VA",
    "Slow-simmered elaichi and Peshawari chai, traditional pink Kashmiri chai with pistachio, kehwa, and specialty cardamom espresso lattes at Chai Caafi in the Historic Ashburn Mill, Ashburn, VA.",
    "/chai-coffee-ashburn",
    "Chai &amp; coffee — Chai Caafi, Ashburn VA",
    "Elaichi and Peshawari chai slow-simmered on the stove; pink Kashmiri chai with pistachio; cardamom espresso lattes. In the Historic Ashburn Mill.",
    [json.dumps({"@context":"https://schema.org","@type":"Service","name":"Chai & Coffee","serviceType":"Chai · Espresso · Lattes · Shakes",
                 "description":"Slow-simmered elaichi and Peshawari chai, traditional pink Kashmiri chai with whole milk and pistachio garnish, kehwa, and specialty cardamom espresso lattes and shakes at Chai Caafi in Ashburn, Virginia.",
                 "provider":PROVIDER,
                 "areaServed":{"@type":"City","name":"Ashburn","address":{"@type":"PostalAddress","addressLocality":"Ashburn","addressRegion":"VA","postalCode":"20147","addressCountry":"US"}},
                 "url":f"{ORIGIN}/chai-coffee-ashburn"}, ensure_ascii=False), bld("Chai & Coffee","chai-coffee-ashburn")])

# ---- detail 2: bites ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Bites") + '''
    <h1>Fresh out of the kitchen — halal, all the way.</h1>
    <p class="lead">The shop describes itself as a fast-casual, halal-certified desi fusion cafe: nutritious whole-food ingredients with authentic South Asian flavors, prepared fresh and ready to go. In practice, that means samosas when they're flaky and wraps when you need them.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div class="prose">
        <p>Start with the samosas. They come out warm and flaky, made fresh each day, and they pair with the chai program the way your grandmother would insist they do.</p>
        <p>The bake side keeps the morning honest — croissants and buns out fresh — while the kitchen runs light bites that ride naturally alongside a cup. The board carries the day's specials and prices at the counter.</p>
        <div class="pull">Ask for the samosas while they're hot. That's not marketing — that's just how they are.</div>
        <p>For the desk-lunch crowd and the gym bag: healthy wraps, high-protein snacks, fresh juices, and shakes — the better-for-you half of the menu, halal-certified across the board and built for taking to go.</p>
        <p>Bringing the family? The menu is deliberately family-friendly — there's something for the kids that isn't just a kid's meal, and a room (the baithak) built for lingering after the plates are done.</p>
        <p class="ctas">
          <a class="btn" href="/menu">See the full menu</a>
          <a class="btn-ghost" href="mailto:chaicaafi@gmail.com">Email the shop</a>
        </p>
      </div>
      <aside class="sidecard">
        <h3>Eat this, in order</h3>
        <ul class="orderlist">
          <li><div><b>Samosa + Elaichi Chai</b><br><span>the house pairing</span></div></li>
          <li><div><b>Croissant + cardamom latte</b><br><span>the morning stop</span></div></li>
          <li><div><b>Wrap + fresh juice</b><br><span>desk lunch, done right</span></div></li>
          <li><div><b>Shake for the table</b><br><span>the kids approve</span></div></li>
        </ul>
        <a class="btn" href="mailto:chaicaafi@gmail.com">Ask about a group order</a>
        <a class="btn-ghost" href="/contact">Get directions</a>
      </aside>
    </div>
  </div>
</section>
''' + mapband("Find the kitchen")
pages["bites-ashburn.html"] = head(
    "Samosas, Fresh Bakes &amp; Halal Grab-and-Go — Chai Caafi, Ashburn VA",
    "Warm flaky samosas, croissants and buns baked fresh, healthy wraps, high-protein snacks, juices and shakes at Chai Caafi — a halal-certified desi fusion cafe in the Historic Ashburn Mill, Ashburn, VA.",
    "/bites-ashburn",
    "Bakes &amp; bites — Chai Caafi, Ashburn VA",
    "Samosas out of the fryer, croissants out of the oven — halal-certified, whole-food, made fresh and ready to go.",
    [json.dumps({"@context":"https://schema.org","@type":"Service","name":"Bakes & Bites","serviceType":"Samosas · Bakes · Wraps · Shakes",
                 "description":"Fresh daily samosas, croissants and buns, light bites, healthy wraps, high-protein snacks, juices, and shakes — halal-certified and prepared fresh at Chai Caafi in Ashburn, Virginia.",
                 "provider":PROVIDER,
                 "areaServed":{"@type":"City","name":"Ashburn","address":{"@type":"PostalAddress","addressLocality":"Ashburn","addressRegion":"VA","postalCode":"20147","addressCountry":"US"}},
                 "url":f"{ORIGIN}/bites-ashburn"}, ensure_ascii=False), bld("Bites","bites-ashburn")])

# ---- detail 3: the baithak ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("The Baithak") + '''
    <h1>The baithak: pull up a seat, pick a game.</h1>
    <p class="lead">In a South Asian home, the baithak is the sitting room — the place everyone ends up at the end of the day. Chai Caafi built one into the mill: communal seating, a shelf of board games, and a table always open to one more chair.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div class="prose">
        <p>A chai house was never really about the chai. It's the room people keep coming back to — so the shop named its room after the tradition it comes from. The baithak is communal seating built for lingering, with a shelf of board games within arm's reach.</p>
        <p>It works as an evening wind-down after work, a weekend meetup spot, or a genuine break from the desk — a different chair, a cardamom latte, and a round of something with dice in it.</p>
        <div class="pull">Brews, bites, and board games isn't a slogan here — it's the floor plan.</div>
        <p>Next up for the room: reserve-a-table remote-work cubicles for the laptop crowd, and interactive barista workshops — espresso extraction and latte-art styling taught at the machine, on the mill floor.</p>
        <p>Planning a meetup or a game night? Email the shop — tell them the group size and when, and they'll have the table ready.</p>
        <p class="ctas">
          <a class="btn" href="mailto:chaicaafi@gmail.com">Email to plan a meetup</a>
          <a class="btn-ghost" href="/contact">Get directions</a>
        </p>
      </div>
      <aside class="sidecard">
        <h3>Good times to find us</h3>
        <ul class="orderlist">
          <li><div><b>Weekday evenings</b><br><span>work wind-downs on the baithak</span></div></li>
          <li><div><b>Weekend afternoons</b><br><span>meetups and game rounds</span></div></li>
          <li><div><b>Afternoon team runs</b><br><span>chai and bites for the office</span></div></li>
        </ul>
        <a class="btn" href="mailto:chaicaafi@gmail.com">Email the shop</a>
        <a class="btn-ghost" href="/chai-coffee-ashburn">Order something first →</a>
      </aside>
    </div>
  </div>
</section>
''' + mapband("Find the mill")
pages["baithak-ashburn.html"] = head(
    "Board Games &amp; Communal Seating — Chai Caafi, Ashburn VA",
    "The baithak at Chai Caafi — communal seating with a shelf of board games in the Historic Ashburn Mill, Ashburn, VA. Evening wind-downs, weekend meetups, desk breaks, with reserve-a-table work cubicles and barista workshops coming.",
    "/baithak-ashburn",
    "The baithak — board games &amp; communal seating, Ashburn VA",
    "Communal seating, a shelf of board games, and a table open to one more chair — the third space Old Ashburn was missing.",
    [json.dumps({"@context":"https://schema.org","@type":"Service","name":"The Baithak — Communal Seating & Board Games","serviceType":"Board games · Meetups · Community seating",
                 "description":"A communal seating area stocked with board games for casual meetups, evening wind-downs, and desk breaks at Chai Caafi in the Historic Ashburn Mill, Ashburn, Virginia — with reserve-a-table remote-work cubicles and barista workshops coming.",
                 "provider":PROVIDER,
                 "areaServed":{"@type":"City","name":"Ashburn","address":{"@type":"PostalAddress","addressLocality":"Ashburn","addressRegion":"VA","postalCode":"20147","addressCountry":"US"}},
                 "url":f"{ORIGIN}/baithak-ashburn"}, ensure_ascii=False), bld("The Baithak","baithak-ashburn")])

# ---- contact ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Visit &amp; contact") + '''
    <h1>Find the mill on Ashburn Road.</h1>
    <p class="lead">Chai Caafi is at 20704 Ashburn Road, inside the Historic Ashburn Mill in the Old Ashburn neighborhood — just behind Carolina Brothers BBQ. The form below drops a note straight at the shop; for today's hours, the Google Maps listing is kept current.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div>
        <h2>Send a note</h2>
        <hr class="spicerule">
        <form class="cform" method="post" action="/contact">
          <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" required autocomplete="name"></div>
          <div class="field"><label for="f-phone">Phone (optional)</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
          <div class="field"><label for="f-email">Email (optional)</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
          <div class="field"><label for="f-message">Message</label><textarea id="f-message" name="message" required></textarea></div>
          <p style="margin:0"><button class="btn" type="submit">Send it</button></p>
          <p class="fine">Your note goes straight to the shop and nothing else. No newsletters, no spam, no lists.</p>
        </form>
      </div>
      <aside class="sidecard">
        <h3>The shop</h3>
        <dl style="margin:0;font-size:15px;color:#5c4636">
          <dt style="font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#99394f;margin-top:14px">Address</dt>
          <dd style="margin:4px 0 0">20704 Ashburn Road<br>Ashburn, VA 20147 — inside the Historic Ashburn Mill, behind Carolina Brothers BBQ</dd>
          <dt style="font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#99394f;margin-top:14px">Email</dt>
          <dd style="margin:4px 0 0"><a href="mailto:chaicaafi@gmail.com">chaicaafi@gmail.com</a></dd>
          <dt style="font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#99394f;margin-top:14px">Find online</dt>
          <dd style="margin:4px 0 0"><a href="https://www.instagram.com/chaicaafi/" rel="noopener">Instagram</a> · <a href="https://www.facebook.com/people/Chai-Caafi/61584773490920/" rel="noopener">Facebook</a></dd>
          <dt style="font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#99394f;margin-top:14px">Hours</dt>
          <dd style="margin:4px 0 0">Just opened — check the Google Maps listing or email the shop for today's hours</dd>
        </dl>
      </aside>
    </div>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <div class="mapframe" style="min-height:420px">''' + MAP_IFRAME + '''</div>
  </div>
</section>
'''
pages["contact.html"] = head(
    "Visit &amp; Contact — Chai Caafi, Ashburn VA",
    "Visit Chai Caafi at 20704 Ashburn Road, Ashburn, VA 20147 — inside the Historic Ashburn Mill behind Carolina Brothers BBQ. Email chaicaafi@gmail.com or send a note with the contact form.",
    "/contact",
    "Visit &amp; contact — Chai Caafi, Ashburn VA",
    "20704 Ashburn Road, inside the Historic Ashburn Mill — email chaicaafi@gmail.com or send the shop a note. Directions, email, and a map.",
    [json.dumps({"@context":"https://schema.org","@type":"ContactPage","name":"Visit & Contact — Chai Caafi","url":f"{ORIGIN}/contact",
                 "about":PROVIDER}, ensure_ascii=False), bld("Visit & Contact","contact")])

# ---- privacy ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Privacy") + '''
    <h1>Plain-words privacy.</h1>
    <p class="lead">This site belongs to Chai Caafi, a chai and coffee cafe in Ashburn, Virginia. It collects as little as it can — here's all of it.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="spread">
      <div class="prose">
        <h2>What the form collects</h2>
        <hr class="spicerule">
        <p>The contact form takes your name and message, plus an optional phone number and email — nothing else. It sends that to the shop so the shop can answer you. The note is kept only as long as it takes to reply and settle the matter, and it isn't added to any list.</p>
        <h2>No trackers</h2>
        <hr class="spicerule">
        <p>No analytics scripts, no advertising pixels, no third-party cookies. The site runs on one stylesheet and nothing that watches you. Nothing is sold, shared, or traded.</p>
        <h2>Questions</h2>
        <hr class="spicerule">
        <p>Write to <a href="mailto:chaicaafi@gmail.com">chaicaafi@gmail.com</a> — a person reads it. If anything here changes, this page and its date change with it.</p>
        <p class="fine">Effective {BUILT}.</p>
      </div>
      <aside class="sidecard">
        <h3>The short version</h3>
        <p>Name + message (phone/email optional) → sent to the shop → kept until answered → gone. No trackers, no cookies, no lists, nothing sold.</p>
        <a class="btn-ghost" href="/contact">Send a note</a>
      </aside>
    </div>
  </div>
</section>
'''.replace("{BUILT}", BUILT)
pages["privacy.html"] = head(
    "Privacy Policy — Chai Caafi, Ashburn VA",
    "Plain-words privacy for the Chai Caafi website — what the contact form collects, and the fact that no trackers or cookies are set. Chai Caafi, Ashburn, Virginia.",
    "/privacy",
    "Privacy Policy — Chai Caafi",
    "Name + message go to the shop and nowhere else. No trackers, no cookies, nothing sold.",
    [json.dumps({"@context":"https://schema.org","@type":"WebPage","name":"Privacy Policy — Chai Caafi","url":f"{ORIGIN}/privacy"}, ensure_ascii=False), bld("Privacy","privacy")])

# ---- 404 ----
main = '''
<section class="utilband">
  <div class="wrap">
    <h1>That page isn't in the mill.</h1>
    <p>Head back to the home page, look at the menu, or email the shop — chaicaafi@gmail.com.</p>
    <p class="ctas">
      <a class="btn" href="/">Home</a>
      <a class="btn-ghost" href="/menu">Menu</a>
      <a class="btn-ghost" href="/contact">Contact</a>
    </p>
  </div>
</section>
'''
pages["404.html"] = head(
    "Page not found — Chai Caafi, Ashburn VA",
    "That page isn't here — head back to the Chai Caafi home page or the menu. Chai, coffee, and board games in Ashburn, Virginia.",
    "/404",
    "Page not found — Chai Caafi",
    "That page isn't here — head back to the home page or the menu, or email the shop.",
    [])

# ---- thanks ----
main = '''
<section class="utilband">
  <div class="wrap">
    <h1>Message sent — thank you.</h1>
    <p>Your note is on its way to the shop. We'll get back to you as soon as we can — or email chaicaafi@gmail.com and write to us direct.</p>
    <p class="ctas">
      <a class="btn" href="/">Back to the home page</a>
      <a class="btn-ghost" href="/menu">See the menu</a>
    </p>
  </div>
</section>
'''
pages["thanks.html"] = head(
    "Message sent — Chai Caafi, Ashburn VA",
    "Your message is on its way to Chai Caafi in Ashburn, Virginia. Chai, coffee, and board games at 20704 Ashburn Road — email chaicaafi@gmail.com.",
    "/thanks",
    "Message sent — Chai Caafi",
    "Thanks for writing — the shop will get back to you as soon as it can.",
    [])

for fname, html in pages.items():
    out = os.path.join(PUB, fname)
    open(out, "w", encoding="utf-8").write(html)
    print("wrote", fname, os.path.getsize(out), "B")

# ---- sitemap + robots ----
loc_paths = ["/", "/menu", "/chai-coffee-ashburn", "/bites-ashburn", "/baithak-ashburn", "/contact", "/privacy", "/thanks"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for p in loc_paths:
    sm += f'  <url><loc>{ORIGIN}{p}</loc><lastmod>{BUILT}</lastmod></url>\n'
sm += "</urlset>\n"
open(os.path.join(PUB, "sitemap.xml"), "w").write(sm)
open(os.path.join(PUB, "robots.txt"), "w").write(
    f"User-agent: *\nDisallow: /open\nDisallow: /pixel.gif\nSitemap: {ORIGIN}/sitemap.xml\n")
print("wrote sitemap.xml + robots.txt")
