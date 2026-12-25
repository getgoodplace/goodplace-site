# The shell every page of Larkmoor's website shares: head, header, footer, the visit form,
# and the one place where Goodplace's line of code goes (just before </body>).
import html, json, os
from bible import COMPANY, COMMUNITIES, COMMUNITY_ORDER
from draw import logo_svg

HERE = os.path.dirname(os.path.abspath(__file__))
SETTINGS = json.load(open(os.path.join(HERE, "settings.json")))
e = html.escape

CSS = """
:root{--green:#1f3a34;--green2:#2f6f5e;--clay:#b8643a;--cream:#f7f4ee;--ink:#22302c;--mute:#5d6b66;--line:#e2ddd2}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font:17px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;color:var(--ink);background:#fff}
h1,h2,h3{font-family:Georgia,"Times New Roman",serif;font-weight:500;line-height:1.2;color:var(--green);margin:0 0 .5em}
h1{font-size:2.5rem}h2{font-size:1.75rem;margin-top:1.6em}h3{font-size:1.2rem}
a{color:var(--green2)}img{max-width:100%;height:auto;display:block}
.wrap{max-width:1160px;margin:0 auto;padding:0 22px}
.top{background:var(--green);color:#fff;font-size:.86rem}.top .wrap{display:flex;justify-content:space-between;gap:16px;padding-top:7px;padding-bottom:7px}.top a{color:#fff;text-decoration:none;white-space:nowrap}
header.site{border-bottom:1px solid var(--line);background:#fff;position:sticky;top:0;z-index:5}
header.site .wrap{display:flex;align-items:center;justify-content:space-between;gap:18px;padding-top:12px;padding-bottom:12px}
header.site .logo svg{width:200px;height:auto;display:block}
nav.main{display:flex;flex-wrap:wrap;gap:4px 20px;font-size:.95rem}nav.main a{color:var(--ink);text-decoration:none;padding:4px 0;border-bottom:2px solid transparent}nav.main a:hover,nav.main a.on{border-color:var(--clay)}
.btn{display:inline-block;background:var(--clay);color:#fff;text-decoration:none;padding:11px 20px;border-radius:4px;font-weight:600;border:0;font-size:1rem;cursor:pointer}.btn.ghost{background:transparent;color:var(--green);border:1.5px solid var(--green)}.btn.light{background:#fff;color:var(--green)}
.hero{position:relative;color:#fff;background:#22302c}.hero img{width:100%;height:min(62vh,520px);object-fit:cover;opacity:.72}
.hero .over{position:absolute;inset:0;display:flex;align-items:flex-end}.hero .over .wrap{width:100%;padding-bottom:38px}.hero h1{color:#fff;font-size:3rem;max-width:760px;text-shadow:0 1px 12px #0006}.hero p{font-size:1.2rem;max-width:660px;text-shadow:0 1px 10px #0008;margin:.2em 0 1em}
.band{background:var(--cream);padding:42px 0;margin:46px 0}.band h2{margin-top:0}
section{padding:8px 0}.lead{font-size:1.18rem;color:#33443f;max-width:820px}
.crumbs{font-size:.86rem;color:var(--mute);padding:16px 0 4px}.crumbs a{color:var(--mute)}
.grid{display:grid;gap:24px;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));margin:18px 0}.grid.two{grid-template-columns:repeat(auto-fit,minmax(380px,1fr))}.grid.four{grid-template-columns:repeat(auto-fill,minmax(210px,1fr))}
.card{border:1px solid var(--line);border-radius:6px;overflow:hidden;background:#fff;display:flex;flex-direction:column}.card img{width:100%;aspect-ratio:3/2;object-fit:cover;background:#eef2f1}.card .in{padding:16px 18px 18px;display:flex;flex-direction:column;gap:6px;flex:1}.card h3{margin:0}.card h3 a{text-decoration:none;color:var(--green)}.card .price{font-weight:700;font-size:1.1rem}.card .meta{color:var(--mute);font-size:.92rem}
.badge{display:inline-block;font-size:.74rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;padding:3px 9px;border-radius:3px;background:#e7efe9;color:var(--green)}.badge.ready{background:var(--green2);color:#fff}.badge.uc{background:#e0a04a;color:#3b2a08}.badge.soon{background:#efe6da;color:#6b4a2f}.badge.close{background:#f3dcd0;color:#7a3b24}
.facts{display:flex;flex-wrap:wrap;gap:8px 28px;margin:14px 0;padding:14px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}.facts div{font-size:.95rem}.facts b{display:block;font-size:1.3rem;font-family:Georgia,serif;font-weight:500;color:var(--green)}
table{border-collapse:collapse;width:100%;margin:14px 0;font-size:.96rem}th,td{text-align:left;padding:9px 12px;border-bottom:1px solid var(--line);vertical-align:top}th{background:var(--cream);font-weight:600}
.tablewrap{overflow-x:auto}
.cols{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(280px,1fr);gap:44px;align-items:start}@media(max-width:860px){.cols{grid-template-columns:1fr}.hero h1{font-size:2rem}.hero p{font-size:1rem}h1{font-size:2rem}header.site{position:static}header.site .wrap{flex-wrap:wrap}header.site .logo svg{width:160px}header.site .btn{padding:8px 13px;font-size:.9rem}nav.main{order:3;width:100%;flex-wrap:nowrap;overflow-x:auto;white-space:nowrap;gap:18px;padding-bottom:4px}.grid.two{grid-template-columns:1fr}}
.side{background:var(--cream);border-radius:6px;padding:22px}.side h3{margin-top:0}
form.visit label{display:block;font-size:.86rem;font-weight:600;margin:10px 0 3px}form.visit input,form.visit select,form.visit textarea{width:100%;padding:9px 10px;border:1px solid #c9c4b8;border-radius:4px;font:inherit;background:#fff}form.visit .row{display:grid;grid-template-columns:1fr 1fr;gap:10px}form.visit .check{display:flex;gap:8px;align-items:flex-start;font-weight:400;font-size:.86rem}form.visit .check input{width:auto;margin-top:4px}form.visit .fine{font-size:.78rem;color:var(--mute);margin:10px 0}
.was{text-decoration:line-through;color:var(--mute);font-weight:400;margin-right:8px}
.offer{border-left:4px solid var(--clay);background:var(--cream);padding:16px 20px;margin:14px 0;border-radius:0 6px 6px 0}.offer h3{margin:0 0 4px}.offer .fine{font-size:.82rem;color:var(--mute);margin:.5em 0 0}
.fine{font-size:.82rem;color:var(--mute)}
ul.ticks{list-style:none;padding:0;columns:2;column-gap:36px}ul.ticks li{padding:4px 0 4px 26px;position:relative;break-inside:avoid}ul.ticks li:before{content:"";position:absolute;left:2px;top:13px;width:12px;height:6px;border-left:2px solid var(--clay);border-bottom:2px solid var(--clay);transform:rotate(-45deg)}@media(max-width:640px){ul.ticks{columns:1}}
.quote{border:1px solid var(--line);border-radius:6px;padding:20px 22px;background:#fff}.quote p{font-family:Georgia,serif;font-size:1.1rem;margin:0 0 10px}.quote cite{font-style:normal;color:var(--mute);font-size:.9rem}
.steps{counter-reset:s;list-style:none;padding:0}.steps li{counter-increment:s;padding:14px 0 14px 58px;position:relative;border-bottom:1px solid var(--line)}.steps li:before{content:counter(s);position:absolute;left:0;top:14px;width:38px;height:38px;border-radius:50%;background:var(--green);color:#fff;display:grid;place-items:center;font-family:Georgia,serif}.steps b{display:block}.steps .when{color:var(--clay);font-size:.85rem;font-weight:600;text-transform:uppercase;letter-spacing:.04em}
.gallery{display:grid;gap:10px;grid-template-columns:repeat(auto-fill,minmax(240px,1fr))}.gallery img{aspect-ratio:3/2;object-fit:cover;border-radius:4px;width:100%}
.plans img{border:1px solid var(--line);border-radius:6px;background:#fdfcf9}
footer.site{background:var(--green);color:#dfe8e4;margin-top:70px;padding:44px 0 26px;font-size:.92rem}footer.site a{color:#fff;text-decoration:none}footer.site .cols4{display:grid;grid-template-columns:1.3fr 1fr 1fr 1fr;gap:30px}@media(max-width:760px){footer.site .cols4{grid-template-columns:1fr 1fr}}footer.site h4{margin:0 0 8px;color:#fff;font-size:.82rem;letter-spacing:.08em;text-transform:uppercase}footer.site ul{list-style:none;padding:0;margin:0}footer.site li{padding:3px 0}footer.site .legal{border-top:1px solid #ffffff33;margin-top:30px;padding-top:18px;font-size:.8rem;color:#c5d3ce}
.madeup{background:#fff7e0;color:#5a4300;font-size:.84rem;text-align:center;padding:7px 12px;border-bottom:1px solid #ead9a0}
"""

