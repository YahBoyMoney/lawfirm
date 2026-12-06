#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import html
import json
from datetime import datetime, timezone
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from site_data import GARDEN_SOURCES, PRACTICES, RESOURCE_GUIDES  # noqa: E402


DOMAIN = "https://berhelaw.com"
PHONE_DISPLAY = "909-609-6685"
PHONE_HREF = "tel:+19096096685"
INTAKE_ENDPOINT = "https://admin.berhelaw.com/api/leads/case-review"
FORM_VERSION = "2026-07-11.2"
CONSENT_VERSION = "2026-07-11"
BUILD_DATE = "2026-07-11"
GARDEN_FEED_STALE_DAYS = 14
GARDEN_FEED_PATH = ROOT / "data/garden-grove-chemical-leak-updates.json"
FIRM_NAME = "The Berhe Law Firm, APC"
BRAND_LOGO_SRC = "/images/the-berhe-law-firm-apc-logo-white.png"
BRAND_LOGO_WIDTH = 1251
BRAND_LOGO_HEIGHT = 745
SOCIAL_IMAGE_URL = f"{DOMAIN}/images/og-the-berhe-law-firm-apc.png"
POSTAL_ADDRESS = {
    "@type": "PostalAddress",
    "streetAddress": "901 Via Piemonte, Suite 230",
    "addressLocality": "Ontario",
    "addressRegion": "CA",
    "postalCode": "91764-8500",
    "addressCountry": "US",
}
FIRM_ADDRESS_TEXT = "901 Via Piemonte, Suite 230, Ontario, CA 91764-8500"

HOME_FAQS = [
    (
        "What does the initial California case review cost?",
        "There is no charge for an initial case review to evaluate fit. If The Berhe Law Firm, APC offers representation, all fee terms and cost arrangements are set out plainly in a signed written agreement before any attorney-client relationship begins.",
    ),
    (
        "Should I call 909-609-6685 or submit the online review form?",
        "Call 909-609-6685 immediately if you are facing a court summons, a public-entity incident, a vehicle sitting in a tow yard, or a written severance or insurance deadline. For non-emergency screening, our online form lets you share basic conflict-check facts at your convenience.",
    ),
    (
        "Why shouldn't I speak with the other side's insurance adjuster first?",
        "Opposing liability adjusters are trained to lock in recorded estimates about speed, visibility, fault, and symptoms before diagnostic imaging or scene investigation is complete. Putting legal screening ahead of voluntary statements protects the accuracy of your record.",
    ),
    (
        "Does submitting the website form hire The Berhe Law Firm, APC or pause my legal deadline?",
        "No. Submitting an online inquiry or speaking with our office during screening does not create an attorney-client relationship and does not pause any statutory or contractual deadline. Representation begins only if both sides execute a signed written agreement.",
    ),
    (
        "What information should I leave out of my first online message?",
        "Share who was involved, when and where the event occurred in California, and any stated deadline so we can run a conflict check first. Hold back confidential strategy memos, privileged records, or sensitive personal files until we confirm conflict clearance.",
    ),
    (
        "What types of California cases does the firm handle?",
        "We screen serious personal injury and wrongful death collisions, catastrophic trauma, commercial truck and rideshare crashes, workplace retaliation and wrongful termination, civil-rights and public-entity misconduct, insurance bad faith, California Lemon Law, living trust planning, and select civil litigation.",
    ),
    (
        "Where is the firm based, and do you review matters across California?",
        "The Berhe Law Firm, APC is headquartered in Ontario, California and evaluates qualifying civil litigation, injury, workplace, coverage, and estate-planning matters statewide across California.",
    ),
    (
        "What if I do not have every police report, medical record, or contract yet?",
        "Do not wait weeks for a finalized report while video footage and electronic logs overwrite. Reach out with the dates, names, and facts you have today so we can identify what needs to be preserved immediately.",
    ),
]

CASE_EVALUATION_STEPS = [
    (
        "Stage 01",
        "Conflict screening and deadline triage",
        "We verify the legal names of every opposing driver, employer, insurer, or public agency for conflicts of interest and check immediately for summonses, government-claim clocks, or active release deadlines.",
        "Have ready: full party names, California city or county, incident date, and any deadline letter.",
    ),
    (
        "Stage 02",
        "Perishable evidence and spoliation mapping",
        "Before memories fade or retention loops overwrite digital files, we pinpoint traffic cameras, dashcams, commercial ELD telematics, tow-yard vehicles, and HR or claim portal records that require preservation.",
        "Have ready: report numbers, tow-yard details, camera locations, and untouched photos.",
    ),
    (
        "Stage 03",
        "Liability, immunity, and coverage architecture",
        "Attorney Tamerat S. Berhe evaluates fault mechanics, statutory or contractual defenses, public-entity rules, and every primary, commercial, umbrella, or UM/UIM policy layer on the field.",
        "Have ready: insurance declarations pages, contracts, repair orders, or denial letters.",
    ),
    (
        "Stage 04",
        "Damages proof and economic proportionality",
        "We examine medical diagnoses, future treatment trajectories, wage and career loss, or contractual harm so you get a candid assessment of what can be proved rather than inflated sales talk.",
        "Have ready: discharge summaries, specialist referrals, pay records, or out-of-pocket logs.",
    ),
    (
        "Stage 05",
        "Clear engagement terms or candid declination",
        "When a matter fits our docket, we present scope and fee terms in a plain written agreement. When we are not the right fit, we tell you directly so you can pursue other counsel without losing time.",
        "Outcome: a signed written representation agreement or clear written closure.",
    ),
]


def e(value: str) -> str:
    return html.escape(str(value), quote=True)


def asset_digest(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()[:12]


def write_file(files: dict[Path, bytes], rel: str, content: str | bytes) -> None:
    data = content.encode("utf-8") if isinstance(content, str) else content
    files[ROOT / rel] = data


def sweep_words(sentence: str, accents: set[str]) -> str:
    tokens = sentence.split(" ")
    rendered = []
    for token in tokens:
        clean = token.strip(".,;:!?").lower()
        cls = "sweep-word sweep-word--accent" if clean in accents else "sweep-word"
        rendered.append(f'<span class="{cls}">{e(token)}</span>')
    return " ".join(rendered)


def plate_picture(plate: str, alt: str = "", *, fetchpriority: str | None = None, width: int = 1600, height: int = 900) -> str:
    prio = f' fetchpriority="{e(fetchpriority)}"' if fetchpriority else ""
    loading = "" if fetchpriority == "high" else ' loading="lazy"'
    return f"""<picture>
  <source srcset="/images/{e(plate)}.webp" type="image/webp">
  <img src="/images/{e(plate)}.jpg" alt="{e(alt)}" width="{width}" height="{height}" decoding="async"{prio}{loading}>
</picture>"""


def inner_hero(
    *,
    eyebrow: str,
    title: str,
    lead: str,
    primary_label: str = "Start your free case review",
    primary_href: str = "/free-case-review/",
    secondary_label: str = f"Call {PHONE_DISPLAY}",
    secondary_href: str = PHONE_HREF,
    plate: str = "hero-chamber",
    ambient_video: bool = False,
    hero_modifier: str = "hero--case-art",
) -> str:
    video_markup = ""
    if ambient_video:
        video_markup = (
            f'<video data-ambient-video src="/media/dossier-kinetic-loop.mp4" '
            f'poster="/images/{e(plate)}.webp" muted loop playsinline preload="metadata" aria-hidden="true"></video>'
        )
    return f"""<section class="hero {e(hero_modifier)}" data-hero>
  <div class="hero-grid">
    <div class="hero-copy">
      <span class="eyebrow">{e(eyebrow)}</span>
      <h1>{e(title)}</h1>
      <p class="lead">{e(lead)}</p>
      <div class="actions">
        <a class="button button-primary" href="{e(primary_href)}">{e(primary_label)}</a>
        <a class="button button-secondary" href="{e(secondary_href)}">{e(secondary_label)}</a>
      </div>
    </div>
    <div class="hero-media" aria-hidden="true">
      {plate_picture(plate, "", fetchpriority="high")}
      {video_markup}
    </div>
  </div>
</section>"""


def proof_band() -> str:
    return f"""<section class="proof-band" aria-label="Firm credentials and intake standards">
  <div class="inner">
    <div><strong>California Trial &amp; Civil Counsel</strong><span>Led by Attorney <a href="/attorney-tam-berhe/">Tamerat S. Berhe</a> from Ontario, serving clients statewide.</span></div>
    <div><strong>Evidence-First Screening</strong><span>Immediate focus on surveillance loops, fleet telematics, and statutory claim clocks.</span></div>
    <div><strong>Direct Attorney Accountability</strong><span>Candid merits feedback and <a href="/case-review-process/">structured 5-stage evaluation</a> without call-mill scripts.</span></div>
    <div><strong>Call or Screen Online</strong><span>Speak with our office at <a href="{PHONE_HREF}">{PHONE_DISPLAY}</a> or <a href="/free-case-review/">start a free case review</a>.</span></div>
  </div>
</section>"""


def breadcrumbs(items: list[tuple[str, str | None]]) -> str:
    if not items:
        return ""
    lis = []
    for label, href in items:
        if href:
            lis.append(f'<li><a href="{e(href)}">{e(label)}</a></li>')
        else:
            lis.append(f'<li aria-current="page">{e(label)}</li>')
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>{"".join(lis)}</ol></nav>'


def schema_graph(
    route: str,
    title: str,
    description: str,
    crumbs: list[tuple[str, str | None]] | None = None,
    faqs: list[tuple[str, str]] | None = None,
    service_name: str | None = None,
    article: dict | None = None,
) -> str:
    url = f"{DOMAIN}{route}"
    firm_node = {
        "@type": "LegalService",
        "@id": f"{DOMAIN}/#firm",
        "name": FIRM_NAME,
        "url": f"{DOMAIN}/",
        "image": SOCIAL_IMAGE_URL,
        "logo": f"{DOMAIN}{BRAND_LOGO_SRC}",
        "telephone": "+1-909-609-6685",
        "priceRange": "Free initial case review",
        "address": POSTAL_ADDRESS,
        "areaServed": {"@type": "AdministrativeArea", "name": "California"},
        "founder": {
            "@type": "Person",
            "name": "Tamerat S. Berhe",
            "jobTitle": "Founder and Principal Attorney",
            "url": f"{DOMAIN}/attorney-tam-berhe/",
        },
        "serviceType": [
            "Personal injury law",
            "Catastrophic injury litigation",
            "Wrongful death claims",
            "Employment and retaliation law",
            "Civil rights and government accountability",
            "Insurance bad faith litigation",
            "Consumer protection and California Lemon Law",
            "California living trust planning",
            "Select civil litigation",
        ],
    }
    graph: list[dict] = [
        firm_node,
        {
            "@type": "WebSite",
            "@id": f"{DOMAIN}/#website",
            "url": f"{DOMAIN}/",
            "name": FIRM_NAME,
            "publisher": {"@id": f"{DOMAIN}/#firm"},
        },
        {
            "@type": "WebPage",
            "@id": f"{url}#webpage",
            "url": url,
            "name": title,
            "description": description,
            "isPartOf": {"@id": f"{DOMAIN}/#website"},
            "about": {"@id": f"{DOMAIN}/#firm"},
        },
    ]
    if service_name:
        graph.append(
            {
                "@type": "LegalService",
                "@id": f"{url}#service",
                "name": f"{service_name} | {FIRM_NAME}",
                "serviceType": service_name,
                "url": url,
                "telephone": "+1-909-609-6685",
                "address": POSTAL_ADDRESS,
                "provider": {"@id": f"{DOMAIN}/#firm"},
                "areaServed": {"@type": "AdministrativeArea", "name": "California"},
            }
        )
    if article:
        graph.append(
            {
                "@type": "Article",
                "@id": f"{url}#article",
                "headline": article["headline"],
                "description": description,
                "image": SOCIAL_IMAGE_URL,
                "datePublished": article["datePublished"],
                "dateModified": article["dateModified"],
                "author": {
                    "@type": "Person",
                    "name": "Tamerat S. Berhe",
                    "url": f"{DOMAIN}/attorney-tam-berhe/",
                },
                "publisher": {"@id": f"{DOMAIN}/#firm"},
                "mainEntityOfPage": {"@id": f"{url}#webpage"},
            }
        )
    if crumbs:
        elements = []
        for idx, (label, href) in enumerate(crumbs, 1):
            item_url = f"{DOMAIN}{href}" if href else url
            elements.append(
                {
                    "@type": "ListItem",
                    "position": idx,
                    "name": label,
                    "item": item_url,
                }
            )
        graph.append(
            {
                "@type": "BreadcrumbList",
                "@id": f"{url}#breadcrumbs",
                "itemListElement": elements,
            }
        )
    if faqs:
        graph.append(
            {
                "@type": "FAQPage",
                "@id": f"{url}#faq",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a_txt},
                    }
                    for q, a_txt in faqs
                ],
            }
        )
    payload = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    return f'<script type="application/ld+json">{payload}</script>'


