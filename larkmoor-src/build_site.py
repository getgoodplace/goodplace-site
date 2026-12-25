# Builds Larkmoor Homes' website into ./out as plain files. Run: python3 build_site.py
# Everything on the pages comes from bible.py (what is true) through its site_* helpers
# (what the website says, which is deliberately a little behind in a few places).
import os, re, shutil, subprocess, json, hashlib
from bible import *
from layout import shell, visit_form, img, CSS, SETTINGS, e, MADEUP
import draw
from photos import PHOTOS, BIG

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "larkmoor"))
SVG = os.path.join(HERE, "build", "svg")
PAGES = []

def write(path, title, body, desc="", community=None):
    assert path.startswith("/") and path.endswith("/"), path
    d = os.path.join(OUT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(shell(path, title, body, desc, community))
    PAGES.append(path)

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def crumbs(*parts):
    links = ['<a href="/">Home</a>'] + [f'<a href="{h}">{e(t)}</a>' if h else e(t) for h, t in parts]
    return f'<div class="wrap crumbs">{" &rsaquo; ".join(links)}</div>'

def drawing(name, svg):
    os.makedirs(SVG, exist_ok=True)
    f = os.path.join(SVG, name + ".svg")
    if not os.path.exists(f) or open(f).read() != svg:
        open(f, "w").write(svg)
    return f"/assets/drawings/{name}.png"

def num(x):
    return str(int(x)) if float(x).is_integer() else str(x)

def P(pk): return PLANS[pk]
def C(ck): return COMMUNITIES[ck]
def person(key): return next(p for p in PEOPLE if p["key"] == key)
def home_url(h): return f"/homes/{slug(h['address'])}/"
def plan_url(pk): return f"/floor-plans/{pk}/"
def comm_url(ck): return f"/communities/{ck}/"
def style_of(h): return sum(map(ord, h["key"])) % 3
def elev(pk, style=None):
    st = list(PLANS).index(pk) % 3 if style is None else style
    return drawing(f"elev-{pk}-{draw.STYLES[st]['name'].lower()}", draw.elevation_svg(pk, st))
def floor_imgs(pk):
    return [(name, drawing(f"floor-{pk}-{i}", draw.floor_svg(pk, i))) for i, (name, _, _) in enumerate(draw.floors(pk))]

KITCHENS = [f"kitchen-{i}" for i in range(1, 10)]; LIVINGS = [f"living-{i}" for i in range(1, 16)]
BEDS = ["bed-1", "bed-2", "bed-3"]; BATHS = ["bath-1", "bath-2"]
def home_photos(h):
    i = HOMES.index(h)
    return [(KITCHENS[(i * 2) % 9], "Kitchen"), (LIVINGS[(i * 4 + 1) % 15], "Great room"), (BEDS[i % 3], "Primary suite"), (BATHS[i % 2], "Bath")]

def status_badge(h):
    s = site_home_status(h)
    if s == "ready": return '<span class="badge ready">Move-in ready</span>'
    if s == "building": return f'<span class="badge">Ready {e(h["ready"])}</span>'
    if s == "under_contract": return '<span class="badge uc">Under contract</span>'
    return '<span class="badge">Model home</span>'

def price_html(h):
    was = f'<span class="was">{money(h["was"])}</span>' if h.get("was") else ""
    return f'{was}{money(h["price"])}'

def specs(f):
    return f'{f["beds"]} bed &middot; {num(f["baths"])} bath &middot; {f["sqft"]:,} sq ft &middot; {f["garage"]}-car garage'

def home_card(h):
    f = home_facts(h); c = C(h["community"])
    return f"""<article class="card"><a href="{home_url(h)}"><img src="{elev(h['plan'], style_of(h))}" alt="Drawing of {e(P(h['plan'])['name'])} at {e(h['address'])}" loading="lazy"></a><div class="in">
<div>{status_badge(h)}</div><h3><a href="{home_url(h)}">{e(h['address'])}</a></h3>
<div class="meta">{e(P(h['plan'])['name'])} &middot; {e(c['name'])}, {e(c['city'])} &middot; {e(h['lot'])}</div>
<div class="price">{price_html(h)}</div><div class="meta">{specs(f)}</div></div></article>"""

def plan_card(pk, ck=None):
    p = P(pk)
    if ck:
        pr = site_plan_price(ck, pk); price = f"From {money(pr)}" if pr else "Pricing to be announced"
    else:
        prs = [site_plan_price(k, pk) for k in COMMUNITY_ORDER if pk in C(k)["plans"] and site_plan_price(k, pk)]
        price = f"From {money(min(prs))}" if prs else "Pricing to be announced"
    beds = f'{p["beds"]}' if p["beds"] == p["beds_max"] else f'{p["beds"]} to {p["beds_max"]}'
    return f"""<article class="card"><a href="{plan_url(pk)}"><img src="{elev(pk)}" alt="Drawing of {e(p['name'])}" loading="lazy"></a><div class="in">
<h3><a href="{plan_url(pk)}">{e(p['name'])}</a></h3><div class="meta">{e(p['kind'])}</div><div class="price">{price}</div>
<div class="meta">{beds} bed &middot; {num(p['baths'])} bath &middot; {p['sqft']:,} sq ft &middot; {p['garage']}-car garage</div></div></article>"""

COMM_PHOTO = {"juniper-bench": "ext-jb", "wren-hollow": "ext-pond", "alder-row": "townhomes", "halden-fields": "ext-hf", "sorrel-ridge": "street"}
COMM_GALLERY = {
    "juniper-bench": [("ext-two-story", "A two-story home on a Juniper Bench street"), ("kitchen-3", "Kitchen in a Juniper Bench home"), ("living-1", "Great room"), ("playground", "The playground at the three-acre park")],
    "wren-hollow": [("ext-wh2", "A Wren Hollow home"), ("kitchen-6", "Kitchen in a Wren Hollow home"), ("living-5", "Great room"), ("park-path", "The lake-view trail")],
    "alder-row": [("kitchen-9", "Kitchen in an Alder Row townhome"), ("living-2", "Living room"), ("bed-3", "Primary suite"), ("bath-2", "Primary bath")],
    "halden-fields": [("ext-rambler", "A rambler at Halden Fields"), ("living-6", "Great room"), ("bath-1", "Primary bath"), ("kitchen-2", "Kitchen")],
    "sorrel-ridge": [("build-1", "Work under way"), ("ext-three", "Larkmoor homes in another neighborhood")],
}
def comm_badge(ck):
    c = C(ck); cls = {"now_selling": "ready", "closeout": "close", "coming_soon": "soon"}[c["status"]]
    return f'<span class="badge {cls}">{e(c["status_words"])}</span>'

def comm_from(ck):
    prs = [site_plan_price(ck, pk) for pk in C(ck)["plans"] if site_plan_price(ck, pk)]
    return f"From {money(min(prs))}" if prs else "Pricing to be announced"

def comm_card(ck):
    c = C(ck)
    return f"""<article class="card"><a href="{comm_url(ck)}">{img(COMM_PHOTO[ck], c['name'] + ' in ' + c['city'])}</a><div class="in"><div>{comm_badge(ck)}</div>
<h3><a href="{comm_url(ck)}">{e(c['name'])}</a></h3><div class="meta">{e(c['city'])}, Utah &middot; {e(c['kind'])}</div><div class="price">{comm_from(ck)}</div><div class="meta">{e(c['tagline'])}</div></div></article>"""

def offer_block(i):
    return f'<div class="offer"><h3>{e(i["name"])}</h3><p><b>{e(i["where"])}.</b> {e(i["text"])}</p><p class="fine">{e(i.get("ends_words") or "")}. {e(i.get("fine", ""))}</p></div>'

def offers_for(ck):
    keys = {"juniper-bench": ["closing-costs", "heroes"], "wren-hollow": ["closing-costs", "design-credit", "heroes"], "alder-row": ["closing-costs", "hoa-year", "heroes"],
            "halden-fields": ["closing-costs", "design-credit", "heroes"], "sorrel-ridge": []}[ck]
    return [i for i in site_incentives() if i["key"] in keys]

def consultant_block(key):
    p = person(key)
    return f'<h3>{e(p["name"])}</h3><p class="meta">{e(p["title"])}<br><a href="tel:+1{re.sub(r"[^0-9]", "", p["phone"])}">{p["phone"]}</a></p><p>{e(p["bio"])}</p>'

def options_for(pk):
    p = P(pk); out = []
    for name, cat, price, applies, by in OPTIONS:
        if p["name"] in applies or applies == "Every plan" or (applies == "Homestead plans" and p["series"] == "Homestead"):
            out.append((name, cat, price, by))
    return out

def opt_price(price):
    return f"{money(price[0])} to {money(price[1])}" if isinstance(price, tuple) else money(price)

# ------------------------------------------------------------------ pages
def page_home():
    qmi = [h for h in HOMES if site_home_status(h) == "ready"][:6]
    diffs = "".join(f"<div><h3>{e(t)}</h3><p>{e(d)}</p></div>" for t, d in COMPANY["differentiators"])
    quotes = "".join(f'<div class="quote"><p>&ldquo;{e(q)}&rdquo;</p><cite>{e(who)} &middot; {e(where)}</cite></div>' for q, who, where in TESTIMONIALS[:3])
    body = f"""<div class="hero">{img('hero-home', 'A Larkmoor home at dusk', wide=True)}<div class="over"><div class="wrap"><h1>{e(COMPANY['tagline'])}</h1>
<p>New single-family homes and townhomes in Eagle Mountain, Saratoga Springs, Herriman, Syracuse and soon Bluffdale. Family-owned since {COMPANY['founded']}.</p>
<a class="btn" href="/communities/">See our communities</a> <a class="btn light" href="/quick-move-ins/">Homes ready now</a></div></div></div>
<div class="wrap"><section><h2>Where we build</h2><p class="lead">Five neighborhoods in three counties, from townhomes in the low $400s to half-acre homesites.</p><div class="grid">{''.join(comm_card(k) for k in COMMUNITY_ORDER)}</div></section></div>
<div class="band"><div class="wrap"><h2>Winter offers</h2>{''.join(offer_block(i) for i in site_incentives()[:3])}<p><a class="btn ghost" href="/offers/">All current offers</a></p></div></div>
<div class="wrap"><section><h2>Move-in ready homes</h2><p class="lead">Finished homes you can walk through this week and close on in about 30 days.</p><div class="grid">{''.join(home_card(h) for h in qmi)}</div><p><a class="btn ghost" href="/quick-move-ins/">See all {len(homes_for_sale_on_site())} quick move-in homes</a></p></section>
<section><h2>Why Larkmoor</h2><div class="grid two">{diffs}</div><p><a href="/about/the-larkmoor-difference/">More about how we build</a></p></section>
<section><h2>What homeowners say</h2><div class="grid">{quotes}</div><p><a href="/about/testimonials/">Read more reviews</a></p></section>
<section><h2>Popular floor plans</h2><div class="grid">{''.join(plan_card(pk) for pk in ['dogwood', 'cottonwood', 'hawthorn', 'maple'])}</div><p><a class="btn ghost" href="/floor-plans/">All {len(PLAN_ORDER)} floor plans</a></p></section></div>"""
    write("/", "New homes in Utah", body, "Larkmoor Homes builds new single-family homes and townhomes along Utah's Wasatch Front.")

def page_communities():
    rows = "".join(f'<tr><td><a href="{comm_url(k)}">{e(C(k)["name"])}</a></td><td>{e(C(k)["city"])}</td><td>{e(C(k)["kind"])}</td><td>{e(C(k)["status_words"])}</td><td>{comm_from(k)}</td><td>{e(C(k)["school_district"])}</td></tr>' for k in COMMUNITY_ORDER)
    body = f"""{crumbs((None, 'Communities'))}<div class="wrap"><h1>Communities</h1><p class="lead">Larkmoor is building in four neighborhoods today, with a fifth on the way in Bluffdale.</p>
<div class="grid">{''.join(comm_card(k) for k in COMMUNITY_ORDER)}</div>
<h2>At a glance</h2><div class="tablewrap"><table><tr><th>Community</th><th>City</th><th>Homes</th><th>Status</th><th>Base prices</th><th>Schools</th></tr>{rows}</table></div></div>"""
    write("/communities/", "Communities", body, "Larkmoor Homes communities in Eagle Mountain, Saratoga Springs, Herriman, Syracuse and Bluffdale, Utah.")

def page_community(ck):
    c = C(ck); homes = homes_for_sale_on_site(ck); soon = c["status"] == "coming_soon"
    hoa = "To be announced with the first release"
    if c["hoa_monthly"]:
        hoa = "Yes. Ask for the current budget." if ck in SITE_HIDES_HOA else f'${c["hoa_monthly"]} a month, plus a one-time ${c["hoa_setup"]} set-up fee at closing. Covers {c["hoa_covers"]}.'
    facts = [("City", f'{c["city"]}, {c["county"]}, Utah {c["zip"]}'), ("Homes", c["kind"]), ("Homesites", c["homesites_words"])]
    if c["lot_sizes"]: facts.append(("Homesite sizes", c["lot_sizes"]))
    facts += [("Homeowners association", hoa), ("Schools", c["school_district"] + ". School boundaries can change, so please confirm with the district."), ("Utilities", c["utilities"])]
    if c["build_time"]: facts.append(("Build time", c["build_time"]))
    if c.get("rental_cap"): facts += [("Rentals", c["rental_cap"]), ("Pets", c["pets"])]
    facts_html = "".join(f"<tr><th>{e(k)}</th><td>{e(v)}</td></tr>" for k, v in facts)
    plans = f'<h2 id="plans">Floor plans at {e(c["name"])}</h2><div class="grid">{"".join(plan_card(pk, ck) for pk in c["plans"])}</div>' + ("" if not soon else '<p class="fine">These are the plans Larkmoor expects to offer. Final plans and prices come with the first release.</p>')
    qmi = f'<h2 id="homes">Quick move-in homes</h2><div class="grid">{"".join(home_card(h) for h in homes)}</div>' if homes else ""
    offers = offers_for(ck); offers_html = f'<h2 id="offers">Offers at {e(c["name"])}</h2>{"".join(offer_block(i) for i in offers)}' if offers else ""
    if ck == "halden-fields":
        x = EXPIRED_INCENTIVE
        offers_html += f'<div class="offer"><h3>{e(x["name"])}</h3><p><b>{e(x["where"])}.</b> {e(x["text"])}</p></div>'
    if c["model"]:
        m = c["model"]; model = f'<h2 id="visit">Visit the model home</h2><p><b>{e(P(m["plan"])["name"])} model</b><br>{e(m["address"])}, {c["city"]}, UT {c["zip"]}<br>{e(c["hours"])} {HOLIDAY_CLOSURES}</p><p>{e(c["directions"])}</p>'
    else:
        model = f'<h2 id="visit">Visiting {e(c["name"])}</h2><p>{e(c["hours"])}</p><p>{e(c["directions"])}</p>'
    map_png = drawing(f"map-{ck}", draw.sitemap_svg(ck, site_lot_overrides(ck)))
    sitemap = f'<h2 id="site-map">Site map</h2><a href="{comm_url(ck)}homesites/"><img src="{map_png}" alt="Site map of {e(c["name"])} showing which homesites are available" loading="lazy"></a><p><a href="{comm_url(ck)}homesites/">See available homesites and their sizes</a></p>' if not soon else f'<h2 id="site-map">Site plan</h2><img src="{map_png}" alt="Planned layout of {e(c["name"])}" loading="lazy"><p class="fine">A planning drawing. Homesite numbers and sizes will change before release.</p>'
    brochure = "" if soon else f'<p><a class="btn ghost" href="/assets/docs/{ck}-brochure.pdf">Download the {e(c["name"])} brochure (PDF)</a></p>'
    gallery = "".join(img(n, a) for n, a in COMM_GALLERY[ck])
    body = f"""<div class="hero">{img(COMM_PHOTO[ck], c['name'], wide=True)}<div class="over"><div class="wrap">{comm_badge(ck)}<h1>{e(c['name'])}</h1><p>{e(c['tagline'])}. {e(c['kind'])} in {e(c['city'])}, Utah. {comm_from(ck)}.</p></div></div></div>
{crumbs(('/communities/', 'Communities'), (None, c['name']))}
<div class="wrap"><div class="cols"><div>
<p class="lead">{e(c['description'])}</p>{brochure}
<div class="tablewrap"><table>{facts_html}</table></div>
<h2>Around the neighborhood</h2><ul class="ticks">{''.join(f'<li>{e(a)}</li>' for a in c['amenities'] + c['drive_times'])}</ul>
{plans}{qmi}{sitemap}{offers_html}{model}
<h2>Photos</h2><div class="gallery">{gallery}</div><p class="fine">Photographs are of finished homes and may not be from this neighborhood.</p>
</div><aside class="side">{consultant_block(c['consultant'])}{visit_form(ck, heading='Join the interest list' if soon else 'Schedule a visit', button='Join the list' if soon else 'Request a visit', interest=soon)}</aside></div></div>"""
    write(comm_url(ck), f"{c['name']} in {c['city']}, Utah", body, f"{c['name']}: {c['kind'].lower()} by Larkmoor Homes in {c['city']}, Utah. {c['tagline']}.", ck)

def page_homesites(ck):
    c = C(ck); map_png = drawing(f"map-{ck}", draw.sitemap_svg(ck, site_lot_overrides(ck)))
    if ck == "alder-row":
        rows = "".join(f'<tr><td>Building {k.split("-")[0]}, Unit {k.split("-")[1]}</td><td><a href="{plan_url(pk)}">{e(P(pk)["name"])}</a></td><td>{P(pk)["beds"]} bed, {num(P(pk)["baths"])} bath, {P(pk)["sqft"]:,} sq ft</td><td>From {money(site_plan_price(ck, pk))}</td><td>{AR_OPEN_READY[int(k.split("-")[0])]}</td></tr>' for k, pk in AR_OPEN_PLANS.items())
        table = f'<h2>Townhomes you can still personalize</h2><p>These homes are in buildings that are under way. The plan is set, and you choose the finishes.</p><div class="tablewrap"><table><tr><th>Home</th><th>Plan</th><th>Size</th><th>Price</th><th>Expected completion</th></tr>{rows}</table></div><p class="fine">Buildings 17 to 19 are planned for release in spring 2027 and are not priced yet.</p>'
    else:
        hs = [homesite(ck, n) for n in OPEN_HOMESITES[ck]]
        rows = "".join(f'<tr><td>Lot {h["lot"]}</td><td>{h["sqft"]:,} sq ft</td><td>{"Included" if not h["premium"] else money(h["premium"])}</td><td>Backs onto {h["backs"]}</td></tr>' for h in hs)
        table = f'<h2>Available homesites</h2><p>Choose any plan offered at {e(c["name"])} for these homesites, subject to fit. {LOT_PREMIUMS}</p><div class="tablewrap"><table><tr><th>Homesite</th><th>Size</th><th>Homesite premium</th><th>Setting</th></tr>{rows}</table></div>'
    homes = homes_for_sale_on_site(ck)
    body = f"""{crumbs(('/communities/', 'Communities'), (comm_url(ck), c['name']), (None, 'Homesites'))}<div class="wrap"><h1>{e(c['name'])} homesites</h1>
<p class="lead">{e(c['homesites_words'])}</p><img src="{map_png}" alt="Site map of {e(c['name'])}">{table}
<h2>Quick move-in homes at {e(c['name'])}</h2><div class="grid">{''.join(home_card(h) for h in homes)}</div>
<p class="fine">Availability changes daily. Your New Home Consultant has the current list.</p></div>"""
    write(comm_url(ck) + "homesites/", f"{c['name']} homesites and site map", body, f"Available homesites at {c['name']} in {c['city']}, Utah.", ck)

def page_plans():
    def group(title, keys, note):
        return f'<h2>{title}</h2><p>{note}</p><div class="grid">{"".join(plan_card(k) for k in keys)}</div>'
    rows = "".join(f'<tr><td><a href="{plan_url(k)}">{e(P(k)["name"])}</a></td><td>{e(P(k)["kind"])}</td><td>{P(k)["beds"]}{"" if P(k)["beds"] == P(k)["beds_max"] else " to " + str(P(k)["beds_max"])}</td><td>{num(P(k)["baths"])}</td><td>{P(k)["sqft"]:,}</td><td>{P(k)["garage"]}</td><td>{", ".join(C(c)["name"] for c in COMMUNITY_ORDER if k in C(c)["plans"])}</td></tr>' for k in PLAN_ORDER)
    body = f"""{crumbs((None, 'Floor plans'))}<div class="wrap"><h1>Floor plans</h1><p class="lead">Fourteen plans, from a 1,410-square-foot townhome to a 3,120-square-foot home with the primary suite on the main floor.</p>
{group('Two-story homes', [k for k in PLAN_ORDER if P(k)['series'] == 'Homestead' and P(k)['stories'] == 2], 'Homestead plans with bedrooms upstairs and an unfinished basement.')}
{group('Ramblers', [k for k in PLAN_ORDER if P(k)['series'] == 'Homestead' and P(k)['stories'] == 1], 'Single-level living, with a full unfinished basement below.')}
{group('Townhomes', [k for k in PLAN_ORDER if P(k)['series'] == 'Row'], 'Row plans, built at Alder Row in Herriman.')}
<h2>Compare plans</h2><div class="tablewrap"><table><tr><th>Plan</th><th>Type</th><th>Bedrooms</th><th>Baths</th><th>Finished sq ft</th><th>Garage bays</th><th>Offered at</th></tr>{rows}</table></div></div>"""
    write("/floor-plans/", "Floor plans", body, "All fourteen Larkmoor Homes floor plans: two-story homes, ramblers and townhomes.")

def page_plan(pk):
    p = P(pk); where = [k for k in COMMUNITY_ORDER if pk in C(k)["plans"]]
    rows = "".join(f'<tr><td><a href="{comm_url(k)}">{e(C(k)["name"])}</a>, {e(C(k)["city"])}</td><td>{("From " + money(site_plan_price(k, pk))) if site_plan_price(k, pk) else "Pricing to be announced"}</td><td>{e(C(k)["status_words"])}</td></tr>' for k in where)
    floors = "".join(f'<figure style="margin:0"><img src="{src}" alt="{e(p["name"])} {e(name.lower())} floor plan" loading="lazy"></figure>' for name, src in floor_imgs(pk))
    fronts = "".join(f'<figure style="margin:0"><img src="{elev(pk, i)}" alt="{e(p["name"])} with the {s["name"]} front" loading="lazy"><figcaption class="fine">{s["name"]} front</figcaption></figure>' for i, s in enumerate(draw.STYLES))
    opts = "".join(f"<tr><td>{e(n)}</td><td>{opt_price(pr)}</td><td>Choose {e(by)}</td></tr>" for n, cat, pr, by in options_for(pk) if cat == "Structural")
    homes = homes_for_sale_on_site(plan=pk)
    qmi = f'<h2>{e(p["name"])} homes you can buy now</h2><div class="grid">{"".join(home_card(h) for h in homes)}</div>' if homes else ""
    base = f'<div><b>{p["basement"]:,}</b>sq ft unfinished basement</div>' if p["basement"] else ""
    beds = f'{p["beds"]}' if p["beds"] == p["beds_max"] else f'{p["beds"]} to {p["beds_max"]}'
    body = f"""{crumbs(('/floor-plans/', 'Floor plans'), (None, p['name']))}<div class="wrap"><div class="cols"><div>
<h1>{e(p['name'])}</h1><p class="meta">{e(p['kind'])} &middot; {e(p['series'])} series</p>
<img src="{elev(pk)}" alt="Drawing of {e(p['name'])}" style="border-radius:6px">
<div class="facts"><div><b>{beds}</b>bedrooms</div><div><b>{num(p['baths'])}</b>baths</div><div><b>{p['sqft']:,}</b>finished sq ft</div><div><b>{p['garage']}</b>garage bays</div><div><b>{p['stories']}</b>{'story' if p['stories'] == 1 else 'stories'}</div>{base}</div>
<p class="lead">{e(p['blurb'])}</p>
<h2>Where it is offered</h2><div class="tablewrap"><table><tr><th>Community</th><th>Base price</th><th>Status</th></tr>{rows}</table></div>
<p class="fine">A base price is for the plan on a standard homesite with included features. Homesite premiums and options are extra.</p>
<h2>Floor plan</h2><div class="grid two plans">{floors}</div>
<h2>Three fronts to choose from</h2><div class="grid plans">{fronts}</div>
{'<h2>Structural options</h2><div class="tablewrap"><table><tr><th>Option</th><th>Price</th><th>When to choose</th></tr>' + opts + '</table></div>' if opts else ''}
<p><a href="/included-features/">What is included in every home</a> &middot; <a href="/design-center/options/">All options and prices</a></p>{qmi}
</div><aside class="side"><h3>Ask about {e(p['name'])}</h3><p>Tell us which neighborhood interests you and a New Home Consultant will be in touch.</p>{visit_form(plan=p['name'], heading='Ask about this plan', button='Send')}</aside></div></div>"""
    write(plan_url(pk), f"{p['name']} floor plan", body, f"{p['name']}: {p['beds']} bedrooms, {num(p['baths'])} baths, {p['sqft']:,} square feet. {p['blurb']}", where[0] if len(where) == 1 else None)

def page_qmi():
    parts = ""
    for ck in COMMUNITY_ORDER:
        hs = homes_for_sale_on_site(ck)
        if hs: parts += f'<h2>{e(C(ck)["name"])}, {e(C(ck)["city"])}</h2><div class="grid">{"".join(home_card(h) for h in hs)}</div>'
    hs = homes_for_sale_on_site()
    rows = "".join(f'<tr><td><a href="{home_url(h)}">{e(h["address"])}</a></td><td>{e(C(h["community"])["name"])}</td><td>{e(P(h["plan"])["name"])}</td><td>{home_facts(h)["beds"]} / {num(home_facts(h)["baths"])}</td><td>{home_facts(h)["sqft"]:,}</td><td>{money(h["price"])}</td><td>{"Under contract" if site_home_status(h) == "under_contract" else e(h["ready"])}</td></tr>' for h in hs)
    body = f"""{crumbs((None, 'Quick move-in homes'))}<div class="wrap"><h1>Quick move-in homes</h1><p class="lead">Homes that are finished or well under way. The options are already chosen, the price is set, and most can close in 30 to 60 days.</p>
<div class="offer"><h3>{e(INCENTIVES[0]['name'])}</h3><p>{e(INCENTIVES[0]['text'])} <a href="/offers/">See terms</a>.</p></div>{parts}
<h2>All homes in one list</h2><div class="tablewrap"><table><tr><th>Address</th><th>Community</th><th>Plan</th><th>Bed / bath</th><th>Sq ft</th><th>Price</th><th>Ready</th></tr>{rows}</table></div></div>"""
    write("/quick-move-ins/", "Quick move-in homes", body, "Move-in ready and nearly finished new homes from Larkmoor Homes in Utah.")

def page_home_detail(h):
    f = home_facts(h); c = C(h["community"]); p = P(h["plan"]); ck = h["community"]
    photos = "".join(img(n, f"{a} in a finished Larkmoor home") for n, a in home_photos(h))
    floors = "".join(f'<figure style="margin:0"><img src="{src}" alt="{e(p["name"])} {e(name.lower())} floor plan" loading="lazy"></figure>' for name, src in floor_imgs(h["plan"]))
    extras = "".join(f"<li>{e(x)}</li>" for x in h["extras"]) or "<li>Larkmoor's included features</li>"
    s = site_home_status(h)
    status_line = {"ready": "This home is finished and ready to move into.", "building": f"This home is being built and is expected to be ready in {h['ready']}.", "under_contract": "This home is under contract. Ask to be told if it comes back."}[s]
    hoa = "" if ck in SITE_HIDES_HOA else f'<tr><th>HOA</th><td>${c["hoa_monthly"]} a month</td></tr>'
    offers = "".join(offer_block(i) for i in offers_for(ck) if i["key"] in ("closing-costs", "hoa-year", "heroes"))
    body = f"""{crumbs(('/quick-move-ins/', 'Quick move-in homes'), (comm_url(ck), c['name']), (None, h['address']))}<div class="wrap"><div class="cols"><div>
<div>{status_badge(h)}</div><h1>{e(h['address'])}</h1><p class="meta">{c['city']}, UT {c['zip']} &middot; <a href="{plan_url(h['plan'])}">{e(p['name'])}</a> at <a href="{comm_url(ck)}">{e(c['name'])}</a> &middot; {e(h['lot'])}</p>
<img src="{elev(h['plan'], style_of(h))}" alt="Drawing of the home at {e(h['address'])}" style="border-radius:6px">
<div class="facts"><div><b>{price_html(h)}</b>price</div><div><b>{f['beds']}</b>bedrooms</div><div><b>{num(f['baths'])}</b>baths</div><div><b>{f['sqft']:,}</b>finished sq ft</div><div><b>{f['garage']}</b>garage bays</div></div>
<p class="lead">{status_line} {e(h.get('note') or '')}</p><p>{e(p['blurb'])}</p>
<h2>Already in this home</h2><ul class="ticks">{extras}</ul><p class="fine">The price includes the homesite and everything listed here. <a href="/included-features/">See what every Larkmoor home includes</a>.</p>
<div class="tablewrap"><table><tr><th>Community</th><td><a href="{comm_url(ck)}">{e(c['name'])}</a>, {e(c['city'])}</td></tr><tr><th>Homesite</th><td>{e(h['lot'])}</td></tr><tr><th>Plan</th><td><a href="{plan_url(h['plan'])}">{e(p['name'])}</a>, {e(p['kind']).lower()}</td></tr><tr><th>Ready</th><td>{e(h['ready'])}</td></tr>{hoa}<tr><th>Schools</th><td>{e(c['school_district'])}</td></tr></table></div>
<h2>Floor plan</h2><div class="grid two plans">{floors}</div>
<h2>Photos</h2><div class="gallery">{photos}</div><p class="fine">Photographs show finished Larkmoor homes and not this address. Ask your consultant for a walk-through.</p>
{('<h2>Offers on this home</h2>' + offers) if s != 'under_contract' else ''}
</div><aside class="side">{consultant_block(c['consultant'])}{visit_form(ck, home=h['address'] + ', ' + c['name'] + ' ' + h['lot'], heading='Tour this home', button='Request a tour')}</aside></div></div>"""
    write(home_url(h), f"{h['address']}, {c['city']} | {p['name']} at {c['name']}", body, f"{h['address']} in {c['name']}, {c['city']}: {f['beds']} bedrooms, {num(f['baths'])} baths, {f['sqft']:,} square feet, {money(h['price'])}.", ck)

def page_models():
    cards = ""
    for ck in COMMUNITY_ORDER:
        c = C(ck); m = c["model"]
        if not m: continue
        pics = {"juniper-bench": ["kitchen-5", "living-4", "bed-1"], "wren-hollow": ["kitchen-4", "living-7", "bed-2", "stairs"], "alder-row": ["kitchen-7", "living-3", "bath-2"]}[ck]
        cards += f"""<h2>{e(P(m['plan'])['name'])} model at {e(c['name'])}</h2><div class="cols"><div><p><b>{e(m['address'])}, {c['city']}, UT {c['zip']}</b> ({e(m['lot'])})<br>{e(c['hours'])}</p><p>{e(c['directions'])}</p>
<p>The model is <a href="{plan_url(m['plan'])}">{e(P(m['plan'])['name'])}</a>, shown with design-center options. It is not for sale. {e(person(c['consultant'])['name'])} is there during open hours: {person(c['consultant'])['phone']}.</p>
<div class="gallery">{''.join(img(n, 'Inside the ' + P(m['plan'])['name'] + ' model') for n in pics)}</div></div><aside class="side">{visit_form(ck, heading='Visit the ' + c['name'] + ' model')}</aside></div>"""
    body = f"""{crumbs((None, 'Model homes'))}<div class="wrap"><h1>Model homes</h1><p class="lead">Three furnished models are open six days a week. No appointment is needed, though one means your consultant is free when you arrive.</p>
<div class="offer"><h3>Hours</h3><p>{MODEL_HOURS} {HOLIDAY_CLOSURES}</p><p>Halden Fields in Syracuse is shown by appointment, because its model home has sold. Sorrel Ridge in Bluffdale is not open yet.</p></div>{cards}</div>"""
    write("/model-homes/", "Model homes and hours", body, "Addresses and hours of Larkmoor Homes model homes in Eagle Mountain, Saratoga Springs and Herriman.")

def simple(path, title, lead, html_body, desc="", trail=None, side=None, hero=None):
    top = f'<div class="hero">{img(hero[0], hero[1], wide=True)}<div class="over"><div class="wrap"><h1>{e(title)}</h1></div></div></div>' if hero else ""
    h1 = "" if hero else f"<h1>{e(title)}</h1>"
    inner = f'{h1}<p class="lead">{lead}</p>{html_body}'
    main = f'<div class="cols"><div>{inner}</div><aside class="side">{side}</aside></div>' if side else inner
    write(path, title, f'{top}{crumbs(*(trail or []), (None, title))}<div class="wrap">{main}</div>', desc or re.sub("<[^>]+>", "", lead))

def page_offers():
    body = "".join(offer_block(i) for i in site_incentives()) + f"""<h2>How offers work</h2><ul><li>An offer applies to contracts written while it is running. The date on each offer is the last day.</li>
<li>Offers that say so require financing with {LENDER['name']}, {LENDER['relation']}. You never have to use our lender to buy a home.</li>
<li>Hometown Heroes can be combined with any other offer. Other offers cannot be combined with each other unless your consultant confirms it in writing.</li>
<li>Offers have no cash value and cannot be applied to a contract that is already signed.</li></ul>
<h2>For real estate agents</h2><p>{e(AGENT_COOP)} <a href="/agents/">More for agents</a>.</p>"""
    simple("/offers/", "Current offers", "Savings available on Larkmoor homes this winter.", body, side=visit_form(heading="Ask about an offer", button="Send"))

def page_financing():
    o = person(LENDER["officer"])
    body = f"""<h2>{LENDER['name']}</h2><p>{LENDER['name']} is {LENDER['relation']}, with an office inside the Lehi design center. {e(o['name'])}, {e(o['title'].split(',')[0])}, can be reached at {o['phone']}.</p>
<ul class="ticks">{''.join(f'<li>{e(x)}</li>' for x in LENDER['loans'])}</ul><p>{e(LENDER['note'])}</p>
<h2>Earnest money</h2><ul><li>{e(DEPOSITS['qmi'])}</li><li>{e(DEPOSITS['tbb'])}</li><li>{e(DEPOSITS['refund'])}</li></ul>
<h2>What a monthly payment includes</h2><p>Principal and interest on your loan, property tax, homeowner's insurance, mortgage insurance if your down payment is under 20 percent, and the HOA fee for your neighborhood. Your loan officer will give you a written estimate for the home you choose. Larkmoor's sales team does not quote rates or payments.</p>
<h2>Closing</h2><p>Closings are handled by Bonneville Bench Title at the Lehi design center or at the title office in Sandy. You may choose another title company.</p>
<p class="fine">Affiliated business disclosure: Larkmoor Homes and Larkmoor Home Lending share owners, and Larkmoor may benefit when you use its lender. You are not required to use Larkmoor Home Lending as a condition of buying a home. Larkmoor Home Lending is a made-up company, like everything on this website.</p>"""
    simple("/financing/", "Financing", "How buying a Larkmoor home is paid for, in plain terms.", body, hero=("keys-1", "A model house and a set of keys"), side=visit_form(heading="Talk to a loan officer", button="Send"))

def page_design():
    h = person("hana")
    body = f"""<p>The design center is at {COMPANY['hq']['street']} in {COMPANY['hq']['city']}, on the ground floor of Larkmoor's office. It is open by appointment, Tuesday to Saturday.</p>
<div class="gallery">{img('kitchen-8', 'Cabinet and counter samples in a kitchen')}{img('kitchen-1', 'A finished kitchen')}{img('living-12', 'A finished living room')}</div>
<h2>How it works</h2><ol class="steps"><li><b>Preview night</b>Browse on your own any Thursday from 4 to 7 pm, before or after you sign.</li><li><b>First appointment, about three hours</b>Cabinets, counters, flooring, tile and plumbing fixtures, with your designer.</li><li><b>Second appointment, about two hours</b>Electrical, lighting, paint and final sign-off, usually a week later.</li></ol>
<h2>What it costs</h2><p>Every home already includes the features on the <a href="/included-features/">included features</a> page. Most buyers add between $18,000 and $45,000 in options. Options over $20,000 need half paid at the design appointment. <a href="/design-center/options/">See the option price list</a>.</p>
<h2>Deadlines</h2><p>Structural options such as a finished basement or a third garage bay must be chosen before the building permit is filed, which is usually within four weeks of contract. Design options are chosen at your appointments.</p>
<p>{e(h['name'])}, {e(h['title'])}: {h['phone']}.</p>"""
    simple("/design-center/", "Design center", "Where a floor plan becomes your home.", body, side=visit_form(heading="Ask the design center", button="Send"))
    rows = "".join(f"<tr><td>{e(n)}</td><td>{e(cat)}</td><td>{opt_price(pr)}</td><td>{e(ap)}</td><td>{e(by[0].upper() + by[1:])}</td></tr>" for n, cat, pr, ap, by in OPTIONS)
    simple("/design-center/options/", "Options and prices", "The options buyers ask about most, with today's prices.", f'<div class="tablewrap"><table><tr><th>Option</th><th>Kind</th><th>Price</th><th>Offered on</th><th>Choose</th></tr>{rows}</table></div><p class="fine">Prices are for new contracts and can change. The design center has several hundred more selections. A finished basement is priced by plan.</p>', trail=[("/design-center/", "Design center")])

def page_included():
    body = f"""<h2>Homestead series: single-family homes</h2><ul class="ticks">{''.join(f'<li>{e(x)}</li>' for x in INCLUDED['Homestead'])}</ul>
<h2>Row series: townhomes</h2><ul class="ticks">{''.join(f'<li>{e(x)}</li>' for x in INCLUDED['Row'])}</ul>
<h2>Energy</h2><p>{e(ENERGY)}</p><p><a class="btn ghost" href="/assets/docs/larkmoor-included-features.pdf">Download the included features sheet (PDF)</a></p>"""
    simple("/included-features/", "Included features", "What the base price of every Larkmoor home already covers.", body)

def page_process():
    steps = "".join(f'<li><span class="when">{e(w)}</span><b>{e(t)}</b>{e(d)}</li>' for t, w, d in PROCESS)
    simple("/building-process/", "The building process", "From contract to keys in six to eight months, with three walks along the way.", f'<ol class="steps">{steps}</ol><p class="fine">Townhomes at Alder Row follow the same steps and usually finish in five to six months.</p>', hero=("build-2", "A home being framed"))

def page_warranty():
    rows = "".join(f"<tr><th>{e(a)}</th><td>{e(b)}</td></tr>" for a, b in WARRANTY["terms"])
    body = f"""<div class="tablewrap"><table>{rows}</table></div><p>{e(WARRANTY['how'])}</p>
<h2>Scheduled visits</h2><p>Customer care visits every home 30 days after closing and again at 11 months, so small things are fixed before the first-year coverage ends.</p>
<h2>What is not covered</h2><p>Normal wear, damage from changes made after closing, landscaping after the first 30 days, and appliances, which carry their maker's own warranty.</p>
<p><a class="btn ghost" href="/assets/docs/larkmoor-warranty-summary.pdf">Download the warranty summary (PDF)</a></p>"""
    simple("/warranty/", "Warranty and customer care", e(WARRANTY["summary"]) + " Requests go to Larkmoor's own team in Lehi.", body, side=visit_form(heading="Send a warranty request", button="Send request"))

def page_about():
    simple("/about/", "Our story", e(COMPANY["story"]), f"""<div class="gallery">{img('ext-path', 'A Larkmoor home')}{img('porch', 'A front porch')}{img('plans', 'House plans on a table')}</div>
<h2>By the numbers</h2><div class="facts"><div><b>{COMPANY['founded']}</b>founded in Lehi</div><div><b>{COMPANY['homes_built']}</b>homes built</div><div><b>3</b>counties</div><div><b>5</b>neighborhoods</div></div>
<h2>Leadership</h2>{''.join(f"<p><b>{e(person(k)['name'])}</b>, {e(person(k)['title'])}. {e(person(k)['bio'])}</p>" for k in ('glen', 'dana'))}
<p><a href="/about/the-larkmoor-difference/">The Larkmoor difference</a> &middot; <a href="/about/team/">Meet the sales team</a> &middot; <a href="/about/giving-back/">Giving back</a></p>""", hero=("ext-path", "A Larkmoor home with a path to the door"))
    diffs = "".join(f"<h2>{e(t)}</h2><p>{e(d)}</p>" for t, d in COMPANY["differentiators"])
    simple("/about/the-larkmoor-difference/", "The Larkmoor difference", "Four things we do that most builders our size do not.", diffs + f"<h2>Built for Utah winters</h2><p>{e(ENERGY)}</p>", trail=[("/about/", "Our story")], hero=("porch", "A front porch"))
    team = "".join(f'<div class="quote"><h3>{e(p["name"])}</h3><p style="font-family:inherit;font-size:1rem">{e(p["title"])}<br>{p.get("phone", "")}</p><cite>{e(p["bio"])}</cite></div>' for p in PEOPLE if p.get("phone"))
    simple("/about/team/", "Sales team", "The people you will actually talk to.", f'<div class="grid">{team}</div><p>To email anyone on the team, use the form on the <a href="/contact/">contact page</a> and name them in your message.</p>', trail=[("/about/", "Our story")])
    quotes = "".join(f'<div class="quote"><p>&ldquo;{e(q)}&rdquo;</p><cite>{e(who)} &middot; {e(where)}</cite></div>' for q, who, where in TESTIMONIALS)
    simple("/about/testimonials/", "Homeowner reviews", "In their words.", f'<div class="grid two">{quotes}</div><p class="fine">Reviews are from surveys Larkmoor sends 60 days after closing.</p>', trail=[("/about/", "Our story")])
    simple("/about/giving-back/", "Giving back", "Larkmoor gives one percent of each year's profit to housing causes along the Wasatch Front.", """<h2>What that looked like in 2026</h2><ul><li>Two homes framed with volunteers from Larkmoor's crews for a Utah County housing nonprofit.</li><li>Playground equipment for an elementary school near Juniper Bench.</li><li>A scholarship for two construction-management students at a Utah university.</li></ul><p>Have a cause to suggest? Use the contact form and mark it for Dana.</p>""", trail=[("/about/", "Our story")])
    simple("/about/careers/", "Careers", "Larkmoor employs 86 people, and most superintendents have been here more than ten years.", """<h2>Open roles</h2><ul><li>Assistant Superintendent, Utah County</li><li>Warranty Technician, Salt Lake County</li><li>New Home Consultant, Bluffdale, starting spring 2027</li></ul><p>Send a note through the contact form with the role in the first line.</p>""", trail=[("/about/", "Our story")])

def page_contact():
    hq = COMPANY["hq"]
    rows = "".join(f'<tr><td>{e(C(k)["name"])}, {e(C(k)["city"])}</td><td>{e(person(C(k)["consultant"])["name"])}</td><td>{person(C(k)["consultant"])["phone"]}</td><td>{e(C(k)["hours"])}</td></tr>' for k in COMMUNITY_ORDER)
    j = person("jordan")
    body = f"""<p><b>Larkmoor Homes</b><br>{e(hq['street'])}<br>{hq['city']}, {hq['state']} {hq['zip']}<br>{COMPANY['phone']}<br>Office hours: {COMPANY['office_hours']}</p>
<p>Questions sent through this website go to {e(j['name'])}, our {e(j['title'])}, at {j['phone']}. Most are answered the same day.</p>
<h2>Sales offices</h2><div class="tablewrap"><table><tr><th>Community</th><th>Consultant</th><th>Phone</th><th>Hours</th></tr>{rows}</table></div>
<h2>Other departments</h2><ul><li>Warranty and customer care: (801) 555-0166. Emergencies at any hour: (801) 555-0167</li><li>Design center: (801) 555-0155</li><li>Larkmoor Home Lending: (801) 555-0177</li><li>Real estate agents: (801) 555-0188</li><li>Land: (801) 555-0199</li></ul>"""
    simple("/contact/", "Contact us", "Call, visit, or send a note.", body, side=visit_form(heading="Send us a note", button="Send"))
    simple("/schedule-a-visit/", "Schedule a visit", "Pick a neighborhood and a day, and a New Home Consultant will confirm a time.", f'<p>{MODEL_HOURS} {HOLIDAY_CLOSURES} Halden Fields is shown by appointment.</p><p>A first visit takes about an hour: a walk through the model, a look at available homesites and homes, and a printed price sheet to take with you.</p><div class="gallery">{img("living-4", "Inside a model home")}{img("kitchen-5", "A model home kitchen")}</div>', side=visit_form())
    write("/thank-you/", "Thank you", '<div class="wrap"><h1 style="margin-top:40px">Thank you</h1><p class="lead">We have your request and will be in touch shortly.</p><p><a class="btn" href="/">Back to the home page</a></p></div>')

def page_misc():
    b = person("becca")
    simple("/agents/", "Real estate agents", "We like working with agents, and we pay them.", f"""<h2>Commission</h2><p>{e(AGENT_COOP)} Commission is paid at closing. Options and homesite premiums are not part of the commission base.</p>
<h2>Registering a buyer</h2><ul><li>Come with your buyer on the first visit, or register them with the form on this page before they come.</li><li>A registration holds for 60 days.</li><li>If your buyer first contacted us on their own, tell us within two days of their first visit.</li></ul>
<h2>Good to know</h2><ul><li>Larkmoor uses its own purchase contract, not the state form.</li><li>Quick move-in homes are listed on the MLS. To-be-built homes are not.</li></ul><p>{e(b['name'])}, {e(b['title'])}: {b['phone']}.</p>""", side=visit_form(heading="Register a buyer", button="Register"))
    s = person("sam")
    simple("/sell-your-land/", "Sell your land", "Larkmoor buys land for future neighborhoods.", f"""<p>We look at parcels of five acres and more in Utah, Salt Lake and Davis counties, with or without approvals. We can close in cash, in phases, or as a partner with the owner.</p><p>{e(s['name'])}, {e(s['title'])}: {s['phone']}.</p>""", side=visit_form(heading="Tell us about your land", button="Send"))
    simple("/build-on-your-lot/", "Build on your lot", "Own a lot already? Larkmoor builds its Homestead plans on private lots in Utah County and the south end of Salt Lake County.", """<h2>What we need</h2><ul><li>A lot at least 60 feet wide with utilities at the street.</li><li>A soils report, or we can order one for about $1,800.</li></ul>
<h2>How it is priced</h2><p>The plan's build-on-your-lot price, plus site costs such as excavation, utility connections and permits, which we estimate in writing after walking the lot. Build-on-your-lot prices are quoted one at a time and are not the neighborhood base prices shown on this website.</p>
<h2>Where</h2><p>Within about 25 miles of Lehi. We do not build townhomes on private lots.</p>""", side=visit_form(heading="Ask about your lot", button="Send"))
    faq = "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in FAQ)
    simple("/faq/", "Questions buyers ask", "Straight answers to what we hear most.", faq, side=visit_form(heading="Ask something else", button="Send"))
    pics = "".join(img(n, a) for n, a in [("hero-home", "A home at dusk"), ("ext-jb", "A two-story home"), ("ext-two-story", "A two-story home"), ("ext-rambler", "A rambler"), ("ext-hf", "A home on a large lot"), ("townhomes", "Townhomes"), ("ext-three", "Three homes on a street"), ("ext-pond", "Homes beside a pond"),
        ("kitchen-1", "Kitchen"), ("kitchen-2", "Kitchen"), ("kitchen-4", "Kitchen"), ("kitchen-6", "Kitchen"), ("living-8", "Living room"), ("living-9", "Living room"), ("living-10", "Living room"), ("living-11", "Living room"), ("living-13", "Living room"), ("living-14", "Living room"), ("living-15", "Living room"),
        ("empty-room", "A finished room before move-in"), ("bed-1", "Bedroom"), ("bed-2", "Bedroom"), ("bath-1", "Bath"), ("stairs", "Entry and stairs"), ("office", "Home office"), ("playground", "Neighborhood playground"), ("park-path", "Trail")])
    simple("/gallery/", "Gallery", "Finished homes, inside and out.", f'<div class="gallery">{pics}</div><p class="fine">Photographs are stock photographs chosen to show the kind of homes Larkmoor builds. See <a href="/credits/">photo credits</a>.</p>')
    posts = ""
    for date, title, text in NEWS:
        path = f"/news/{slug(title)}/"
        nice = f"{['January','February','March','April','May','June','July','August','September','October','November','December'][int(date[5:7]) - 1]} {int(date[8:])}, {date[:4]}"
        posts += f'<h2><a href="{path}">{e(title)}</a></h2><p class="meta">{nice}</p><p>{e(text)}</p>'
        simple(path, title, nice, f"<p>{e(text)}</p><p><a href='/communities/'>See all communities</a> &middot; <a href='/offers/'>Current offers</a></p>", desc=text, trail=[("/news/", "News")])
    simple("/news/", "News", "What is new at Larkmoor.", posts)
    credit_rows = "".join(f'<tr><td>{e(n)}</td><td><a href="https://images.unsplash.com/photo-{pid}">photo-{pid}</a></td></tr>' for n, pid in sorted(PHOTOS.items()))
    simple("/credits/", "Photo credits", "Every photograph on this website comes from Unsplash and is used under the Unsplash License.", f'<p>None of them shows a Larkmoor home, because Larkmoor Homes does not exist. Floor plans, front views, site maps and the logo were drawn for this website.</p><div class="tablewrap"><table><tr><th>Where it is used</th><th>Unsplash photograph</th></tr>{credit_rows}</table></div>')
    simple("/privacy/", "Privacy policy", "What Larkmoor does with what you send us.", """<p>When you send a form on this website, Larkmoor Homes receives your name, email, phone number and message, and uses them to answer you about homes. Larkmoor uses software from Goodplace to help answer and follow up, so your message is also handled by Goodplace on Larkmoor's behalf.</p><p>We do not sell your details. Ask us to stop contacting you or to delete your details at any time by replying to any message or calling (801) 555-0100.</p><p>This website is a test website for a made-up builder. Please do not send real personal details unless you were invited to try it.</p>""")
    simple("/terms/", "Terms of use", "The short version.", "<p>Prices, plans, features, offers and availability on this website can change without notice and are not an offer to sell. Only a signed purchase contract sets the terms of a sale. Drawings are artist's drawings and sizes are approximate.</p><p>Larkmoor Homes is a made-up builder and nothing on this website is for sale.</p>")
    simple("/accessibility/", "Accessibility", "We want this website to work for everyone.", "<p>If something on this website is hard to use with a screen reader, a keyboard or at large text sizes, call (801) 555-0100 and we will help you by phone and fix the page.</p>")

def assets():
    a = os.path.join(OUT, "assets"); os.makedirs(os.path.join(a, "photos"), exist_ok=True); os.makedirs(os.path.join(a, "drawings"), exist_ok=True); os.makedirs(os.path.join(a, "docs"), exist_ok=True)
    open(os.path.join(a, "site.css"), "w").write(CSS)
    open(os.path.join(a, "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 44"><rect width="44" height="44" rx="8" fill="#1f3a34"/><path d="M6 30 L22 11 L38 30" fill="none" stroke="#b8643a" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><path d="M14 31 V23 H30 V31" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round"/></svg>')
    origin = SETTINGS["site_origin"].rstrip("/")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {origin}/sitemap.xml\n")
    urls = "".join(f"<url><loc>{origin}{p}</loc></url>" for p in PAGES if p != "/thank-you/")
    open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    shutil.copytree(os.path.join(HERE, "extra"), OUT, dirs_exist_ok=True)
    open(os.path.join(OUT, "404.html"), "w").write(shell("/404/", "Page not found", '<div class="wrap"><h1 style="margin-top:40px">We could not find that page</h1><p><a class="btn" href="/">Back to the home page</a></p></div>'))

def main():
    for d in os.listdir(OUT) if os.path.isdir(OUT) else []:
        if d not in ("assets", "api", "vercel.json"):
            p = os.path.join(OUT, d); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    page_home(); page_communities()
    for ck in COMMUNITY_ORDER:
        page_community(ck)
        if ck != "sorrel-ridge": page_homesites(ck)
    page_plans()
    for pk in PLAN_ORDER: page_plan(pk)
    page_qmi()
    for h in homes_for_sale_on_site(): page_home_detail(h)
    page_models(); page_offers(); page_financing(); page_design(); page_included(); page_process(); page_warranty(); page_about(); page_contact(); page_misc()
    assets()
    r = subprocess.run(["node", os.path.join(HERE, "raster.js"), SVG, os.path.join(OUT, "assets", "drawings")], capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip()[:400])
    print(len(PAGES), "pages")

if __name__ == "__main__":
    main()