NAV = [("/communities/", "Communities"), ("/floor-plans/", "Floor Plans"), ("/quick-move-ins/", "Quick Move-Ins"), ("/model-homes/", "Model Homes"),
       ("/offers/", "Offers"), ("/about/", "Why Larkmoor"), ("/contact/", "Contact")]
MADEUP = "Larkmoor Homes is a made-up builder. This website exists only to test Goodplace software, and no home, price, offer or person on it is real."

def img(name, alt, wide=False, cls=""):
    f = f"/assets/photos/{name}{'-wide' if wide else ''}.jpg"
    w, h = (1600, 760) if wide else (800, 533)
    return f'<img src="{f}" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy"{f" class={cls}" if cls else ""}>'

def bar_tag(community):
    """Goodplace's line of code. Empty until settings.json names where the bar lives and the two
    words of the community's Goodplace address. The bar speaks for one community, and its script
    draws nothing for a tag that names none, so a page gets the line only when it has both words:
    its own community's, or `default_community`'s on a page that belongs to no one community."""
    origin = SETTINGS.get("bar_origin", "").rstrip("/")
    word = SETTINGS.get("builder_word", "")
    words = SETTINGS.get("community_words", {})
    cw = words.get(community or "", "") or words.get(SETTINGS.get("default_community", ""), "")
    if not (origin and word and cw):
        return ""
    return f'<script async src="{origin}/bar.js" data-goodplace="{word}/{cw}"></script>\n'

