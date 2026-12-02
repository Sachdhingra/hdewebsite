"""Writes plain HTML links into the homepage lists that main.js draws in the browser (rooms, showrooms and
featured products, plus a few Google reviews), so crawlers that do not run JavaScript can read them. Each list keeps its placeholder
and gets a <noscript> block; browsers with JavaScript replace the list exactly as before.

Featured products follow main.js featured(8): the first products of each room in catalogue order, taken
round by round. Reviews are shuffled on every visit in the browser; the fallback shows the first REVIEWS of
the real reviews in site/assets/js/data.js, in file order. Home packages keep their hand-written noscript links.

Called by tools/build_products.py after each catalogue sync, and can be run by hand:
    python3 tools/build_home_fallback.py
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "site"
ROOM_ORDER = ["living", "bedroom", "kitchen", "dining", "office", "storage"]
FEATURED = 8
REVIEWS = 3
STORES = [  # keep in step with stores in site/assets/js/config.js
    ("Patel Nagar Showroom", "No 23, Saharanpur Road, Patel Nagar, Dehradun, Uttarakhand 248001", "+91 99172 33664"),
]


def esc(s):
    return html.escape(str(s), quote=True)


def catalogue():
    text = (ROOT / "assets/js/catalog.js").read_text(encoding="utf-8")
    body = text[text.index("window.HDE_CATALOG = ") + len("window.HDE_CATALOG = "):].rstrip().rstrip(";")
    data = json.loads(re.sub(r"\b(updated|rooms|products)\s*:", r'"\1":', body))
    return data.get("products", [])


def rooms():
    text = (ROOT / "assets/js/data.js").read_text(encoding="utf-8")
    return re.findall(r'slug: "(\w+)", name: "([^"]+)", blurb: "([^"]+)"', text)


def reviews(n=REVIEWS):
    text = (ROOT / "assets/js/data.js").read_text(encoding="utf-8")
    block = text[text.index("reviews: ["):]
    block = block[:block.index("\n  ]")]
    q = r'"((?:[^"\\]|\\.)*)"'
    rows = re.findall(r'\{ name: %s, area: %s, date: %s, text: %s' % (q, q, q, q), block)
    return [tuple(json.loads('"%s"' % v) for v in row) for row in rows][:n]


def featured(products, n=FEATURED):
    by_room = {slug: [p for p in products if p.get("room") == slug] for slug in ROOM_ORDER}
    out = []
    for i in range(50):
        for slug in ROOM_ORDER:
            lst = by_room[slug]
            if i < len(lst) and len(out) < n:
                out.append(lst[i])
    return out


def home_fallback(products):
    room_items = "".join('<li><a href="collections.html#%s">%s</a>: %s</li>' % (esc(s), esc(n), esc(b))
                         for s, n, b in rooms())
    store_items = "".join('<li><strong>%s</strong>, %s. <a href="tel:+91%s">Call %s</a></li>' % (
        esc(n), esc(a), re.sub(r"\D", "", p)[-10:], esc(p)) for n, a, p in STORES)
    product_items = "".join('<li><a href="product/%s.html">%s</a></li>' % (esc(p["id"]), esc(p["name"]))
                            for p in featured(products) if p.get("id"))
    review_items = "".join('<figure class="review"><blockquote>%s</blockquote><figcaption><strong>%s</strong>, Google review%s%s</figcaption></figure>' % (
        esc(t), esc(n), (", " + esc(a)) if a != "Google review" else "", (", " + esc(d)) if d else "") for n, a, d, t in reviews())
    return {
        "reviews": '<noscript>%s</noscript>' % review_items,
        "rooms": '<noscript><ul>%s</ul></noscript>' % room_items,
        "stores": '<noscript><ul>%s</ul></noscript>' % store_items,
        "products": '<noscript><ul>%s</ul></noscript>' % product_items,
    }


PLACEHOLDERS = {
    "rooms": '<div class="rooms" data-rooms></div>',
    "stores": '<div class="stores" data-stores></div>',
    "products": '<div data-products data-limit="8"></div>',
    "reviews": '<div class="reviews" data-reviews></div>',
}


def apply(page_html, blocks):
    for key, placeholder in PLACEHOLDERS.items():
        if placeholder in page_html:
            opening = placeholder[:-len("</div>")]
            page_html = page_html.replace(placeholder, opening + blocks[key] + "</div>")
    return page_html


def main():
    path = ROOT / "index.html"
    s = path.read_text(encoding="utf-8")
    # Drop this script's previous blocks first. Only inside its own placeholders: other noscript
    # lists on the page (the room-package links in the bundle grid) are hand-written and must stay.
    for key, placeholder in PLACEHOLDERS.items():
        opening = placeholder[:-len("</div>")]
        s = re.sub(re.escape(opening) + r"(?:<noscript>.*?</noscript>)?</div>", placeholder, s, flags=re.S)
    blocks = home_fallback(catalogue())
    s = apply(s, blocks)
    path.write_text(s, encoding="utf-8", newline="\n")  # the site files use LF (CRLF made the whole file change)
    print("homepage fallback: rooms, stores, %d reviews and %d featured products" % (len(reviews()), len(featured(catalogue()))))


if __name__ == "__main__":
    main()