def faq_block(heading: str, intro: str, items: list[tuple[str, str]]) -> str:
    rows = []
    for q, ans in items:
        # Strip inline HTML tags ONLY when generating JSON-LD? Wait: test_faq_schema_matches_visible_questions_on_every_page
        # checks visible `p.get_text(" ", strip=True)` == `acceptedAnswer.text`!
        rows.append(
            f'<details class="faq-item"><summary>{e(q)}</summary><p>{ans}</p></details>'
        )
    return f"""<div class="faq-panel" data-reveal>
  <span class="eyebrow">Direct Answers</span>
  <h2>{e(heading)}</h2>
  <p class="section-intro">{e(intro)}</p>
  <div class="faq-list">{"".join(rows)}</div>
</div>"""


def strip_tags(raw_html: str) -> str:
    import re
    cleaned = re.sub(r"<[^>]+>", "", raw_html)
    return " ".join(html.unescape(cleaned).split())


def faqs_for_schema(items: list[tuple[str, str]]) -> list[tuple[str, str]]:
    from bs4 import BeautifulSoup
    return [(q, BeautifulSoup(f"<p>{a_txt}</p>", "html.parser").get_text(" ", strip=True)) for q, a_txt in items]


def related_links_block(heading: str, links: list[tuple[str, str]]) -> str:
    lis = "".join(
        f'<li><a href="{e(href)}">{e(label)}<span aria-hidden="true">-&gt;</span></a></li>'
        for label, href in links
    )
    return f"""<nav class="related-links" aria-label="{e(heading)}" data-reveal>
  <span class="eyebrow">{e(heading)}</span>
  <ul>{lis}</ul>
</nav>"""


def cta_band(
    heading: str,
    copy: str,
    *,
    primary_label: str = "Start your free case review",
    primary_href: str = "/free-case-review/",
    deep: bool = False,
) -> str:
    cls = "cta-band cta-band--deep" if deep else "cta-band"
    return f"""<div class="{cls}" data-reveal>
  <div>
    <h2>{e(heading)}</h2>
    <p>{e(copy)}</p>
  </div>
  <div class="cta-band-actions">
    <a class="button button-primary" href="{e(primary_href)}">{e(primary_label)}</a>
    <a class="button button-secondary" href="{PHONE_HREF}">Call {PHONE_DISPLAY}</a>
  </div>
</div>"""


def intake_form(
    *,
    form_id: str,
    route: str,
    matter_type: str,
    submit_label: str = "Submit conflict-safe case review",
    summary_label: str = "Brief non-confidential summary (dates, city/county, opposing party names)",
    extra_fields: str = "",
) -> str:
    page_url = f"{DOMAIN}{route}"
    phone_err_id = f"{form_id}-phone-error"
    summary_hint_id = f"{form_id}-summary-note"
    return f"""<form class="intake-form" id="{e(form_id)}" action="{INTAKE_ENDPOINT}" method="POST" accept-charset="UTF-8" data-intake-form>
  <input type="hidden" name="form_version" value="{FORM_VERSION}">
  <input type="hidden" name="consent_version" value="{CONSENT_VERSION}">
  <input type="hidden" name="matterType" value="{e(matter_type)}">
  <input type="hidden" name="page_url" value="{e(page_url)}">
  <input type="hidden" name="referrer" value="">
  <input type="hidden" name="campaign" value="">
  <div class="honeypot" aria-hidden="true">
    <label for="{e(form_id)}-bot">Leave this field blank</label>
    <input id="{e(form_id)}-bot" type="text" name="bot-field" tabindex="-1" autocomplete="off" aria-hidden="true">
  </div>
  <div class="field-grid">
    <div class="field">
      <label for="{e(form_id)}-first">First name</label>
      <input id="{e(form_id)}-first" type="text" name="firstName" autocomplete="given-name" required aria-required="true">
    </div>
    <div class="field">
      <label for="{e(form_id)}-last">Last name</label>
      <input id="{e(form_id)}-last" type="text" name="lastName" autocomplete="family-name" required aria-required="true">
    </div>
  </div>
  <div class="field-grid">
    <div class="field">
      <label for="{e(form_id)}-phone">Best callback phone</label>
      <input id="{e(form_id)}-phone" type="tel" name="phone" autocomplete="tel" inputmode="tel" minlength="7" maxlength="25" pattern="^(?=(?:.*\\d){{7,15}})[+()0-9.\\s-]{{7,25}}$" aria-describedby="{e(phone_err_id)}" required aria-required="true">
      <p class="field-error" id="{e(phone_err_id)}" data-phone-error aria-live="polite"></p>
    </div>
    <div class="field">
      <label for="{e(form_id)}-email">Email address</label>
      <input id="{e(form_id)}-email" type="email" name="email" autocomplete="email" inputmode="email" required aria-required="true">
    </div>
  </div>
  {extra_fields}
  <div class="field">
    <label for="{e(form_id)}-summary">{e(summary_label)}</label>
    <textarea id="{e(form_id)}-summary" name="summary" autocapitalize="sentences" aria-describedby="{e(summary_hint_id)}" required aria-required="true"></textarea>
    <small id="{e(summary_hint_id)}">Share basic facts, dates, and opposing party names for conflict screening. Do not include sensitive or privileged strategy documents until requested.</small>
  </div>
  <div class="field consent">
    <input id="{e(form_id)}-consent" type="checkbox" name="consent" value="accepted" required aria-required="true">
    <label for="{e(form_id)}-consent">I understand that submitting this form requests a preliminary screening only, does not pause any legal deadline, and does not create an attorney-client relationship without a signed written agreement with {FIRM_NAME}.</label>
  </div>
  <button class="button button-primary" type="submit">{e(submit_label)}</button>
  <p class="form-status" data-form-status aria-live="polite"></p>
</form>"""


def page_shell(
    *,
    route: str,
    title: str,
    description: str,
    body: str,
    css_href: str,
    js_href: str,
    intake_js_href: str | None = None,
    crumbs: list[tuple[str, str | None]] | None = None,
    faqs: list[tuple[str, str]] | None = None,
    service_name: str | None = None,
    article: dict | None = None,
    noindex: bool = False,
    active_nav: str = "",
    preload_home_hero: bool = False,
) -> str:
    canonical_url = f"{DOMAIN}{route}"
    robots_meta = '<meta name="robots" content="noindex, nofollow">' if noindex else '<meta name="robots" content="index, follow">'
    og_type = "article" if article else "website"
    article_meta = ""
    if article:
        article_meta = (
            f'\n  <meta property="article:published_time" content="{e(article["datePublished"])}">'
            f'\n  <meta property="article:modified_time" content="{e(article["dateModified"])}">'
        )
    preload_hero = ""
    if preload_home_hero:
        preload_hero = (
            '\n  <link rel="preload" as="image" href="/images/hero-chamber-mobile.webp" type="image/webp" media="(max-width:600px)">'
            '\n  <link rel="preload" as="image" href="/images/hero-chamber.webp" type="image/webp" media="(min-width:601px)">'
        )
    nav_items = [
        ("Practice Areas", "/practice-areas/", "practices"),
        ("Attorney", "/attorney-tam-berhe/", "attorney"),
        ("Process", "/case-review-process/", "process"),
        ("Resources", "/resources/", "resources"),
        ("Referrals", "/referrals-co-counsel/", "referrals"),
        ("Case Review", "/free-case-review/", "review"),
    ]
    nav_links = []
    for label, href, key in nav_items:
        cur = ' aria-current="page"' if key == active_nav else ""
        nav_links.append(f'<li><a href="{e(href)}"{cur}>{e(label)}</a></li>')

    intake_script = f'\n  <script src="{e(intake_js_href)}" defer></script>' if intake_js_href else ""
    crumb_html = breadcrumbs(crumbs or [])
    json_ld = schema_graph(
        route=route,
        title=title,
        description=description,
        crumbs=crumbs,
        faqs=faqs_for_schema(faqs) if faqs else None,
        service_name=service_name,
        article=article,
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}">
  <meta name="generator" content="BerheLaw static builder">
  <meta name="theme-color" content="#0b151d">
  {robots_meta}
  <link rel="canonical" href="{e(canonical_url)}">
  <link rel="icon" type="image/png" href="/images/berhe-law-icon.png">
  <link rel="preload" href="/fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>{preload_hero}
  <meta property="og:site_name" content="{FIRM_NAME}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(description)}">
  <meta property="og:url" content="{e(canonical_url)}">
  <meta property="og:image" content="{SOCIAL_IMAGE_URL}">{article_meta}
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(title)}">
  <meta name="twitter:description" content="{e(description)}">
  <meta name="twitter:image" content="{SOCIAL_IMAGE_URL}">
  <link rel="stylesheet" href="{e(css_href)}">
  <script src="{e(js_href)}" defer></script>{intake_script}
  {json_ld}
</head>
<body>
  <a class="skip-link" href="#main">Skip to main content</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="/" aria-label="{FIRM_NAME} home">
        <img class="brand-logo" src="{BRAND_LOGO_SRC}" alt="{FIRM_NAME}" width="{BRAND_LOGO_WIDTH}" height="{BRAND_LOGO_HEIGHT}" decoding="async">
      </a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-navigation" aria-label="Open menu">Menu</button>
      <nav class="site-nav" id="site-navigation" aria-label="Primary navigation" data-open="false">
        <ul>{"".join(nav_links)}</ul>
      </nav>
      <a class="header-call" href="{PHONE_HREF}">Call {PHONE_DISPLAY}</a>
    </div>
    <div class="scroll-progress" aria-hidden="true"><span class="scroll-progress-bar"></span></div>
  </header>
  {crumb_html}
  <main id="main">
{body}
  </main>
  <footer class="site-footer">
    <div class="footer-grid">
      <div>
        <a class="brand" href="/" aria-label="{FIRM_NAME} home">
          <img class="brand-logo" src="{BRAND_LOGO_SRC}" alt="{FIRM_NAME}" width="{BRAND_LOGO_WIDTH}" height="{BRAND_LOGO_HEIGHT}" decoding="async">
        </a>
        <p>{FIRM_NAME} represents individuals, families, and select commercial clients in high-consequence California injury, workplace, civil-rights, insurance, consumer, and estate-planning matters.</p>
        <p><strong>Principal Office:</strong> {FIRM_ADDRESS_TEXT}<br><strong>Direct Intake Line:</strong> <a href="{PHONE_HREF}">{PHONE_DISPLAY}</a></p>
      </div>
      <div>
        <span class="eyebrow">Practice Lanes</span>
        <ul>
          <li><a href="/practice-areas/">All California Practice Areas</a></li>
          <li><a href="/practice-areas/personal-injury-wrongful-death/">Personal Injury &amp; Wrongful Death</a></li>
          <li><a href="/practice-areas/catastrophic-injury/">Catastrophic Injury</a></li>
          <li><a href="/landing/truck-fleet-rideshare-accident-california/">Truck, Fleet &amp; Rideshare Crashes</a></li>
          <li><a href="/practice-areas/employment-workplace-claims/">Employment &amp; Retaliation</a></li>
          <li><a href="/practice-areas/civil-rights-government-accountability/">Civil Rights &amp; Public Entities</a></li>
          <li><a href="/practice-areas/insurance-bad-faith/">Insurance Bad Faith</a></li>
          <li><a href="/living-trust/">California Living Trusts</a></li>
        </ul>
      </div>
      <div>
        <span class="eyebrow">Firm &amp; Client Guides</span>
        <ul>
          <li><a href="/free-case-review/">Start a Free Case Review</a></li>
          <li><a href="/attorney-tam-berhe/">Attorney Tamerat S. Berhe</a></li>
          <li><a href="/case-review-process/">5-Stage Case Review Process</a></li>
          <li><a href="/resources/">Client Resource Library</a></li>
          <li><a href="/referrals-co-counsel/">Attorney Referrals &amp; Co-Counsel</a></li>
          <li><a href="/landing/garden-grove-chemical-leak/">Garden Grove Incident Resource</a></li>
          <li><a href="/privacy.html">Privacy Policy</a> · <a href="/terms.html">Terms</a> · <a href="/disclaimer.html">Disclaimer</a></li>
        </ul>
      </div>
    </div>
    <p class="legal-note">Attorney Advertising. {FIRM_NAME} is responsible for this website. Principal office: {FIRM_ADDRESS_TEXT}. Information on this website is general educational material for California matters, is not legal advice, and does not calculate any filing deadline. Contacting our office or submitting an online form does not create an attorney-client relationship; representation begins only after conflict clearance and a signed written agreement executed by {FIRM_NAME}. Past legal experience never predicts or guarantees a future outcome.</p>
  </footer>
  <div class="mobile-actions" aria-label="Quick contact actions">
    <a href="{PHONE_HREF}">Call {PHONE_DISPLAY}</a>
    <a href="/free-case-review/">Free Case Review</a>
  </div>
