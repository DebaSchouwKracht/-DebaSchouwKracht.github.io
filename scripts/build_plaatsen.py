#!/usr/bin/env python3
"""Build city landing pages and werkgebied.html from scripts/plaatsen_data.py."""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from plaatsen_data import CITIES, PROVINCE_BLURBS  # noqa: E402

PHONE_TEL = "tel:+31659012504"
PHONE_TXT = "06 59 01 25 04"
WA = "https://wa.me/31659012504?text="
SITE = "https://debaschouwkracht.nl"

PHOTOS = {
    "rvs": {
        "base": "werk-rvs-rookkanaal",
        "w": 800,
        "h": 1010,
        "alt": "Schoorsteenveger van Deba Schouwkracht veegt een rvs rookkanaal aan een buitenmuur",
        "pos": "center 36%",
    },
    "ladder": {
        "base": "werk-ladder-gevel",
        "w": 800,
        "h": 1301,
        "alt": "Schoorsteenveger van Deba Schouwkracht werkt op een ladder bij het dak",
        "pos": "center 22%",
    },
    "camera": {
        "base": "werk-camera-inspectie",
        "w": 800,
        "h": 1314,
        "alt": "Laserliner-inspectiecamera tijdens een camera-inspectie van het rookkanaal",
        "pos": "center 40%",
    },
}


def esc(value):
    return html.escape(value, quote=True)


def wa_link(city):
    text = (
        f"Goedendag Deba Schouwkracht, ik wil graag een schoorsteenveegbeurt aanvragen in {city}. "
        "Mijn postcode is: "
    )
    from urllib.parse import quote
    return WA + quote(text)


def img_tag(key, lazy=False):
    photo = PHOTOS[key]
    base = photo["base"]
    srcset = ", ".join(
        f"assets/{base}-{w}.webp {w}w" for w in (480, 800, 1200)
    )
    extra = 'loading="lazy" ' if lazy else 'fetchpriority="high" '
    return (
        f'<img src="assets/{base}-800.webp" srcset="{srcset}" '
        f'sizes="(max-width: 800px) calc(100vw - 36px), 460px" '
        f'width="{photo["w"]}" height="{photo["h"]}" alt="{esc(photo["alt"])}" '
        f'style="object-position:{photo["pos"]}" {extra}decoding="async">'
    )


def word_count(parts):
    text = " ".join(parts)
    text = re.sub(r"<[^>]+>", " ", text)
    return len(re.findall(r"\S+", text))


def sentences(text):
    text = re.sub(r"<[^>]+>", " ", text)
    bits = re.split(r"(?<=[.!?])\s+", text.strip())
    return [re.sub(r"\s+", " ", b).strip() for b in bits if len(b.split()) >= 12]


HEADER = """<!doctype html>
<html lang="nl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#102b43">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="nl_NL">
  <meta property="og:site_name" content="Deba Schouwkracht">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{image}">
  <link rel="icon" href="assets/favicon.svg">
  <link rel="stylesheet" href="plaats.css">
  <script type="application/ld+json">
{service_json}
  </script>
  <script type="application/ld+json">
{faq_json}
  </script>
</head>
<body>
  <div class="topline">
    <div class="container">
      <span>Veilig stoken begint met goed onderhoud</span>
      <span>Bel: <a href="{tel}">{phone}</a></span>
    </div>
  </div>
  <header>
    <div class="container nav">
      <a class="brand" href="/">
        <img src="assets/logo-128.webp" alt="Deba Schouwkracht logo" width="128" height="128">
        <span><strong>Deba Schouwkracht</strong><small>Schoorsteen &amp; woningonderhoud</small></span>
      </a>
      <nav class="navlinks" aria-label="Hoofdnavigatie">
        <a href="/#wc">Woningcheck</a>
        <a href="/#diensten">Diensten</a>
        <a href="/#prijzen">Tarieven</a>
        <a href="/#contact">Contact</a>
      </nav>
    </div>
  </header>
"""