def visit_form(community=None, home=None, plan=None, heading="Schedule a visit", button="Request a visit", interest=False):
    opts = "".join(f'<option value="{e(COMMUNITIES[k]["name"])}"{" selected" if k == community else ""}>{e(COMMUNITIES[k]["name"])}, {e(COMMUNITIES[k]["city"])}</option>' for k in COMMUNITY_ORDER)
    hidden = (f'<input type="hidden" name="home" value="{e(home)}">' if home else "") + (f'<input type="hidden" name="plan" value="{e(plan)}">' if plan else "")
    when = "" if interest else '<label for="f-day">Day you would like to visit</label><input id="f-day" name="visit_day" placeholder="For example, Saturday morning">'
    return f"""<form class="visit" method="post" action="/api/visit">
<h3>{e(heading)}</h3>{hidden}<input type="hidden" name="form" value="{e(heading)}">
<div class="row"><div><label for="f-first">First name</label><input id="f-first" name="first_name" required autocomplete="given-name"></div><div><label for="f-last">Last name</label><input id="f-last" name="last_name" required autocomplete="family-name"></div></div>
<label for="f-email">Email</label><input id="f-email" name="email" type="email" required autocomplete="email">
<label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel">
<label for="f-comm">Community</label><select id="f-comm" name="community"><option value="">Not sure yet</option>{opts}</select>
{when}
<label for="f-msg">Questions or comments</label><textarea id="f-msg" name="message" rows="3"></textarea>
<input name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px">
<label class="check"><input type="checkbox" name="has_agent" value="yes"> I am working with a real estate agent</label>
<p class="fine">By sending this form you agree that Larkmoor Homes may contact you by email, phone or text about your request. See our <a href="/privacy/">privacy policy</a>.</p>
<button class="btn" type="submit">{e(button)}</button>
</form>"""