</body>
</html>
"""


def build_home(css_href: str, js_href: str, intake_js_href: str) -> str:
    manifesto_sentence = (
        "Corporations, commercial insurers, and public agencies deploy defense teams within hours, "
        "while waiting quietly costs you the video, the digital logs, and the courtroom leverage "
        "that decide serious California claims."
    )
    manifesto_html = sweep_words(
        manifesto_sentence,
        {"corporations", "insurers", "hours", "video", "digital", "logs", "leverage", "california"},
    )

    forensic_tracks = [
        (
            "01 / Video & Intersection Cameras",
            "Storefront security loops, residential doorbells, dashcams, and transit feeds routinely overwrite within days unless identified and locked down immediately.",
        ),
        (
            "02 / Commercial ELD & Fleet Telematics",
            "Tractor-trailer hours-of-service logs, hard-braking telemetry, GPS dispatch trails, and rideshare app-phase records sit on corporate servers that cycle on schedule.",
        ),
        (
            "03 / Workplace Portals & HR Chronology",
            "Once an employer cuts login credentials, Slack threads, shift schedules, commission dashboards, and prior strong reviews move behind defense counsel walls.",
        ),
        (
            "04 / Policy Clauses & Government Clocks",
            "California Government Claims Act notices, contractual policy suit-limitation windows, and severance waivers expire long before ordinary civil lawsuit deadlines.",
        ),
    ]
    pill_buttons = []
    for idx, (label, detail) in enumerate(forensic_tracks):
        pressed = "true" if idx == 0 else "false"
        pill_buttons.append(
            f'<button class="forensic-pill" type="button" data-forensic-pill data-detail="{e(detail)}" '
            f'data-locked="false" aria-pressed="{pressed}">'
            f'<span class="forensic-pill-title">{e(label)}</span>'
            f'<span class="forensic-pill-state">VOLATILE RISK</span></button>'
        )

    unique_plates = [
        ("plate-injury-architecture", "Injury and commercial crash forensic architecture"),
        ("plate-institutional-accountability", "Institutional and workplace accountability architecture"),
        ("plate-policy-bad-faith", "Insurance policy and consumer contract architecture"),
        ("hero-chamber", "Select civil litigation counsel chamber"),
    ]
    plate_layers = []
    for p_idx, (p_id, p_alt) in enumerate(unique_plates):
        active = "true" if p_idx == 0 else "false"
        plate_layers.append(
            f'<div class="practice-plate" data-plate-id="{e(p_id)}" data-active="{active}">'
            f'{plate_picture(p_id, "")}</div>'
        )

    practice_cards = []
    for idx, p in enumerate(PRACTICES):
        href = f'/practice-areas/{p["slug"]}/'
        intake_href = f'/free-case-review/?matter={p["slug"]}#general-review'
        active = "true" if idx == 0 else "false"
        practice_cards.append(
            f"""<article class="home-practice-card" data-practice-card data-practice-index="{idx}" data-active="{active}" data-plate="{e(p["plate"])}" data-title="{e(p["title"])}" data-adversary="{e(p["adversary"])}" data-proof="{e(p["key_proof"])}" data-href="{e(intake_href)}">
  <div class="home-practice-top">
    <span class="home-practice-number">0{idx + 1} / Practice Lane</span>
    <span class="home-practice-badge">{e(p["urgency_badge"])}</span>
  </div>
  <h3><a href="{e(href)}">{e(p["title"])}</a></h3>
  <p>{e(p["card"])}</p>
  <a class="text-link" href="{e(href)}">Explore {e(p["title"])} <span aria-hidden="true">-&gt;</span></a>
</article>"""
        )

    timeline_items = []
    for idx, (stage_lbl, heading, desc, bring) in enumerate(CASE_EVALUATION_STEPS, 1):
        timeline_items.append(
            f"""<li class="case-step" data-timeline-step data-step="{idx}">
  <span class="case-step-dot" aria-hidden="true"></span>
  <span class="case-step-index">{e(stage_lbl)}</span>
  <h3>{e(heading)}</h3>
  <p>{e(desc)}</p>
  <p class="case-step-bring">{e(bring)}</p>