FOOTER = """  <footer>
    <div class="container">
      <span>© <span id="year">2026</span> Deba Schouwkracht</span>
      <span class="footer-links">
        <a href="mailto:debaschouwkracht@zohomail.eu">debaschouwkracht@zohomail.eu</a>
        <a href="werkgebied.html">Werkgebied</a>
        <a href="privacy.html">Privacy</a>
      </span>
      <span>Alle prijzen zijn inclusief voorrijkosten en veegbewijs.</span>
    </div>
  </footer>
  <nav class="bar rust-contactbar" aria-label="Direct contact">
    <a href="{tel}">Bel ons</a>
    <a href="{wa}" target="_blank" rel="noopener">WhatsApp</a>
  </nav>
  <script>document.getElementById("year").textContent=new Date().getFullYear();</script>
  <script src="assistent.js" defer></script>
</body>
</html>
"""


def render_city(city, by_slug):
    name = city["name"]
    slug = city["slug"]
    canonical = f"{SITE}/schoorsteenveger-{slug}.html"
    title = f"Schoorsteenveger {name} | Schoorsteen vegen vanaf € 75 | Deba Schouwkracht"
    photo = PHOTOS[city["photo"]]
    image = f"{SITE}/assets/{photo['base']}-1200.webp"
    service = {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": f"Schoorsteenvegen in {name}",
        "serviceType": "Schoorsteenvegen",
        "url": canonical,
        "provider": {
            "@type": "HomeAndConstructionBusiness",
            "@id": f"{SITE}/#bedrijf",
            "name": "Deba Schouwkracht",
            "url": f"{SITE}/",
            "telephone": "+31659012504",
            "email": "debaschouwkracht@zohomail.eu",
            "address": {
                "@type": "PostalAddress",
                "addressLocality": "Eindhoven",
                "addressRegion": "Noord-Brabant",
                "addressCountry": "NL",
            },
        },
        "areaServed": {"@type": "City", "name": name},
        "offers": {
            "@type": "Offer",
            "price": "75.00",
            "priceCurrency": "EUR",
            "url": canonical,
            "description": "€ 75 per rookkanaal, inclusief voorrijkosten en veegbewijs. De exacte prijs, ook bij een adres verder weg, wordt vooraf via WhatsApp bevestigd.",
        },
    }
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in city["faqs"]
        ],
    }
    parts = [city["lead"], city["near_intro"]]
    blocks = []
    for heading, paragraphs in city["sections"]:
        blocks.append(f"    <h2>{esc(heading)}</h2>")
        for paragraph in paragraphs:
            blocks.append(f"    <p>{esc(paragraph)}</p>")
            parts.append(paragraph)
    photo_order = ["rvs", "ladder", "camera"]
    photo2 = photo_order[(photo_order.index(city["photo"]) + 1) % 3]
    faq_html = []
    for q, a in city["faqs"]:
        parts.extend([q, a])
        faq_html.append(
            "      <details>\n"
            f"        <summary>{esc(q)}</summary>\n"
            f"        <p>{esc(a)}</p>\n"
            "      </details>"
        )
    chips = []
    for near in city["near"]:
        other = by_slug[near]
        chips.append(
            f'<a href="schoorsteenveger-{near}.html">Schoorsteenveger in {esc(other["name"])}</a>'
        )
    wa = wa_link(name)
    body = f"""<main>
  <section class="hero">
    <div class="container hero-grid">
      <div>
        <p class="crumb"><a href="/">Home</a> · <a href="werkgebied.html">Werkgebied</a> · {esc(name)}</p>
        <span class="eyebrow">{esc(city["province"].upper())}</span>
        <h1>Schoorsteenveger in {esc(name)}</h1>
        <p>{esc(city["lead"])}</p>
        <p class="price-line">€ 75 per rookkanaal, inclusief voorrijkosten en veegbewijs.</p>
        <div class="actions">
          <a class="btn" href="{esc(wa)}" target="_blank" rel="noopener">Plan een veegbeurt via WhatsApp</a>
          <a class="btn outline" href="{PHONE_TEL}">Bel {PHONE_TXT}</a>
        </div>
      </div>
      {img_tag(city["photo"]).replace("<img ", '<img class="hero-photo" ', 1)}
    </div>
  </section>
  <article class="container prose">
{chr(10).join(blocks)}
    <figure class="figure">
      {img_tag(photo2, lazy=True)}
      <figcaption>Werk van Deba Schouwkracht. De foto hoort niet bij een bepaald adres in {esc(name)}.</figcaption>
    </figure>
  </article>
  <section class="faq container" aria-labelledby="faq-title">
    <h2 id="faq-title">Vragen uit {esc(name)}</h2>
{chr(10).join(faq_html)}
  </section>
  <section class="nearby">
    <div class="container">
      <h2>Plaatsen in de buurt</h2>
      <p>{esc(city["near_intro"])}</p>
      <div class="chips">
        {"".join(chips)}
      </div>
      <p><a href="werkgebied.html">Alle plaatsen in het werkgebied</a> · <a href="/#wc">Gratis woningcheck</a> · <a href="schoorsteenvegen.html">Meer over schoorsteenvegen</a></p>
    </div>
  </section>
</main>
"""
    page = HEADER.format(
        title=esc(title),
        description=esc(city["meta"]),
        canonical=canonical,
        image=image,
        service_json=json.dumps(service, ensure_ascii=False, indent=2),
        faq_json=json.dumps(faq_ld, ensure_ascii=False, indent=2),
        tel=PHONE_TEL,
        phone=PHONE_TXT,
    ) + body + FOOTER.format(tel=PHONE_TEL, phone=PHONE_TXT, wa=esc(wa))
    counted = word_count(parts)
    return page, counted, parts