def shell(path, title, body, desc="", community=None):
    canonical = SETTINGS["site_origin"].rstrip("/") + path
    nav = "".join(f'<a href="{h}"{" class=on" if path.startswith(h) else ""}>{t}</a>' for h, t in NAV)
    comms = "".join(f'<li><a href="/communities/{k}/">{e(COMMUNITIES[k]["name"])}, {e(COMMUNITIES[k]["city"])}</a></li>' for k in COMMUNITY_ORDER)
    hq = COMPANY["hq"]
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | Larkmoor Homes</title>
<meta name="description" content="{e(desc or COMPANY['tagline'])}">
<meta name="robots" content="noindex">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css"></head>
<body>
<div class="madeup">{MADEUP}</div>
<div class="top"><div class="wrap"><span>Model homes open Monday to Saturday, 11 am to 6 pm</span><a href="tel:+18015550100">{COMPANY['phone']}</a></div></div>
<header class="site"><div class="wrap"><a class="logo" href="/" aria-label="Larkmoor Homes, home page">{logo_svg()}</a><nav class="main" aria-label="Main">{nav}</nav><a class="btn" href="/schedule-a-visit/">Schedule a visit</a></div></header>
<main>
{body}
</main>
<footer class="site"><div class="wrap"><div class="cols4">
<div>{logo_svg(light=True).replace('<svg ', '<svg style="width:190px" ')}<p>{e(hq['street'])}<br>{hq['city']}, {hq['state']} {hq['zip']}<br><a href="tel:+18015550100">{COMPANY['phone']}</a><br>Office: {COMPANY['office_hours']}</p></div>
<div><h4>Communities</h4><ul>{comms}</ul></div>
<div><h4>Find a home</h4><ul><li><a href="/floor-plans/">Floor plans</a></li><li><a href="/quick-move-ins/">Quick move-in homes</a></li><li><a href="/model-homes/">Model homes</a></li><li><a href="/offers/">Current offers</a></li><li><a href="/financing/">Financing</a></li><li><a href="/design-center/">Design center</a></li><li><a href="/included-features/">Included features</a></li><li><a href="/build-on-your-lot/">Build on your lot</a></li></ul></div>
<div><h4>Larkmoor</h4><ul><li><a href="/about/">Our story</a></li><li><a href="/about/team/">Sales team</a></li><li><a href="/about/testimonials/">Homeowner reviews</a></li><li><a href="/building-process/">Building process</a></li><li><a href="/warranty/">Warranty</a></li><li><a href="/agents/">Real estate agents</a></li><li><a href="/sell-your-land/">Sell your land</a></li><li><a href="/faq/">Questions</a></li><li><a href="/news/">News</a></li><li><a href="/gallery/">Gallery</a></li></ul></div>
</div>
<div class="legal"><p>{MADEUP}</p><p>Equal Housing Opportunity. Larkmoor Homes sells to every buyer on the same terms, in keeping with the Fair Housing Act. Prices, plans, features, offers and availability can change without notice. Square footage and room sizes are approximate. Drawings are artist's drawings and photographs may show options that cost extra or homes of another plan.</p>
<p>&copy; 2026 {COMPANY['legal']} &middot; <a href="/privacy/">Privacy</a> &middot; <a href="/terms/">Terms</a> &middot; <a href="/accessibility/">Accessibility</a> &middot; <a href="/credits/">Photo credits</a> &middot; <a href="/about/careers/">Careers</a></p></div>
</div></footer>
<script>document.querySelectorAll('form.visit').forEach(function(f){{f.addEventListener('submit',function(ev){{ev.preventDefault();var b=f.querySelector('button');b.disabled=true;b.textContent='Sending';fetch(f.action,{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(Object.assign(Object.fromEntries(new FormData(f)),{{page:location.pathname}}))}}).then(function(r){{if(!r.ok)throw 0;f.innerHTML='<h3>Thank you</h3><p>We have your request and will be in touch shortly.</p>'}}).catch(function(){{b.disabled=false;b.textContent='Try again';}})}})}});</script>
{bar_tag(community)}</body></html>
"""
