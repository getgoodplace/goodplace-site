# Larkmoor Homes: a made-up builder's website

Larkmoor Homes does not exist. Its website is here so Goodplace can be tried against a builder's
site that is as complete as a real one, without copying anyone's. No home, price, offer or person
on it is real, every page says so at the top and the bottom, and it asks search engines not to
list it.

- `larkmoor/` is the built website: plain files, served by a small Vercel project of its own whose
  Root Directory is `larkmoor`. Nothing in the main Goodplace website links to it.
- `larkmoor-src/` is what builds it. The folder is not served.

## Rebuilding

```
cd larkmoor-src
python3 photos.py            # only if a photograph is missing
python3 build_site.py        # pages, drawings, sitemap, robots.txt
python3 build_brochures.py   # the six PDFs the pages link to
```

It needs Python 3.12 or later with `reportlab` and `Pillow`, and Node with Playwright (the
drawings are turned from SVG into PNG in a browser).

## What is where

| File | What it holds |
|---|---|
| `bible.py` | Everything true about Larkmoor: communities, plans, prices, homes, offers, people. Near its end, the few places where the website runs behind that truth on purpose, as a real builder's site does. |
| `draw.py` | The floor plans, front views, site maps and logo. All drawn here. |
| `layout.py` | The shell every page shares, the styles, and the visit form. |
| `build_site.py` | The pages. |
| `build_brochures.py` | The PDFs. |
| `photos.py` | Which Unsplash photographs are used. They are used under the Unsplash License and listed on the site's Photo credits page. |
| `extra/api/visit.js` | The form's sender. It emails an inquiry to the sales inbox, as a builder's form tool does. It needs `RESEND_API_KEY` and `LEAD_INBOX` set on the Vercel project. |
| `settings.json` | The site's own address, and where Goodplace's line of code lives once the bar is ready. |

## Goodplace's line of code

`layout.py` writes one script tag just before `</body>`, from four values in `settings.json`:

- `bar_origin`: the address Goodplace is served from. It must be one that answers without a
  sign-in wall, or the bar's frame is refused.
- `builder_word` and `community_words`: the two words of each community's Goodplace address,
  `/<builder>/<community>`. They exist only once Larkmoor has been set up in Goodplace and the
  community is published, so they are filled in after that. `community_words` maps this site's
  name for a community (`juniper-bench`) to Goodplace's word for it.
- `default_community`: the community a page speaks for when it belongs to no one community (the
  home page, About, the floor plan library). Empty means those pages carry no bar.

The bar speaks for one community, and its script draws nothing for a tag that names none. So a
page gets the line only when both words are known. With all five communities named, 36 of the
81 pages carry it. With a default community as well, all 81 do.

The bar opens only on the website named on Larkmoor's record in Goodplace, over https. So the
address typed at setup must be the address this site is served from (`site_origin`).

## Rules

- Phone numbers stay in (801) 555-0100 to 555-0199, which are never assigned.
- No real person, address or builder goes on the site.
- `robots.txt` allows reading, because Goodplace's reader obeys it. Listing is refused with a
  `noindex` tag and header instead.