def render_overview(cities):
    order = [
        "Noord-Brabant",
        "Limburg",
        "Gelderland",
        "Utrecht",
        "Zuid-Holland",
        "Noord-Holland",
        "Overijssel",
        "Groningen",
        "Friesland",
    ]
    grouped = {name: [] for name in order}
    for city in cities:
        grouped[city["province"]].append(city)
    groups = []
    for province in order:
        items = grouped[province]
        links = "\n".join(
            f'        <a href="schoorsteenveger-{c["slug"]}.html">Schoorsteenveger in {esc(c["name"])}</a>'
            for c in items
        )
        groups.append(
            f"""    <section class="group">
      <h2>{esc(province)}</h2>
      <p>{esc(PROVINCE_BLURBS[province])}</p>
      <div class="chips">
{links}
      </div>
    </section>"""
        )
    title = "Werkgebied | Schoorsteenveger vanuit Eindhoven | Deba Schouwkracht"
    description = (
        "Deba Schouwkracht veegt schoorstenen vanuit Eindhoven in Noord-Brabant, Limburg, "
        "Gelderland, Utrecht en de rest van Nederland. Bekijk alle plaatsen."
    )
    canonical = f"{SITE}/werkgebied.html"
    intro = """<main>
  <section class="hero">
    <div class="container hero-grid">
      <div>
        <p class="crumb"><a href="/">Home</a> · Werkgebied</p>
        <span class="eyebrow">VANUIT EINDHOVEN</span>
        <h1>Werkgebied</h1>
        <p>Deba Schouwkracht is gevestigd in Eindhoven en reist voor schoorsteenvegen door Nederland. Er is geen vestiging in de andere steden op deze pagina. U maakt een afspraak via WhatsApp of telefoon; de prijs bevestigen wij vooraf.</p>
        <p class="price-line">€ 75 per rookkanaal, inclusief voorrijkosten en veegbewijs.</p>
        <div class="actions">
          <a class="btn" href="{wa}" target="_blank" rel="noopener">Afspraak via WhatsApp</a>
          <a class="btn outline" href="{tel}">Bel {phone}</a>
        </div>
      </div>
      {photo}
    </div>
  </section>
  <article class="container prose">
    <h2>Hoe u een plaats kiest</h2>
    <p>Staat uw woonplaats in de lijst, open dan de bijbehorende pagina voor uitleg over de woningen in die omgeving en de dorpen eromheen. Staat uw dorp er niet bij, dan kunt u toch een afspraak vragen. Noem in uw bericht de plaats en de postcode. Voor adressen verder weg kan het tarief € 110 per rookkanaal zijn. Dat zeggen wij niet per stad vast: u hoort het bedrag voordat u een moment prikt.</p>
    <p>Op elke plaatselijke pagina leest u wat een veegbewijs is, hoe een camera-inspectie past bij een veegbeurt, en hoe de <a href="/#wc">woningcheck</a> op de homepage werkt. De check laat een luchtfoto en openbare gebouwgegevens zien. Het is geen oordeel over uw rookkanaal.</p>
    <h2>Geen kantoor per stad</h2>
    <details>
      <summary>Hebben jullie een kantoor in elke stad?</summary>
      <p>Nee. Deba Schouwkracht is gevestigd in Eindhoven en reist naar de afspraak. Er is geen aparte vestiging in de andere plaatsen.</p>
    </details>
  </article>
  <div class="container groups">
{groups}
  </div>
</main>
""".format(
        wa=esc(wa_link("Nederland")),
        tel=PHONE_TEL,
        phone=PHONE_TXT,
        photo=img_tag("ladder").replace("<img ", '<img class="hero-photo" ', 1),
        groups="\n".join(groups),
    )
    page = HEADER.format(
        title=esc(title),
        description=esc(description),
        canonical=canonical,
        image=f"{SITE}/assets/werk-ladder-gevel-1200.webp",
        service_json=json.dumps(
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": "Schoorsteenvegen in Nederland",
                "serviceType": "Schoorsteenvegen",
                "url": canonical,
                "provider": {"@id": f"{SITE}/#bedrijf", "name": "Deba Schouwkracht", "url": f"{SITE}/"},
                "areaServed": {"@type": "Country", "name": "Nederland"},
            },
            ensure_ascii=False,
            indent=2,
        ),
        faq_json=json.dumps(
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "Hebben jullie een kantoor in elke stad?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Nee. Deba Schouwkracht is gevestigd in Eindhoven en reist naar de afspraak. Er is geen aparte vestiging in de andere plaatsen.",
                        },
                    }
                ],
            },
            ensure_ascii=False,
            indent=2,
        ),
        tel=PHONE_TEL,
        phone=PHONE_TXT,
    )
    # Overview uses the same header, which expects FAQ schema. That is fine.
    # Remove the unused second script expectation: HEADER always includes both. Good.
    return page + intro + FOOTER.format(tel=PHONE_TEL, phone=PHONE_TXT, wa=esc(wa_link("Nederland")))