</li>"""
        )

    first_p = PRACTICES[0]
    body = f"""    <section class="home-hero scroll-stage" data-hero data-scrub-stage="hero" data-pointer-stage>
      <div class="home-hero-stage">
        <div class="home-hero-art" aria-hidden="true">
          <picture>
            <source srcset="/images/hero-chamber-mobile.webp" media="(max-width:600px)" type="image/webp">
            <source srcset="/images/hero-chamber.webp" type="image/webp">
            <img src="/images/hero-chamber.jpg" alt="" width="1600" height="900" fetchpriority="high" decoding="async">
          </picture>
          <video class="scrub-video" data-scrub-src="/media/hero-chamber-scrub.mp4" poster="/images/hero-chamber.webp" muted playsinline preload="none" aria-hidden="true"></video>
        </div>
        <div class="home-hero-gridlines" aria-hidden="true"></div>
        <div class="home-hero-inner">
          <div class="home-hero-copy">
            <span class="eyebrow">California Trial &amp; Civil Litigation Counsel</span>
            <h1>The other side started building its defense on day one.</h1>
            <p class="home-hero-lead">Serious injury. Wrongful termination. Insurance bad faith. Public-entity misconduct. Before you give a recorded statement or sign away leverage, put an attorney-led California litigation screen between you and the institution across the table.</p>
            <div class="home-hero-actions">
              <a class="button-call" href="{PHONE_HREF}"><span>Call now</span><strong>{PHONE_DISPLAY}</strong></a>
              <a class="button-secondary-light" href="/free-case-review/">Start your free case review</a>
            </div>
            <p class="home-hero-urgency"><strong>Scroll to scrub the case dossier.</strong> Free initial screening · No obligation without a signed written agreement · Serving clients across California.</p>
          </div>
          <div class="home-hero-hud">
            <div class="hud-telemetry" aria-label="Case readiness telemetry">
              <div class="hud-telemetry-top">
                <span class="hud-live-dot">Case Architecture Scrub</span>
                <small data-scrub-time>FRAME 00:00 / 00:08</small>
              </div>
              <div class="hud-scrub-meter" aria-hidden="true"><span class="hud-scrub-fill"></span></div>
              <ul class="hud-beats">
                <li class="hud-beat" data-active="true"><strong>01 / Immediate Defense Asymmetry</strong><span>Carriers and employers mobilize investigators while claimants recover.</span></li>
                <li class="hud-beat" data-active="false"><strong>02 / Perishable Proof Lock</strong><span>Cameras, ELD telematics, and portal records require early preservation.</span></li>
                <li class="hud-beat" data-active="false"><strong>03 / Trial-Ready File Structure</strong><span>Every accepted matter is built as if a California jury will read the record.</span></li>
              </ul>
            </div>
            <aside class="home-attorney-card" aria-label="Principal attorney">
              <img src="/images/tam-berhe.jpg" alt="Attorney Tamerat S. Berhe" width="200" height="200" decoding="async">
              <div>
                <span class="eyebrow">Founder &amp; Principal Counsel</span>
                <h3>Tamerat S. Berhe</h3>
              </div>
              <p>Direct California litigation screening from Ontario, CA. We evaluate fault, vanishing proof, and real coverage layers before advising your next move.</p>
              <a class="text-link text-link-light" href="/attorney-tam-berhe/">Meet Attorney Tam Berhe <span aria-hidden="true">-&gt;</span></a>
            </aside>
          </div>
        </div>
      </div>
    </section>

    {proof_band()}

    <section class="manifesto-band" data-word-sweep aria-label="Litigation readiness principle">
      <div class="manifesto-inner">
        <span class="eyebrow">Why Early Counsel Changes Leverage</span>
        <p class="manifesto-copy">{manifesto_html}</p>
      </div>
    </section>

    <section class="forensic-stage scroll-stage" data-scrub-stage="forensic" aria-labelledby="forensic-heading">
      <div class="forensic-stage-pin">
        <div class="forensic-grid">
          <div class="forensic-copy">
            <span class="eyebrow">Scroll-Scrubbed Evidence Clock</span>
            <h2 id="forensic-heading">Watch what disappears while unrepresented claimants wait.</h2>
            <p class="section-intro">Scroll down to sweep the preservation timeline, or select any evidence lane below to inspect how institutional files cycle out.</p>
            <div class="forensic-pills" role="group" aria-label="Forensic evidence retention tracks">
              {"".join(pill_buttons)}
            </div>
            <p class="forensic-detail" id="forensic-detail-copy">{e(forensic_tracks[0][1])}</p>
            <div class="home-hero-actions">
              <a class="button-call" href="{PHONE_HREF}"><span>Urgent screening</span><strong>{PHONE_DISPLAY}</strong></a>
              <a class="button-secondary-light" href="/resources/deadlines-and-early-review/">Read timing &amp; preservation guide</a>
            </div>
          </div>
          <div class="forensic-monitor">
            <div class="forensic-monitor-bar">
              <span data-forensic-day>DAY 01 WINDOW</span>
              <span data-forensic-locked>0/4 EXHIBITS LOCKED</span>
            </div>
            <div class="forensic-video-frame" aria-hidden="true">
              <picture>
                <source srcset="/images/evidence-clock-poster.webp" type="image/webp">
                <img src="/images/evidence-clock-poster.jpg" alt="" width="1280" height="720" loading="lazy" decoding="async">
              </picture>
              <video class="scrub-video" data-scrub-src="/media/evidence-clock-scrub.mp4" poster="/images/evidence-clock-poster.webp" muted playsinline preload="none" aria-hidden="true"></video>
            </div>
            <div class="forensic-scrub-caption">
              <span>Scroll down to lock volatile tracks</span>
              <span>Scroll up to rewind retention decay</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section paper practice-matrix-section" data-practice-matrix aria-labelledby="practices-heading">
      <div class="section-inner">
        <div class="home-section-heading" data-reveal>
          <div>
            <span class="eyebrow">Focused California Docket</span>
            <h2 id="practices-heading">Seven litigation lanes built for institutional adversaries.</h2>
          </div>
          <p>We do not run a high-volume billboard mill. Each matter is screened for provable liability, preserved documentation, and economic stakes that justify serious California advocacy.</p>
        </div>
        <div class="practice-matrix-grid">
          <aside class="practice-stage-sticky" aria-label="Selected practice area briefing">
            <div class="practice-stage-media" aria-hidden="true">
              {"".join(plate_layers)}
              <div class="practice-stage-reticle"></div>
            </div>
            <div class="practice-stage-body">
              <span class="eyebrow">Active Litigation Profile</span>
              <h3 id="practice-hud-title">{e(first_p["title"])}</h3>
              <div class="practice-stage-meta">
                <div><strong>Typical Opposing Side</strong><span id="practice-hud-adversary">{e(first_p["adversary"])}</span></div>
                <div><strong>First Proof to Preserve</strong><span id="practice-hud-proof">{e(first_p["key_proof"])}</span></div>
              </div>
              <a class="button button-call button-call-wide" id="practice-hud-link" href="/free-case-review/?matter={e(first_p["slug"])}#general-review"><span>Screen this matter</span><strong>Free Case Review</strong></a>
            </div>
          </aside>
          <div>
            <div class="home-practice-grid" data-reveal-group>
              {"".join(practice_cards)}
            </div>
            <div class="home-inline-cta" data-reveal>
              <p><strong>Commercial truck, delivery fleet, or rideshare collision?</strong> Dedicated spoliation checklists apply to USDOT carriers, ELD logs, and Uber or Lyft app tiers. Planning ahead for your family's real estate? Explore our <a href="/living-trust/">California Living Trust</a> guide.</p>
              <a class="button button-primary" href="/landing/truck-fleet-rideshare-accident-california/">Commercial Crash Guide</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section case-review-timeline" data-timeline aria-labelledby="timeline-heading">
      <div class="section-inner">
        <div class="home-section-heading" data-reveal>
          <div>
            <span class="eyebrow">Disciplined Intake Architecture</span>
            <h2 id="timeline-heading">Five stages from your first call to a clear written plan.</h2>
          </div>
          <p>Most frustration with lawyers comes from vague intake promises. Here is the exact sequence we use to evaluate every prospective California claim.</p>
        </div>
        <div class="timeline-architecture-grid">
          <div class="blueprint-card" data-reveal>
            <span class="eyebrow">Litigation Schematic</span>
            <h3>Built for trial scrutiny from intake forward.</h3>
            <svg class="blueprint-svg" viewBox="0 0 360 260" fill="none" aria-hidden="true">
              <rect x="16" y="16" width="328" height="228" stroke="#d4b66d" stroke-opacity="0.28" stroke-width="1.5"/>
              <line x1="56" y1="48" x2="56" y2="212" stroke="#d4b66d" stroke-opacity="0.24" stroke-width="1.5"/>
              <path class="blueprint-path" d="M56 52 H178 L210 84 H308 M56 102 H148 L184 130 H308 M56 156 H164 L198 182 H308 M56 208 H308" stroke="#d4b66d" stroke-width="2.2" stroke-linecap="round"/>
              <circle cx="56" cy="52" r="5" fill="#d4b66d"/>
              <circle cx="56" cy="102" r="5" fill="#d4b66d"/>
              <circle cx="56" cy="156" r="5" fill="#d4b66d"/>
              <circle cx="56" cy="208" r="5" fill="#d4b66d"/>
              <circle cx="308" cy="84" r="5" fill="#fcfaf6"/>
              <circle cx="308" cy="130" r="5" fill="#fcfaf6"/>
              <circle cx="308" cy="182" r="5" fill="#fcfaf6"/>
              <circle cx="308" cy="208" r="5" fill="#d4b66d"/>
            </svg>
            <p>Every stage filters for objective proof, statutory timing, and economic fit before either side commits to litigation.</p>
            <a class="text-link text-link-light" href="/case-review-process/">Read full evaluation criteria <span aria-hidden="true">-&gt;</span></a>
          </div>
          <div class="case-track">
            <div class="case-track-rail" aria-hidden="true"><span class="case-track-fill"></span></div>
            <ol class="case-steps">
              {"".join(timeline_items)}
            </ol>
          </div>
        </div>
      </div>
    </section>

    <section class="section paper home-preserve" aria-labelledby="preserve-heading">
      <div class="section-inner">
        <div class="home-section-heading" data-reveal>
          <div>
            <span class="eyebrow">Immediate Self-Protection</span>
            <h2 id="preserve-heading">Four moves that protect your leverage before you even hire counsel.</h2>
          </div>
          <p>What happens in the first week after a crash, termination, or claim denial often matters more than clever courtroom arguments a year later.</p>
        </div>
        <div class="preserve-grid" data-reveal-group>
          <article class="preserve-card" data-reveal>
            <span class="eyebrow">Protocol 01</span>
            <h3>Decline opposing recorded statements</h3>
            <p>You do not owe an opposing driver's or fleet's liability adjuster a recorded interview while medicated, shaken, or awaiting specialist imaging. Read our <a href="/resources/insurance-claim-communication/">insurance communication guide</a>.</p>
          </article>
          <article class="preserve-card" data-reveal>
            <span class="eyebrow">Protocol 02</span>
            <h3>Freeze original photos, dashcams, and vehicles</h3>
            <p>Save unedited videos with original timestamps, copy dashcam cards before loop recording resumes, and track tow-yard locations before signing salvage releases. See <a href="/resources/after-a-collision-first-steps/">collision first steps</a>.</p>
          </article>
          <article class="preserve-card" data-reveal>
            <span class="eyebrow">Protocol 03</span>
            <h3>Keep workplace documentation strictly lawful</h3>
            <p>Organize your own pay stubs, handbooks, reviews, and private chronology at home while never downloading proprietary company databases. Review <a href="/resources/workplace-documentation/">safe workplace documentation</a>.</p>
          </article>
          <article class="preserve-card" data-reveal>
            <span class="eyebrow">Protocol 04</span>
            <h3>Check hidden government and policy clocks</h3>
            <p>Public-agency claims, administrative workplace filings, and insurance suit-limitation clauses expire rapidly. Prepare efficiently with our <a href="/resources/prepare-for-case-review/">case review readiness guide</a>.</p>
          </article>
        </div>
        <div class="home-inline-cta" data-reveal>
          <p>Want step-by-step California checklists before you call? Browse all six plain-English guides in our client resource library, including our <a href="/resources/commercial-vehicle-evidence-checklist/">commercial vehicle evidence checklist</a>.</p>
          <a class="button button-secondary" href="/resources/">Open Resource Library</a>
        </div>
      </div>
    </section>

    <section class="section home-advocate" aria-labelledby="counsel-heading">
      <div class="section-inner">
        <div class="home-advocate-grid" data-reveal>
          <div class="home-portrait">
            <img src="/images/tam-berhe.jpg" alt="Tamerat S. Berhe, Founder of The Berhe Law Firm, APC" width="200" height="200" loading="lazy" decoding="async">
          </div>
          <div>
            <span class="eyebrow">Principal Trial &amp; Litigation Counsel</span>
            <h2 id="counsel-heading">Led personally by Attorney Tamerat S. Berhe.</h2>
            <p>When a serious injury, workplace retaliation, or bad-faith denial threatens your livelihood, you deserve straightforward evaluation from an accountable California attorney, not an anonymous intake call center.</p>
            <p>Admitted to the State Bar of California (#298992) and based in Ontario, California, Tam Berhe approaches every accepted file with disciplined fact development, candid communication, and trial-minded preparation.</p>
            <div class="actions">
              <a class="button button-primary" href="/attorney-tam-berhe/">Read Attorney Profile</a>
              <a class="button button-secondary" href="/referrals-co-counsel/">Attorney Co-Counsel &amp; Referrals</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section paper" aria-label="Frequently asked questions">
      <div class="section-inner">
        {faq_block("Clear answers before you reach out.", "Understand how our free California case screening, communication boundaries, and written representation agreements work.", HOME_FAQS)}
      </div>
    </section>

    <section class="section deep" id="case-review" aria-labelledby="intake-heading">
      <div class="section-inner intake-wrap">
        <div>
          <span class="eyebrow">Calm, Direct Intake Floor</span>
          <h2 id="intake-heading">Put experienced California eyes on your facts today.</h2>
          <p class="section-intro">If a deadline, court summons, tow-yard release, or aggressive adjuster is pressing you right now, call our direct line first. Otherwise, send a concise conflict-safe summary using the form.</p>
          <a class="home-form-call" href="{PHONE_HREF}">Call {PHONE_DISPLAY}</a>
          <div class="notice">
            <strong>Conflict-safe intake notice:</strong> Share dates, California location, and full names of opposing parties so we can check conflicts first. Submitting this form does not create an attorney-client relationship or pause any deadline without a signed written agreement.
          </div>
          <p class="muted">Need specialized screening questions for a commercial crash, workplace termination, or living trust? Open the <a href="/free-case-review/">full California case review page</a>.</p>
        </div>
        {intake_form(form_id="home-review", route="/", matter_type="General civil matter")}
      </div>
    </section>"""

    return page_shell(
        route="/",
        title="California Injury and Civil Rights Lawyer | The Berhe Law Firm, APC",
        description="Serious California injury, commercial crash, workplace retaliation, civil rights, and insurance bad faith counsel. Call 909-609-6685 or start a free California case review.",
        body=body,
        css_href=css_href,
        js_href=js_href,
        intake_js_href=intake_js_href,
        faqs=HOME_FAQS,
        preload_home_hero=True,
    )


def build_practice_hub(css_href: str, js_href: str) -> str:
    crumbs = [("Home", "/"), ("Practice Areas", None)]
    items = []
    for idx, p in enumerate(PRACTICES, 1):
        href = f'/practice-areas/{p["slug"]}/'
        items.append(
            f"""<div class="editorial-item" data-reveal>
  <div>
    <span class="eyebrow">0{idx} / {e(p["eyebrow"])}</span>
    <a class="index-link" href="{e(href)}">{e(p["title"])}</a>
  </div>
  <div>
    <p>{e(p["lead"])}</p>
    <p><strong>Typical adversary:</strong> {e(p["adversary"])} · <strong>Critical early proof:</strong> {e(p["key_proof"])}</p>
    <a class="text-link" href="{e(href)}">Review {e(p["title"])} criteria <span aria-hidden="true">-&gt;</span></a>
  </div>
</div>"""
        )

    body = f"""    {inner_hero(
        eyebrow="California Civil Litigation Docket",
        title="Focused representation built for high-stakes institutional disputes.",
        lead="Every practice lane at The Berhe Law Firm, APC is structured around the same core discipline: lock down perishable proof early, analyze statutory and policy architecture honestly, and prepare accepted cases for serious litigation.",
        plate="hero-chamber",
        ambient_video=True,
        hero_modifier="hero--practice-hub hero--case-art",
    )}
    <section class="section">
      <div class="section-inner">
        <span class="eyebrow">Core Practice Lanes</span>
        <h2>Select the California matter that matches your situation.</h2>
        <p class="section-intro">If your facts cross multiple categories, such as a commercial delivery crash involving a public roadway or a workplace injury followed by retaliation, describe the event plainly during your <a href="/free-case-review/">free case review</a>.</p>
        <div class="editorial-list" data-reveal-group>
          {"".join(items)}
        </div>
        {cta_band(
            "Also screening commercial vehicle crashes and California living trusts.",
            "Explore our dedicated commercial truck, fleet, and rideshare crash resource or request our California Living Trust Starter Guide.",
            primary_label="Commercial Truck & Rideshare Page",
            primary_href="/landing/truck-fleet-rideshare-accident-california/",
        )}
      </div>
    </section>"""

    return page_shell(
        route="/practice-areas/",
        title=f"California Litigation & Injury Practice Areas | {FIRM_NAME}",
        description="Explore California personal injury, catastrophic trauma, workplace retaliation, civil rights, insurance bad faith, lemon law, and civil litigation representation.",
        body=body,
        css_href=css_href,
        js_href=js_href,
        crumbs=crumbs,
        active_nav="practices",
    )


def build_practice_page(p: dict, css_href: str, js_href: str) -> str:
    route = f'/practice-areas/{p["slug"]}/'
    crumbs = [("Home", "/"), ("Practice Areas", "/practice-areas/"), (p["title"], None)]
    intake_href = f'/free-case-review/?matter={p["slug"]}#general-review'

    stakes_lis = "".join(
        f"<li><strong>{e(head)}</strong>{detail}</li>" for head, detail in p["stakes"]
    )
    fit_lis = "".join(f"<li>{e(item)}</li>" for item in p["fit"])
    ev_lis = "".join(f"<li>{e(item)}</li>" for item in p["evidence"])
    eval_lis = "".join(
        f"<li><strong>Evaluation Factor 0{idx}</strong><p>{e(item)}</p></li>"
        for idx, item in enumerate(p["evaluate"], 1)
    )

    body = f"""    {inner_hero(
        eyebrow=p["eyebrow"],
        title=p["title"],
        lead=p["lead"],
        primary_label="Screen this matter online",
        primary_href=intake_href,
        plate=p["plate"],
    )}
    <section class="section">
      <div class="section-inner split">
        <div>
          <span class="eyebrow">Why Early Action Matters</span>
          <h2>What is at stake in the opening weeks of a {e(p["title"].lower())} claim.</h2>
          <p class="section-intro">Institutional defendants, insurers, and public agencies rely on claimants waiting until key records vanish or procedural windows narrow. Early screening by {FIRM_NAME} establishes what physical, digital, medical, and contractual records must be preserved before the opposing side frames the dispute.</p>
          <ul class="stakes-list" data-reveal>
            {stakes_lis}
          </ul>
          <div class="checklist" data-reveal>
            <h3>Matters we regularly screen in this lane</h3>
            <ul class="checklist-items">{fit_lis}</ul>
          </div>
          {cta_band(
              "Have an active deadline, summons, or adjuster pressing for a response?",
              "Do not guess at statutory notice windows or sign broad release language before independent legal screening. Call 909-609-6685 or send a conflict-safe summary now.",
              primary_label="Start Free Case Review",
              primary_href=intake_href,
          )}
        </div>
        <aside class="expect-block">
          <div class="reference-panel" data-reveal>
            <span class="eyebrow">Preservation Checklist</span>
            <h3>Records that build immediate leverage</h3>
            <ul class="checklist-items">{ev_lis}</ul>
            <p class="checklist-note">Do not delay calling if you only have partial records. Early screening focuses first on what could be lost.</p>
          </div>
          <div class="reference-panel" data-reveal>
            <span class="eyebrow">How Counsel Evaluates Fit</span>
            <h3>Four questions we test during review</h3>
            <ol class="expect-list">{eval_lis}</ol>
          </div>
          {related_links_block("Related California Guides", p["related"])}
        </aside>
      </div>
    </section>
    <section class="section paper">
      <div class="section-inner">
        {faq_block(f"Common questions on {p['title'].lower()}", "General California legal context to help you prepare for an initial case review. Nothing below calculates a personal deadline or forms an attorney-client relationship.", p["faqs"])}
      </div>
    </section>"""

    return page_shell(
        route=route,
        title=p["meta_title"],
        description=p["meta_description"],
        body=body,
        css_href=css_href,
        js_href=js_href,
        crumbs=crumbs,
        faqs=p["faqs"],
        service_name=p["title"],
        active_nav="practices",
    )


def build_attorney_page(css_href: str, js_href: str) -> str:
    route = "/attorney-tam-berhe/"
    crumbs = [("Home", "/"), ("Attorney Tamerat S. Berhe", None)]
    body = f"""    {inner_hero(
        eyebrow="Founder & Principal Attorney",
        title="Tamerat S. Berhe",
        lead="California civil litigation and personal-injury counsel committed to disciplined fact investigation, candid client guidance, and trial-ready advocacy against institutional adversaries.",
        plate="hero-chamber",
    )}
    <section class="section">
      <div class="section-inner split">
        <div class="prose" data-reveal>
          <span class="eyebrow">Counsel Philosophy</span>
          <h2>Preparation that earns respect across the litigation table.</h2>
          <p>Tamerat S. Berhe ("Tam Berhe") founded {FIRM_NAME} on a straightforward conviction: individuals and families confronting insurance carriers, corporate employers, fleet operators, or public agencies deserve the same caliber of analytical rigor and file discipline that large institutions buy by the hour.</p>
          <p>Too many injured or wronged Californians experience one of two extremes when searching for counsel: high-volume advertising operations where clients rarely speak with an attorney, or cautious firms unwilling to explain honestly how liability, damages, and procedural defenses actually work. At {FIRM_NAME}, screening and case architecture start with clear facts, preserved objective proof, and candid legal analysis.</p>
          <h2>How we select and build California cases</h2>
          <p>Every accepted matter is organized around verifiable chronology, admissible physical and electronic evidence, and realistic economic modeling. Whether evaluating a commercial highway collision, a workplace retaliation termination, an unreasonable insurance denial, or a family living trust, our office focuses on clarity over noise.</p>
          <p>When a prospective claim fits our practice and calendar, representation terms are set out transparently in a signed written agreement. When another specialist or forum makes better sense for your situation, we aim to tell you directly so you never lose precious time.</p>
          {cta_band(
              "Speak with our office or request a conflict-safe review.",
              "Call 909-609-6685 or share a concise summary of your California matter online.",
          )}
        </div>
        <aside>
          <div class="portrait" data-reveal>
            <img src="/images/tam-berhe.jpg" alt="Attorney Tamerat S. Berhe" width="200" height="200" decoding="async">
          </div>
          <div class="reference-panel" data-reveal>
            <span class="eyebrow">Bar Admission &amp; Office</span>
            <h3>Verified California Credentials</h3>
            <ul class="checklist-items">
              <li><strong>Attorney:</strong> Tamerat S. Berhe</li>
              <li><strong>Jurisdiction:</strong> State Bar of California #298992</li>
              <li><strong>Firm:</strong> {FIRM_NAME}</li>
              <li><strong>Principal Office:</strong> {FIRM_ADDRESS_TEXT}</li>
              <li><strong>Direct Phone:</strong> <a href="{PHONE_HREF}">{PHONE_DISPLAY}</a></li>
            </ul>
          </div>
          {related_links_block(
              "Explore Next",
              [
                  ("Our 5-stage case evaluation process", "/case-review-process/"),
                  ("All California practice areas", "/practice-areas/"),
                  ("Attorney referrals and co-counsel", "/referrals-co-counsel/"),
                  ("Start your free case review", "/free-case-review/"),
              ],
          )}
        </aside>
      </div>
    </section>"""

    return page_shell(
        route=route,
        title=f"Attorney Tamerat S. Berhe | Trial Counsel | {FIRM_NAME}",
        description="Meet Attorney Tamerat S. Berhe (California State Bar #298992), founder of The Berhe Law Firm, APC in Ontario, California, handling injury and civil litigation statewide.",
        body=body,
        css_href=css_href,
        js_href=js_href,
        crumbs=crumbs,
        active_nav="attorney",
    )


def build_process_page(css_href: str, js_href: str) -> str:
    route = "/case-review-process/"
    crumbs = [("Home", "/"), ("Case Review Process", None)]
    steps_html = "".join(
        f"""<li class="case-step" data-timeline-step data-step="{idx}">
  <span class="case-step-dot" aria-hidden="true"></span>
  <span class="case-step-index">{e(stage_lbl)}</span>
  <h3>{e(heading)}</h3>
  <p>{e(desc)}</p>
  <p class="case-step-bring">{e(bring)}</p>
</li>"""
        for idx, (stage_lbl, heading, desc, bring) in enumerate(CASE_EVALUATION_STEPS, 1)
    )
    process_faqs = [
        (
            "Why do you check conflicts before asking for detailed documents?",
            "California ethical rules protect both current clients and prospective callers. Confirming full legal names of every opposing person, business, insurer, or agency first ensures we have no conflict of interest before reviewing sensitive records.",
        ),
        (
            "What happens if The Berhe Law Firm, APC declines my request?",
            "Declining a matter reflects our current caseload, subject-matter focus, or procedural timing, not necessarily whether another lawyer might view the claim differently. Because legal deadlines keep running, you should promptly consult other California counsel if we decline.",
        ),
        (
            "When does an attorney-client relationship actually begin?",
            "Only when conflict screening is complete, our firm offers representation, and both you and The Berhe Law Firm, APC sign a written representation agreement defining the scope of work.",
        ),
    ]
    body = f"""    {inner_hero(
        eyebrow="Transparent Evaluation Protocol",
        title="How we evaluate a potential California case from first call to written decision.",
        lead="No mystery intake scripts and no false promises. See the exact five-stage framework we use to test urgency, perishable proof, liability, and economic fit.",
        plate="plate-policy-bad-faith",
        ambient_video=True,
    )}
    <section class="section case-review-timeline" data-timeline>
      <div class="section-inner split">
        <div>
          <span class="eyebrow">Step-by-Step Sequence</span>
          <h2>Five disciplined stages that protect your time and your record.</h2>
          <div class="case-track">
            <div class="case-track-rail" aria-hidden="true"><span class="case-track-fill"></span></div>
            <ol class="case-steps">{steps_html}</ol>
          </div>
        </div>
        <aside>
          <div class="reference-panel" data-reveal>
            <span class="eyebrow">Before You Submit</span>
            <h3>Three rules that keep screening clean</h3>
            <ul class="checklist-items">
              <li>Share dates, California county or city, and full party names first</li>
              <li>Flag any court summons, public-entity involvement, or written deadline immediately</li>
              <li>Hold privileged memos or confidential employer files until requested</li>
            </ul>
          </div>
          {related_links_block(
              "Helpful Preparation Guides",
              [
                  ("How to prepare for a California case review", "/resources/prepare-for-case-review/"),
                  ("California legal deadlines & early review", "/resources/deadlines-and-early-review/"),
                  ("Start your free case review now", "/free-case-review/"),
              ],
          )}
        </aside>
      </div>
    </section>
    <section class="section paper">
      <div class="section-inner">
        {faq_block("Questions about our screening process", "Plain boundaries so you always know where your inquiry stands.", process_faqs)}
      </div>
    </section>"""

    return page_shell(
        route=route,
        title=f"5-Stage California Legal Case Review Process | {FIRM_NAME}",
        description="See how The Berhe Law Firm, APC screens California injury, workplace, civil-rights, and insurance claims across conflict checks, evidence holds, and written agreements.",
        body=body,
        css_href=css_href,
        js_href=js_href,
        crumbs=crumbs,
        faqs=process_faqs,
        active_nav="process",
    )


def build_free_case_review_page(css_href: str, js_href: str, intake_js_href: str) -> str:
    route = "/free-case-review/"
    crumbs = [("Home", "/"), ("Free Case Review", None)]
    matter_options = [
        "Personal injury or wrongful death",
        "Catastrophic injury",
        "Truck, fleet, delivery, or rideshare collision",
        "Employment or workplace claim",
        "Civil rights or government accountability",
        "Consumer protection or lemon law",
        "Insurance bad faith",
        "Living trust planning",
        "Select civil litigation",
        "Attorney referral or co-counsel inquiry",
    ]
    opts_html = '<option value="">Select the closest California category</option>' + "".join(
        f'<option value="{e(opt)}">{e(opt)}</option>' for opt in matter_options
    )
    extra = f"""  <div class="field-grid">
    <div class="field">
      <label for="general-matter">Matter category</label>
      <select id="general-matter" name="caseType" required aria-required="true">{opts_html}</select>
    </div>
    <div class="field">
      <label for="general-contact">Preferred follow-up method</label>
      <select id="general-contact" name="preferred_contact" required aria-required="true">
        <option value="">Choose preferred contact</option>
        <option value="Phone call">Phone call</option>
        <option value="Email">Email</option>
        <option value="Either phone or email">Either phone or email</option>
      </select>
    </div>
  </div>
  <div class="field-grid">
    <div class="field">
      <label for="general-county">California county or city of incident</label>
      <input id="general-county" type="text" name="county" autocomplete="address-level2" required aria-required="true">
    </div>
    <div class="field">
      <label for="general-deadline">Known court, claim, or release deadline (optional)</label>
      <input id="general-deadline" type="text" name="knownDeadline">
    </div>
  </div>"""

    body = f"""    {inner_hero(
        eyebrow="Free Preliminary Screening",
        title="Start your conflict-safe California case review.",
        lead="Whether you are dealing with a serious injury crash, wrongful termination, stonewalled insurance claim, or public-entity incident, share the core non-confidential facts below or call 909-609-6685 directly.",
        primary_label="Jump to intake form",
        primary_href="/free-case-review/#general-review",
        plate="hero-chamber",
        ambient_video=True,
    )}
    <section class="section">
      <div class="section-inner intake-wrap">
        <div>
          <span class="eyebrow">Direct Telephone Triage</span>
          <h2>When calling {PHONE_DISPLAY} beats typing a form.</h2>
          <p class="section-intro">Call immediately if you were served with court papers, a vehicle is scheduled for tow-yard release, a public agency was involved, or an insurer or employer set an expiring signature date.</p>
          <ul class="stakes-list" data-reveal>
            <li><strong>Conflict check comes first.</strong> List full legal names of opposing drivers, companies, employers, or agencies so we can screen conflicts cleanly.</li>
            <li><strong>Keep initial summaries non-privileged.</strong> Do not paste confidential strategy files or restricted employer databases into an initial screening request.</li>
            <li><strong>Clear engagement rule.</strong> Submitting this form does not pause any statute of limitations and does not establish representation without a signed written agreement.</li>
          </ul>
          {related_links_block(
              "Preparation Checklists",
              [
                  ("How to prepare for a case review", "/resources/prepare-for-case-review/"),
                  ("First steps after a serious collision", "/resources/after-a-collision-first-steps/"),
                  ("California deadlines & early review", "/resources/deadlines-and-early-review/"),
              ],
          )}
        </div>
        {intake_form(form_id="general-review", route=route, matter_type="General civil matter", extra_fields=extra)}
      </div>
    </section>"""

    return page_shell(
        route=route,
        title=f"Free California Case Review | {FIRM_NAME}",
        description="Request a free California case review with The Berhe Law Firm, APC or call 909-609-6685 for personal injury, workplace, civil-rights, insurance, or living trust matters.",
        body=body,
        css_href=css_href,
        js_href=js_href,
        intake_js_href=intake_js_href,
        crumbs=crumbs,
        active_nav="review",
    )


def build_truck_landing(css_href: str, js_href: str, intake_js_href: str) -> str:
    route = "/landing/truck-fleet-rideshare-accident-california/"
    crumbs = [("Home", "/"), ("Practice Areas", "/practice-areas/"), ("Commercial Truck, Fleet & Rideshare Collisions", None)]
    extra = """  <div class="field-grid">
    <div class="field">
      <label for="truck-contact">Preferred follow-up method</label>
      <select id="truck-contact" name="preferred_contact" required aria-required="true">
        <option value="">Choose preferred contact</option>
        <option value="Phone call">Phone call</option>
        <option value="Email">Email</option>
      </select>
    </div>
    <div class="field">
      <label for="truck-county">California highway, city, or county</label>
      <input id="truck-county" type="text" name="county" required aria-required="true">
    </div>
  </div>"""
    truck_faqs = [
        (
            "Why are commercial truck and corporate delivery crashes far more urgent than ordinary car accidents?",
            "Motor carriers, logistics contractors, and commercial insurers deploy rapid-response defense teams immediately while onboard ELD hours-of-service data, dashcam loops, and dispatch logs sit on retention schedules that can overwrite within days or weeks.",
        ),
        (
            "How does Uber, Lyft, or delivery-platform insurance apply in California?",
            "Available commercial policy tiers depend on the driver's exact digital app phase, offline, logged in awaiting a request, en route, or carrying a passenger or commercial load. Preserving platform trip logs establishes which coverage layer governs.",
        ),
        (
            "Should I let the insurer move or scrap my totaled car right away?",
            "Before authorizing salvage disposal in a high-severity commercial crash, record the tow yard details and speak with counsel so physical crush geometry and Event Data Recorder crash data are not lost forever.",
        ),
    ]
    body = f"""    {inner_hero(
        eyebrow="Commercial Carrier & Platform Crashes",
        title="Semi-truck, corporate fleet, delivery van, and rideshare collision representation.",
        lead="Corporate fleets and commercial insurers start protecting their exposure before the tow truck clears the freeway. We move fast to identify motor-carrier layers, preserve electronic telematics, and protect injured Californians.",
        primary_label="Screen commercial crash below",
        primary_href=f"{route}#truck-review",
        plate="plate-injury-architecture",
        ambient_video=True,
    )}
    <section class="section">
      <div class="section-inner split">
        <div>
          <span class="eyebrow">Electronic &amp; Corporate Proof</span>
          <h2>The decisive evidence in a commercial crash rarely appears in a two-page police summary.</h2>
          <p class="section-intro">Proving corporate responsibility requires looking past the individual driver's bumper to the dispatch, telematics, maintenance, and insurance structure behind the vehicle.</p>
          <ul class="stakes-list" data-reveal>
            <li><strong>USDOT, MC, and separate tractor-trailer ownership.</strong> Commercial cabs and trailers are routinely owned, leased, loaded, and insured by different entities that all belong in the coverage map.</li>
            <li><strong>ELD logs, ECM crash downloads, and inward/outward fleet cameras.</strong> Electronic speed, braking, fatigue, and camera data must be targeted with formal preservation demands before routine overwriting.</li>
            <li><strong>Last-mile contractor and rideshare tier disputes.</strong> Branded delivery vans and app-dispatched drivers involve contractual control and statutory California insurance tiers that adjusters rarely volunteer.</li>
          </ul>
          <p>Review our step-by-step <a href="/resources/commercial-vehicle-evidence-checklist/">commercial vehicle evidence checklist</a> and <a href="/resources/after-a-collision-first-steps/">post-collision first steps guide</a>.</p>
        </div>
        <aside>
          <div class="reference-panel" data-reveal>
            <span class="eyebrow">Capture Immediately</span>
            <h3>High-priority crash details</h3>
            <ul class="checklist-items">
              <li>Cab door company name, USDOT, MC, and CA numbers</li>
              <li>Separate tractor and trailer license plate photos</li>
              <li>Rideshare or delivery app trip screen and timestamp</li>
              <li>CHP area office or police incident report number</li>
              <li>Tow yard name, address, and storage lot contact</li>
              <li>Emergency room and trauma imaging summaries</li>
            </ul>
          </div>
        </aside>
      </div>
    </section>
    <section class="section paper">
      <div class="section-inner">
        {faq_block("Commercial & rideshare collision FAQs", "Key distinctions that separate commercial fleet litigation from standard personal auto claims.", truck_faqs)}
      </div>
    </section>
    <section class="section deep" aria-labelledby="truck-form-heading">
      <div class="section-inner intake-wrap">
        <div>
          <span class="eyebrow">Commercial Crash Screening</span>
          <h2 id="truck-form-heading">Request an immediate California commercial collision review.</h2>
          <p class="section-intro">Call <a href="{PHONE_HREF}">{PHONE_DISPLAY}</a> if a damaged vehicle is about to be released from a tow lot, or submit non-confidential crash details here.</p>
        </div>
        {intake_form(form_id="truck-review", route=route, matter_type="Truck, fleet, delivery, or rideshare collision", extra_fields=extra)}
      </div>
    </section>"""

    return page_shell(
        route=route,
        title=f"Truck, Fleet & Rideshare Crash Lawyer | {FIRM_NAME}",
        description="California representation for semi-truck, commercial fleet, delivery van, and Uber or Lyft collisions focused on preserving ELD telematics and layered coverage.",
        body=body,
        css_href=css_href,
        js_href=js_href,
        intake_js_href=intake_js_href,
        crumbs=crumbs,
        faqs=truck_faqs,
        service_name="Commercial Truck, Fleet, and Rideshare Accident Representation",
        active_nav="practices",
    )


def _parse_utc(ts: str) -> datetime | None:
    if not isinstance(ts, str) or not ts.strip():
        return None
    try:
        dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
    except ValueError:
        return None
    if dt.tzinfo is None:
        return None
    return dt.astimezone(timezone.utc)


def _utc_date_label(dt: datetime) -> str:
    return f"{dt.strftime('%B')} {dt.day}, {dt.year}"


def _asset_hrefs() -> tuple[str, str, str]:
    css_bytes = (ROOT / "src/assets/site.css").read_bytes()
    js_bytes = (ROOT / "src/assets/site.js").read_bytes()
    intake_bytes = (ROOT / "src/assets/intake.js").read_bytes()
    return (
        f"/assets/css/site.{asset_digest(css_bytes)}.css",
        f"/assets/js/site.{asset_digest(js_bytes)}.js",
        f"/assets/js/intake.{asset_digest(intake_bytes)}.js",
    )


def homepage() -> str:
    css_href, js_href, intake_js_href = _asset_hrefs()
    return build_home(css_href, js_href, intake_js_href)


def _garden_feed(feed_path: Path | None = None, build_date: str = BUILD_DATE):
    target = feed_path or GARDEN_FEED_PATH
    snapshot = _parse_utc(f"{build_date}T12:00:00Z")
    if not target.is_file():
        return None, None, snapshot, "unavailable"
    try:
        data = json.loads(target.read_text(encoding="utf-8"))
    except Exception:
        return None, None, snapshot, "malformed"
    if not isinstance(data, dict) or not isinstance(data.get("updates"), list) or not data["updates"] or not isinstance(data.get("resources"), list) or not data["resources"]:
        return None, None, snapshot, "malformed"
    verified = _parse_utc(data.get("lastVerifiedUtc", ""))
    if verified is None:
        return None, None, snapshot, "malformed"
    for item in data["updates"]:
        if not isinstance(item, dict) or _parse_utc(item.get("timeUtc", "")) is None:
            return None, None, snapshot, "malformed"
        if not all(item.get(k) for k in ("title", "summary", "sourceLabel", "sourceUrl")):
            return None, None, snapshot, "malformed"
    for res in data["resources"]:
        if not isinstance(res, dict) or not all(res.get(k) for k in ("title", "description", "url")):
            return None, None, snapshot, "malformed"
    return data, verified, snapshot, None


def garden(
    css_href: str | None = None,
    js_href: str | None = None,
    intake_js_href: str | None = None,
    *,
    feed_path: Path | None = None,
    build_date: str = BUILD_DATE,
) -> str:
    if css_href is None or js_href is None or intake_js_href is None:
        css_href, js_href, intake_js_href = _asset_hrefs()
    route = "/landing/garden-grove-chemical-leak/"
    crumbs = [("Home", "/"), ("Public Incident Resources", "/resources/"), ("Garden Grove Chemical Incident", None)]
    data, verified, snapshot, error = _garden_feed(feed_path=feed_path, build_date=build_date)

    if error == "malformed":
        status_html = '<p class="notice feed-status--stale" id="updates-status" data-feed-state="malformed" role="alert">The stored update feed is malformed and cannot be verified. Use the cited official City and County sources below for current instructions.</p>'
        updates_items = ""
        resources_cards = ""
    elif error == "unavailable" or data is None or verified is None or snapshot is None:
        status_html = '<p class="notice feed-status--stale" id="updates-status" data-feed-state="unavailable" role="alert">The local update feed is unavailable. Use the cited official City and County sources below for current instructions.</p>'
        updates_items = ""
        resources_cards = ""
    else:
        verified_label = _utc_date_label(verified)
        stale = (snapshot - verified).total_seconds() > GARDEN_FEED_STALE_DAYS * 86400
        if stale:
            status_html = f'<p class="notice feed-status--stale" id="updates-status" data-feed-state="stale" role="alert">Update feed is stale. Last verified {e(verified_label)}. Follow the official City and County sources below for current instructions.</p>'
        else:
            status_html = f'<p class="notice" id="updates-status" data-feed-state="fresh" role="status">Update feed last verified {e(verified_label)}. Official emergency sources remain primary.</p>'
        u_rows = []
        for item in data["updates"]:
            dt = _parse_utc(item["timeUtc"])
            dt_label = _utc_date_label(dt) if dt else item["timeUtc"]
            u_rows.append(
                f'<li><time datetime="{e(item["timeUtc"])}">{e(dt_label)}</time>'
                f'<h3>{e(item["title"])}</h3><p>{e(item["summary"])}</p>'
                f'<a href="{e(item["sourceUrl"])}" target="_blank" rel="noopener noreferrer">Source: {e(item["sourceLabel"])}</a></li>'
            )
        updates_items = "".join(u_rows)
        r_cards = []
        for res in data["resources"]:
            cta_lbl = res.get("cta") or "Open official resource"
            cat_lbl = res.get("category") or "Public Resource"
            r_cards.append(
                f'<article class="preserve-card"><span class="eyebrow">{e(cat_lbl)}</span><h3>{e(res["title"])}</h3><p>{e(res["description"])}</p>'
                f'<a class="text-link" href="{e(res["url"])}" target="_blank" rel="noopener noreferrer">{e(cta_lbl)} <span aria-hidden="true">-&gt;</span></a></article>'
            )
        resources_cards = "".join(r_cards)

    source_lis = "".join(
        f'<li><a href="{e(url)}" target="_blank" rel="noopener noreferrer">{e(label)}</a></li>'
        for label, url in GARDEN_SOURCES
    )

    extra = """  <div class="field-grid">
    <div class="field">
      <label for="garden-contact">Preferred follow-up method</label>
      <select id="garden-contact" name="preferred_contact" required aria-required="true">
        <option value="">Choose preferred contact</option>
        <option value="Phone call">Phone call</option>
        <option value="Email">Email</option>
      </select>
    </div>
    <div class="field">
      <label for="garden-city">Affected Orange County city or neighborhood</label>
      <input id="garden-city" type="text" name="affected_city" required aria-required="true">
    </div>
  </div>
  <div class="field-grid">
    <div class="field">
      <label for="garden-impact">Primary impact category</label>
      <select id="garden-impact" name="impact_type" required aria-required="true">
        <option value="">Select primary impact</option>
        <option value="Medical symptoms or exposure">Medical symptoms or exposure</option>
        <option value="Evacuation or residential displacement">Evacuation or residential displacement</option>
        <option value="Business interruption or property impact">Business interruption or property impact</option>
      </select>
    </div>
    <div class="field">
      <label for="garden-rep">Are you already represented by an attorney for this incident?</label>
      <select id="garden-rep" name="already_represented" required aria-required="true">
        <option value="">Select representation status</option>
        <option value="No">No</option>
        <option value="Yes">Yes</option>
      </select>
    </div>
  </div>"""

    body = f"""    {inner_hero(
        eyebrow="Orange County Public Resource & Legal Screening",
        title="Garden Grove chemical incident public updates, agency links, and documentation screening.",
        lead="Active health, evacuation, and environmental directives always come from official City of Garden Grove and Orange County agencies first. Below are verified public-source links alongside conflict-safe legal screening for affected residents and businesses.",
        primary_label="Jump to official agency links",
        primary_href=f"{route}#official-sources",
        plate="plate-institutional-accountability",
    )}
    <section class="section">
      <div class="section-inner">
        <span class="eyebrow">Public-Source Chronology</span>
        <h2>Verified public updates and official emergency guidance.</h2>
        {status_html}
        <button class="button button-secondary" id="refresh-updates" type="button" aria-controls="updates-feed">Refresh updates</button>
        <ul class="updates-list" id="updates-feed">
          {updates_items}
        </ul>
      </div>
    </section>
    <section class="section paper" id="official-sources">
      <div class="section-inner">
        <span class="eyebrow">Primary Emergency &amp; Health Channels</span>
        <h2>Official response agencies and cited public reporting.</h2>
        <div class="preserve-grid" id="resource-grid">
          {resources_cards}
        </div>
        <div class="reference-panel">
          <h3>Complete index of cited official and public reporting sources</h3>
          <ul class="source-list">{source_lis}</ul>
        </div>
      </div>
    </section>
    <section class="section deep" aria-labelledby="garden-intake-heading">
      <div class="section-inner intake-wrap">
        <div>
          <span class="eyebrow">Individual Legal Screening</span>
          <h2 id="garden-intake-heading">Request a conflict-safe review of documented exposure or displacement loss.</h2>
          <p class="section-intro">If you are already represented by counsel regarding this incident, always consult your existing attorney rather than submitting a separate inquiry. Unrepresented residents or business owners may call <a href="{PHONE_HREF}">{PHONE_DISPLAY}</a> or use this form.</p>
        </div>
        {intake_form(form_id="garden-review", route=route, matter_type="Environmental or chemical exposure inquiry", extra_fields=extra)}
      </div>
    </section>"""

    return page_shell(
        route=route,
        title=f"Garden Grove Chemical Incident Updates | {FIRM_NAME}",
        description="Cited official Garden Grove and Orange County emergency links, freshness-checked public incident updates, and conflict-safe California legal screening.",
        body=body,
        css_href=css_href,
        js_href=js_href,
        intake_js_href=intake_js_href,
        crumbs=crumbs,
        active_nav="resources",
    )


def build_living_trust_page(css_href: str, js_href: str, intake_js_href: str) -> str:
    route = "/living-trust/"
    crumbs = [("Home", "/"), ("California Living Trust Planning", None)]
    extra = """  <div class="field-grid">
    <div class="field">
      <label for="trust-county">California county of residence</label>
      <input id="trust-county" type="text" name="county" required aria-required="true">
    </div>
    <div class="field">
      <label for="trust-property">Do you own California real estate?</label>
      <select id="trust-property" name="real_property" required aria-required="true">
        <option value="">Select real property status</option>
        <option value="Yes - primary home">Yes - primary home</option>
        <option value="Yes - multiple properties">Yes - multiple properties</option>
        <option value="No real property currently">No real property currently</option>
      </select>
    </div>
  </div>
  <div class="field">
    <label for="trust-timeline">Planning timeline</label>
    <select id="trust-timeline" name="timeline" required aria-required="true">
      <option value="">Choose planning horizon</option>
      <option value="Ready to start within 30 days">Ready to start within 30 days</option>
      <option value="Comparing options over 1 to 3 months">Comparing options over 1 to 3 months</option>
      <option value="Updating an existing California trust">Updating an existing California trust</option>
    </select>
  </div>"""
    trust_faqs = [
        (
            "Why isn't a standalone California will enough to keep my home out of probate court?",
            "In California, a will alone does not bypass Superior Court probate when real estate or titled assets exceed statutory small-estate thresholds. A properly drafted and funded revocable living trust allows successor trustees to administer property privately without routine probate delays.",
        ),
        (
            "What happens if a living trust is signed but the house deed is never transferred into it?",
            "An unfunded trust is one of the costliest estate-planning mistakes. Real property and key accounts must be properly titled or coordinated with your revocable trust so your plan works when your family actually needs it.",
        ),
        (
            "How are California living trust fees handled?",
            "Estate planning is a non-litigation planning engagement rather than a dispute claim. After an initial planning call, scope and flat or structured planning fees are set out plainly in a signed written agreement before drafting begins.",
        ),
    ]
    body = f"""    {inner_hero(
        eyebrow="California Estate & Property Continuity",
        title="Protect your California home and family from preventable probate court delays.",
        lead="For California homeowners and parents, doing nothing defaults your estate into a public, statutory Superior Court probate process. Attorney-guided revocable living trust planning puts successor control, guardianship wishes, and real-property transfers in clear writing.",
        primary_label="Request Living Trust Starter Guide",
        primary_href=f"{route}#trust-guide",
        plate="plate-policy-bad-faith",
    )}
    <section class="section">
      <div class="section-inner split">
        <div>
          <span class="eyebrow">Complete Plan Architecture</span>
          <h2>What a coordinated California revocable living trust package covers.</h2>
          <p class="section-intro">Online form mills hand families generic templates without checking deed history, blended-family friction, or incapacity authority.</p>
          <ul class="stakes-list" data-reveal>
            <li><strong>Revocable Living Trust &amp; Certification of Trust.</strong> Clear lifetime control for you today and private administrative authority for your chosen successor trustee tomorrow.</li>
            <li><strong>Pour-Over Will &amp; Minor Guardianship Nominations.</strong> Safety-net provisions capturing residual assets and naming who should care for minor children.</li>
            <li><strong>Durable Financial Power of Attorney &amp; Advance Health Care Directive.</strong> Protects against court conservatorship if illness or injury temporarily or permanently incapacitates you.</li>
            <li><strong>California Real-Property Funding Coordination.</strong> Attention to grant-deed titling and Preliminary Change of Ownership considerations so the trust actually holds your home.</li>
          </ul>
        </div>
        <aside>
          <div class="reference-panel" data-reveal>
            <span class="eyebrow">Who Benefits Most</span>
            <h3>Common planning triggers</h3>
            <ul class="checklist-items">
              <li>Owning a primary residence or rental property anywhere in California</li>
              <li>Welcoming children or naming trusted guardians and distribution ages</li>
              <li>Blended families balancing spouse protection with children's inheritance</li>
              <li>Replacing an outdated trust drafted before marriage, divorce, or a move to California</li>
            </ul>
          </div>
          {related_links_block(
              "Firm Information",
              [
                  ("Meet Attorney Tamerat S. Berhe", "/attorney-tam-berhe/"),
                  ("How our screening & engagement process works", "/case-review-process/"),
                  ("Prepare core records for an initial review", "/resources/prepare-for-case-review/"),
              ],
          )}
        </aside>
      </div>
    </section>
    <section class="section paper">
      <div class="section-inner">
        {faq_block("California Living Trust FAQs", "Plain-English answers on probate avoidance, deed funding, and attorney-led planning.", trust_faqs)}
      </div>
    </section>
    <section class="section deep" aria-labelledby="trust-form-heading">
      <div class="section-inner intake-wrap">
        <div>
          <span class="eyebrow">Starter Guide &amp; Planning Call</span>
          <h2 id="trust-form-heading">Request our California Living Trust Starter Guide or a planning review.</h2>
          <p class="section-intro">Call <a href="{PHONE_HREF}">{PHONE_DISPLAY}</a> or complete the brief planning profile so we can follow up with next steps.</p>
        </div>
        {intake_form(
            form_id="trust-guide",
            route=route,
            matter_type="Living trust planning",
            submit_label="Request Starter Guide & planning call",
            summary_label="Brief overview of your family goals or existing estate documents (non-confidential)",
            extra_fields=extra,
        )}
      </div>
    </section>"""

    return page_shell(
        route=route,
        title=f"California Living Trust Attorney | {FIRM_NAME}",
        description="Attorney-led California revocable living trust, pour-over will, power of attorney, and deed-funding planning to keep your home and family out of probate court.",
        body=body,
        css_href=css_href,
        js_href=js_href,
        intake_js_href=intake_js_href,
        crumbs=crumbs,
        faqs=trust_faqs,
        service_name="California Revocable Living Trust and Estate Planning",
    )


def build_referrals_page(css_href: str, js_href: str, intake_js_href: str) -> str:
    route = "/referrals-co-counsel/"
    crumbs = [("Home", "/"), ("Attorney Referrals & Co-Counsel", None)]
    extra = """  <div class="field-grid">
    <div class="field">
      <label for="ref-jurisdiction">Court venue or California county</label>
      <input id="ref-jurisdiction" type="text" name="jurisdiction" required aria-required="true">
    </div>
    <div class="field">
      <label for="ref-stage">Current procedural posture</label>
      <select id="ref-stage" name="matter_stage" required aria-required="true">
        <option value="">Select matter posture</option>
        <option value="Pre-suit investigation or demand">Pre-suit investigation or demand</option>
        <option value="Suit filed - discovery active">Suit filed - discovery active</option>
        <option value="Law and motion / summary judgment / trial">Law and motion / summary judgment / trial</option>
      </select>
    </div>
  </div>
  <div class="field-grid">
    <div class="field">
      <label for="ref-role">Proposed firm role</label>
      <select id="ref-role" name="potential_role" required aria-required="true">
        <option value="">Select proposed structure</option>
        <option value="Full outbound referral">Full outbound referral</option>
        <option value="California co-counsel / trial association">California co-counsel / trial association</option>
        <option value="Local Southern California counsel">Local Southern California counsel</option>
      </select>
    </div>
    <div class="field">
      <label for="ref-conflicts">Full names of all parties for conflict check</label>
      <textarea id="ref-conflicts" name="conflict_parties" required aria-required="true"></textarea>
    </div>
  </div>"""

    body = f"""    {inner_hero(
        eyebrow="Attorney-to-Attorney Partnerships",
        title="Disciplined California litigation referrals and co-counsel associations.",
        lead="We partner with out-of-state firms, transactional practices, and busy California practitioners seeking responsive trial-minded counsel for serious injury, workplace, civil-rights, coverage, and select civil disputes.",
        primary_label="Submit conflict-check inquiry",
        primary_href=f"{route}#attorney-referral",
        plate="hero-chamber",
    )}
    <section class="section">
      <div class="section-inner split">
        <div>
          <span class="eyebrow">Rule 1.5.1 Transparency</span>
          <h2>Clean conflict clearance, clear division of work, and client-approved agreements.</h2>
          <p class="section-intro">Referring a valued client requires confidence that the receiving firm will protect communication standards, statutory deadlines, and ethical compliance.</p>
          <ul class="stakes-list" data-reveal>
            <li><strong>California Rule of Professional Conduct 1.5.1 compliance.</strong> Any fee division between unaffiliated firms is documented in writing between counsel and consented to in writing by the client after full disclosure.</li>
            <li><strong>Conflict-safe screening first.</strong> Share only party names, venue, statutory deadlines, and non-privileged posture until conflicts are cleared by both offices.</li>
            <li><strong>Southern California presence with statewide reach.</strong> Based in Ontario near Inland Empire, Los Angeles, and Orange County courts, handling qualifying matters throughout California.</li>
          </ul>
        </div>
        <aside>
          <div class="reference-panel" data-reveal>
            <span class="eyebrow">Priority Referral Lanes</span>
            <h3>Where co-counsel call us</h3>
            <ul class="checklist-items">
              <li>High-severity highway, commercial truck, and wrongful death claims</li>
              <li>FEHA workplace discrimination, leave interference, and whistleblower retaliation</li>
              <li>First-party California insurance bad faith and excess exposure</li>
              <li>Select civil rights and commercial breach-of-contract litigation</li>
            </ul>
          </div>
          {related_links_block(
              "Firm Credentials",
              [
                  ("Attorney Tamerat S. Berhe profile", "/attorney-tam-berhe/"),
                  ("Review all seven practice areas", "/practice-areas/"),
                  ("5-stage evaluation methodology", "/case-review-process/"),
              ],
          )}
        </aside>
      </div>
    </section>
    <section class="section deep" aria-labelledby="ref-form-heading">
      <div class="section-inner intake-wrap">
        <div>
          <span class="eyebrow">Counsel Conflict Check</span>
          <h2 id="ref-form-heading">Initiate a conflict-safe referral or co-counsel discussion.</h2>
          <p class="section-intro">Call Attorney Tam Berhe's office at <a href="{PHONE_HREF}">{PHONE_DISPLAY}</a> or transmit party names and posture below. Do not include privileged work product prior to conflict clearance.</p>
        </div>
        {intake_form(
            form_id="attorney-referral",
            route=route,
            matter_type="Attorney referral or co-counsel inquiry",
            submit_label="Submit counsel conflict check",
            summary_label="Non-privileged overview of claim type, damages posture, and upcoming court dates",
            extra_fields=extra,
        )}
      </div>
    </section>"""

    return page_shell(
        route=route,
        title=f"California Attorney Referrals & Co-Counsel | {FIRM_NAME}",
        description="Refer a California personal injury, workplace, civil-rights, insurance bad faith, or civil litigation matter to The Berhe Law Firm, APC under Rule 1.5.1.",
        body=body,
        css_href=css_href,
        js_href=js_href,
        intake_js_href=intake_js_href,
        crumbs=crumbs,
        active_nav="referrals",
    )


def build_resources_hub(css_href: str, js_href: str) -> str:
    route = "/resources/"
    crumbs = [("Home", "/"), ("Resources", None)]
    items = []
    for idx, g in enumerate(RESOURCE_GUIDES, 1):
        href = f'/resources/{g["slug"]}/'
        items.append(
            f"""<div class="editorial-item" data-reveal>
  <div>
    <span class="eyebrow">Guide 0{idx} · {e(g["eyebrow"])}</span>
    <a class="index-link" href="{e(href)}">{e(g["card_title"])}</a>
  </div>
  <div>
    <p>{e(g["lead"])}</p>
    <a class="text-link" href="{e(href)}">Read complete guide &amp; checklist <span aria-hidden="true">-&gt;</span></a>
  </div>
</div>"""
        )

    body = f"""    {inner_hero(
        eyebrow="California Client Playbooks",
        title="Practical checklists to protect your evidence before the defense shapes the record.",
        lead="Written in plain English for Californians navigating the critical hours and weeks after a crash, workplace dispute, or claim denial. Educational information only, never a personal deadline calculator.",
        plate="plate-injury-architecture",
    )}
    <section class="section">
      <div class="section-inner">
        <span class="eyebrow">Six Practical Guides</span>
        <h2>Choose the checklist that matches where you stand right now.</h2>
        <div class="editorial-list" data-reveal-group>
          {"".join(items)}
        </div>
        {cta_band(
            "Looking for Garden Grove chemical spill public-source updates?",
            "Visit our dedicated Orange County public agency index and freshness-verified incident resource.",
            primary_label="Garden Grove Resource Page",
            primary_href="/landing/garden-grove-chemical-leak/",
        )}
      </div>
    </section>"""

    return page_shell(
        route=route,
        title=f"California Legal & Evidence Guides | {FIRM_NAME}",
        description="Plain-English California checklists covering post-crash steps, commercial truck evidence, adjuster calls, workplace documentation, and legal timing.",
        body=body,
        css_href=css_href,
        js_href=js_href,
        crumbs=crumbs,
        active_nav="resources",
    )


def build_resource_guide(g: dict, css_href: str, js_href: str) -> str:
    route = f'/resources/{g["slug"]}/'
    crumbs = [("Home", "/"), ("Resources", "/resources/"), (g["card_title"], None)]

    toc_lis = "".join(
        f'<li><a href="#{e(sec["id"])}">{e(sec["heading"])}</a></li>' for sec in g["sections"]
    )
    sec_blocks = []
    for sec in g["sections"]:
        paras = "".join(f"<p>{p_txt}</p>" for p_txt in sec["paragraphs"])
        sec_blocks.append(
            f'<section class="guide-section" id="{e(sec["id"])}" data-reveal><h2>{e(sec["heading"])}</h2>{paras}</section>'
        )

    chk_blocks = []
    for chk in g["checklists"]:
        lis = "".join(f"<li>{e(it)}</li>" for it in chk["items"])
        chk_blocks.append(
            f'<div class="reference-panel checklist" data-reveal><h3>{e(chk["title"])}</h3><ul class="checklist-items">{lis}</ul></div>'
        )

    exp_lis = "".join(
        f"<li><strong>{e(h)}</strong><p>{e(d)}</p></li>" for h, d in g["expect"]
    )

    body = f"""    {inner_hero(
        eyebrow=g["eyebrow"],
        title=g["title"],
        lead=g["lead"],
        plate="plate-policy-bad-faith",
    )}
    <section class="section">
      <div class="section-inner guide-layout">
        <aside class="guide-aside">
          <nav class="guide-toc" aria-label="On this page">
            <span class="eyebrow">In This Guide</span>
            <ol>{toc_lis}</ol>
          </nav>
          <div class="guide-aside-cta">
            <span class="eyebrow">Need Case-Specific Eyes?</span>
            <p>General guides cannot calculate your statutory deadline. Speak with our office or start a free screening.</p>
            <a class="button-call" href="{PHONE_HREF}"><span>Call now</span><strong>{PHONE_DISPLAY}</strong></a>
            <a class="button button-secondary" href="/free-case-review/">Free Case Review</a>
          </div>
        </aside>
        <div class="guide-body">
          <div class="notice">
            <strong>Educational guide notice:</strong> Published by {FIRM_NAME} as general California educational information. This guide is not legal advice, does not calculate a deadline for any specific claim, and does not create an attorney-client relationship.
          </div>
          {"".join(sec_blocks)}
          {"".join(chk_blocks)}
          <div class="reference-panel" data-reveal>
            <span class="eyebrow">If You Request Screening</span>
            <h3>What to expect from {FIRM_NAME}</h3>
            <ol class="expect-list">{exp_lis}</ol>
          </div>
          {cta_band(
              "Ready to have an attorney screen your specific California facts?",
              "Call 909-609-6685 for urgent matters or send a concise conflict-safe summary online.",
          )}
          {faq_block("Frequently asked questions", "General context to pair with the checklists in this guide.", g["faqs"])}
          {related_links_block("Continue Reading", g["related"])}
        </div>
      </div>
    </section>"""

    return page_shell(
        route=route,
        title=g["meta_title"],
        description=g["meta_description"],
        body=body,
        css_href=css_href,
        js_href=js_href,
        crumbs=crumbs,
        faqs=g["faqs"],
        article={
            "headline": g["title"],
            "datePublished": g["published"],
            "dateModified": g["updated"],
        },
        active_nav="resources",
    )


def build_legal_page(
    *,
    route: str,
    title: str,
    description: str,
    heading: str,
    paragraphs: list[tuple[str, str]],
    css_href: str,
    js_href: str,
    noindex: bool = False,
) -> str:
    crumbs = None if noindex else [("Home", "/"), (heading, None)]
    sections = "".join(
        f"<h2>{e(sec_h)}</h2><p>{sec_p}</p>" for sec_h, sec_p in paragraphs
    )
    body = f"""    <section class="section">
      <div class="section-inner prose">
        <span class="eyebrow">{FIRM_NAME}</span>
        <h1>{e(heading)}</h1>
        {sections}
      </div>
    </section>"""
    return page_shell(
        route=route,
        title=title,
        description=description,
        body=body,
        css_href=css_href,
        js_href=js_href,
        crumbs=crumbs,
        noindex=noindex,
    )


def collect_outputs() -> dict[Path, bytes]:
    files: dict[Path, bytes] = {}

    css_bytes = (ROOT / "src/assets/site.css").read_bytes()
    js_bytes = (ROOT / "src/assets/site.js").read_bytes()
    intake_bytes = (ROOT / "src/assets/intake.js").read_bytes()

    css_href = f"/assets/css/site.{asset_digest(css_bytes)}.css"
    js_href = f"/assets/js/site.{asset_digest(js_bytes)}.js"
    intake_js_href = f"/assets/js/intake.{asset_digest(intake_bytes)}.js"

    write_file(files, css_href.lstrip("/"), css_bytes)
    write_file(files, js_href.lstrip("/"), js_bytes)
    write_file(files, intake_js_href.lstrip("/"), intake_bytes)

    public_routes: list[str] = []

    def add_public(route: str, rel_html: str, html_str: str) -> None:
        public_routes.append(route)
        write_file(files, rel_html, html_str)

    add_public("/", "index.html", build_home(css_href, js_href, intake_js_href))
    add_public("/practice-areas/", "practice-areas/index.html", build_practice_hub(css_href, js_href))
    for p in PRACTICES:
        add_public(
            f'/practice-areas/{p["slug"]}/',
            f'practice-areas/{p["slug"]}/index.html',
            build_practice_page(p, css_href, js_href),
        )
    add_public("/attorney-tam-berhe/", "attorney-tam-berhe/index.html", build_attorney_page(css_href, js_href))
    add_public("/case-review-process/", "case-review-process/index.html", build_process_page(css_href, js_href))
    add_public("/free-case-review/", "free-case-review/index.html", build_free_case_review_page(css_href, js_href, intake_js_href))
    add_public("/living-trust/", "living-trust/index.html", build_living_trust_page(css_href, js_href, intake_js_href))
    add_public("/referrals-co-counsel/", "referrals-co-counsel/index.html", build_referrals_page(css_href, js_href, intake_js_href))
    add_public(
        "/landing/truck-fleet-rideshare-accident-california/",
        "landing/truck-fleet-rideshare-accident-california/index.html",
        build_truck_landing(css_href, js_href, intake_js_href),
    )
    add_public(
        "/landing/garden-grove-chemical-leak/",
        "landing/garden-grove-chemical-leak/index.html",
        garden(css_href, js_href, intake_js_href),
    )
    add_public("/resources/", "resources/index.html", build_resources_hub(css_href, js_href))
    for g in RESOURCE_GUIDES:
        add_public(
            f'/resources/{g["slug"]}/',
            f'resources/{g["slug"]}/index.html',
            build_resource_guide(g, css_href, js_href),
        )

    add_public(
        "/privacy.html",
        "privacy.html",
        build_legal_page(
            route="/privacy.html",
            title=f"Privacy Policy | {FIRM_NAME}",
            description="Learn how The Berhe Law Firm, APC handles case-review intake information, conflict screening details, website security logs, and California privacy requests.",
            heading="Privacy Policy",
            paragraphs=[
                (
                    "Information you submit for preliminary screening",
                    f"When you call {PHONE_DISPLAY} or submit an intake form on berhelaw.com, {FIRM_NAME} receives the contact information, party names, and factual summary you choose to share so we can check conflicts of interest, assess urgency, and evaluate whether a matter fits our California practice.",
                ),
                (
                    "Conflict-safe submission boundary",
                    "Do not transmit sensitive strategy memos, restricted third-party records, or information you expect us to hold under attorney-client privilege before we confirm conflict clearance and execute a signed written agreement.",
                ),
                (
                    "Technical security and minimal third-party exposure",
                    "This website uses self-hosted fonts and static assets without invasive ad-network tracking pixels. Form submissions transmit directly over encrypted HTTPS to our intake endpoint at admin.berhelaw.com for internal conflict and intake review.",
                ),
                (
                    "Questions or California privacy requests",
                    f"To ask a question about information submitted to {FIRM_NAME}, contact our principal office at {FIRM_ADDRESS_TEXT} or call <a href=\"{PHONE_HREF}\">{PHONE_DISPLAY}</a>.",
                ),
            ],
            css_href=css_href,
            js_href=js_href,
        ),
    )
    add_public(
        "/terms.html",
        "terms.html",
        build_legal_page(
            route="/terms.html",
            title=f"Website Terms of Use | {FIRM_NAME}",
            description="Review the website terms governing educational content, non-engagement boundaries, intellectual property, and California jurisdiction on berhelaw.com.",
            heading="Terms of Use",
            paragraphs=[
                (
                    "Educational purpose and non-engagement rule",
                    f"Materials published on berhelaw.com by {FIRM_NAME} provide general educational information regarding California civil litigation and estate planning. Accessing this website, telephoning our office, or submitting a case-review request does not create an attorney-client relationship; representation begins solely through a signed written agreement.",
                ),
                (
                    "No deadline calculation or tolling",
                    "Nothing on this website calculates a statute of limitations, government-claim deadline, administrative filing window, or contractual limitation clause, and submitting an inquiry never pauses any legal clock.",
                ),
                (
                    "California geographic focus",
                    f"{FIRM_NAME} practices from its principal office at {FIRM_ADDRESS_TEXT}, and does not seek to represent anyone in a jurisdiction where this website fails to comply with local rules.",
                ),
            ],
            css_href=css_href,
            js_href=js_href,
        ),
    )
    add_public(
        "/disclaimer.html",
        "disclaimer.html",
        build_legal_page(
            route="/disclaimer.html",
            title=f"Legal Disclaimer & Attorney Advertising Notice | {FIRM_NAME}",
            description="Important California attorney advertising disclosures, signed-agreement requirements, and deadline notices from The Berhe Law Firm, APC.",
            heading="Legal Disclaimer",
            paragraphs=[
                (
                    "Responsible California law firm",
                    f"This website constitutes Attorney Advertising under California Rules of Professional Conduct. {FIRM_NAME} is responsible for this website, with its principal office located at {FIRM_ADDRESS_TEXT} (<a href=\"{PHONE_HREF}\">{PHONE_DISPLAY}</a>).",
                ),
                (
                    "No legal advice and no promised results",
                    "Every legal dispute turns on its specific facts, governing contracts, evidence, and venue. Website content is general information, not legal advice, and never predicts or guarantees a specific legal result.",
                ),
                (
                    "Signed written agreement required",
                    f"Submitting an online form or speaking with intake personnel does not create an attorney-client relationship with {FIRM_NAME}. Formal representation begins only after conflict screening and execution of a signed written agreement by both client and firm.",
                ),
            ],
            css_href=css_href,
            js_href=js_href,
        ),
    )

    write_file(
        files,
        "success.html",
        build_legal_page(
            route="/success.html",
            title=f"Intake Request Received | {FIRM_NAME}",
            description="Acknowledgement page for preliminary California case-review submissions sent to The Berhe Law Firm, APC.",
            heading="Preliminary Screening Request Received",
            paragraphs=[
                (
                    "What happens next",
                    f"Thank you for contacting {FIRM_NAME}. Our team reviews conflict-check details and matter fit during regular business hours. If you are facing an immediate court summons, government-claim clock, vehicle salvage release, or expiring agreement, call <a href=\"{PHONE_HREF}\">{PHONE_DISPLAY}</a> directly.",
                ),
                (
                    "Important representation and deadline reminder",
                    f"{FIRM_NAME} is responsible for this website. Reaching this page or submitting an online inquiry does not create an attorney-client relationship and does not pause any statutory or contractual deadline. Representation begins only through a signed written agreement. If your deadline is near, contact additional California counsel immediately so you do not lose time.",
                ),
            ],
            css_href=css_href,
            js_href=js_href,
            noindex=True,
        ),
    )

    urls = "\n".join(
        f"  <url>\n    <loc>{DOMAIN}{r}</loc>\n    <lastmod>{BUILD_DATE}</lastmod>\n  </url>"
        for r in sorted(public_routes)
    )
    sitemap = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n'
    write_file(files, "sitemap.xml", sitemap)
    return files


def build(*, check: bool = False) -> int:
    expected = collect_outputs()
    stale = []

    if check:
        for path, content in expected.items():
            if not path.is_file() or path.read_bytes() != content:
                stale.append(str(path.relative_to(ROOT)))
        for pattern in ("assets/css/site.*.css", "assets/js/site.*.js", "assets/js/intake.*.js"):
            for existing in ROOT.glob(pattern):
                if existing not in expected:
                    stale.append(str(existing.relative_to(ROOT)))
        if stale:
            sys.stderr.write("Out-of-date generated files:\n" + "\n".join(f"  - {s}" for s in stale) + "\n")
            return 1
        return 0

    for pattern in ("assets/css/site.*.css", "assets/js/site.*.js", "assets/js/intake.*.js"):
        for existing in ROOT.glob(pattern):
            if existing not in expected:
                existing.unlink()

    for path, content in expected.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)

    return 0


if __name__ == "__main__":
    check_mode = "--check" in sys.argv[1:]
    raise SystemExit(build(check=check_mode))