def main():
    by_slug = {c["slug"]: c for c in CITIES}
    if len(by_slug) != len(CITIES):
        raise SystemExit("duplicate slug")
    problems = []
    sentence_owner = {}
    counts = []
    for city in CITIES:
        missing = [n for n in city["near"] if n not in by_slug or n == city["slug"]]
        if not 3 <= len(city["near"]) <= 5 or missing:
            problems.append(f"{city['slug']} neighbours {city['near']} missing {missing}")
        page, count, parts = render_city(city, by_slug)
        counts.append((city["slug"], count))
        if not 350 <= count <= 600:
            problems.append(f"{city['slug']} word count {count}")
        if "btw" in page.lower() or "74,50" in page or "74.50" in page:
            problems.append(f"{city['slug']} has forbidden text")
        visible_110 = sum(part.count("€ 110") for part in parts)
        if visible_110 != 1:
            problems.append(f"{city['slug']} € 110 count {visible_110}")
        blob = " ".join(parts)
        for sentence in sentences(blob):
            key = sentence.lower()
            if key in sentence_owner and sentence_owner[key] != city["slug"]:
                problems.append(f"shared sentence {city['slug']} == {sentence_owner[key]}: {sentence[:90]}")
            else:
                sentence_owner[key] = city["slug"]
        (ROOT / f"schoorsteenveger-{city['slug']}.html").write_text(page, encoding="utf-8")
    overview = render_overview(CITIES)
    if "btw" in overview.lower() or "74,50" in overview:
        problems.append("overview forbidden text")
    (ROOT / "werkgebied.html").write_text(overview, encoding="utf-8")
    locs = [
        f"{SITE}/",
        f"{SITE}/schoorsteenvegen.html",
        f"{SITE}/privacy.html",
        f"{SITE}/werkgebied.html",
    ] + [f"{SITE}/schoorsteenveger-{c['slug']}.html" for c in CITIES]
    urls = "\n".join(f"  <url>\n    <loc>{loc}</loc>\n  </url>" for loc in locs)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}\n</urlset>\n",
        encoding="utf-8",
    )
    for slug, count in counts:
        print(f"{count:4} {slug}")
    if problems:
        print("PROBLEMS")
        for item in problems:
            print(" -", item)
        raise SystemExit(1)
    print(f"OK {len(CITIES)} cities")


if __name__ == "__main__":
    main()
