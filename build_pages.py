"""Generate the internal static pages for the Yates concept prototype."""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PHONE_DISPLAY = "(409) 434-9439"
PHONE_HREF = "tel:+14094349439"
BASE_URL = "https://yateselectricalservices.com"

PAGES = {
    "emergency-electrician-kountze-tx": {
        "title": "Emergency Electrician in Kountze, TX | Yates Electrical Services",
        "description": "Call Yates Electrical Services about an urgent electrical issue in Kountze, TX. Availability and response time are confirmed directly by phone.",
        "eyebrow": "Urgent electrical need",
        "h1": "Need electrical help now? Call and confirm availability.",
        "lede": "Describe what you observed, share the property ZIP code and let a professional determine the next step. No online diagnosis or arrival time is promised.",
        "content": """
<h2>Call instead of waiting on a form</h2><p>For an urgent electrical problem, phone is the clearest path. The current website states 24/7 availability, but operating coverage and response expectations still require owner confirmation.</p><div class="notice"><strong>Immediate danger:</strong> If you see fire, smoke, sparking, a downed line or another immediate hazard, move away from the area and contact the appropriate emergency service. Do not touch electrical equipment or attempt a repair.</div>
<h2>What to share on the call</h2><ul><li>The property location or ZIP code.</li><li>What you can safely observe without touching equipment.</li><li>Whether power loss affects one circuit, part of the property or the full property.</li><li>Any recent installation, storm or event that may be relevant.</li></ul>
<h2>What this page does not promise</h2><p>Electrical conditions require professional judgment. This page does not diagnose a problem, recommend do-it-yourself work, guarantee availability or provide an estimated arrival time.</p>
""",
        "service": "Emergency electrical service",
    },
    "electrical-services": {
        "title": "Electrical Services in Kountze, TX | Yates Electrical Services",
        "description": "Explore electrical repair, installation, panel, generator and EV charger services published by Yates Electrical Services in Kountze, TX.",
        "eyebrow": "Published service overview",
        "h1": "Electrical services organized around the job you need done.",
        "lede": "The current website publishes ten service categories. Final scope, residential or commercial coverage and project requirements must be confirmed directly.",
        "content": """
<h2>Repair and urgent needs</h2><p>Electrical repair and emergency service are published offerings. Call for urgent needs; use the quote path for planned troubleshooting or repairs.</p>
<h2>Installations and construction</h2><p>The current website lists electrical installation, electrical construction and electrical box installation. It does not define project size, new-construction scope or commercial eligibility, so those details must be confirmed before contracting.</p>
<h2>Equipment and capacity</h2><div class="service-facts"><div class="fact"><strong><a href="/panel-upgrades/">Panel upgrades</a></strong><span>Evaluation path for old equipment or increased demand.</span></div><div class="fact"><strong><a href="/generator-services/">Generator services</a></strong><span>Installation, repair and portable-generator work are listed.</span></div><div class="fact"><strong><a href="/ev-charger-installation/">EV chargers</a></strong><span>Charging-station service is listed; exact scope is not yet documented.</span></div><div class="fact"><strong><a href="/electrical-repair/">Electrical repair</a></strong><span>Professional evaluation for faults and interruptions.</span></div></div>
<h2>Request the right next step</h2><p>Share the service, ZIP code and a short description. Pricing depends on scope, condition, access and materials; no automatic estimate is presented.</p>
""",
        "service": "Electrical services",
    },
    "electrical-repair": {
        "title": "Electrical Repair in Kountze, TX | Yates Electrical Services",
        "description": "Request electrical repair in Kountze, TX for faults, interruptions and problems requiring professional evaluation.",
        "eyebrow": "Electrical repair",
        "h1": "A professional next step for electrical faults and interruptions.",
        "lede": "Electrical repair begins with a clear description and professional evaluation—not an online guess.",
        "content": """
<h2>When to request electrical repair</h2><p>The published repair service is intended for electrical faults, interruptions and equipment problems. Specific diagnoses and repair scope depend on an inspection.</p><ul><li>Recurring loss of power in part of the property.</li><li>Switches, outlets or fixtures that are not working as expected.</li><li>Electrical equipment that may need evaluation after a fault.</li><li>Planned troubleshooting that is not an immediate emergency.</li></ul>
<div class="notice"><strong>Safety first:</strong> Do not remove covers, touch exposed wiring or attempt to test electrical equipment. Call if the condition appears urgent.</div>
<h2>Prepare for the first conversation</h2><p>Provide the ZIP code, what you observed, when the issue began and whether any recent work or storm preceded it. The team can then confirm coverage and the appropriate next step.</p>
<h2>How pricing is determined</h2><p>Condition, access, labor, materials and the required repair all affect a quote. This prototype does not publish prices without verified business inputs.</p>
""",
        "service": "Electrical repair",
    },
    "panel-upgrades": {
        "title": "Electrical Panel Upgrades in Kountze, TX | Yates Electrical Services",
        "description": "Request an evaluation for an electrical panel upgrade in Kountze, TX when equipment is older or new demand may require more capacity.",
        "eyebrow": "Panel upgrades",
        "h1": "Plan a panel evaluation around the property’s actual demand.",
        "lede": "A panel upgrade or replacement should follow professional evaluation of the existing equipment, load and project requirements.",
        "content": """
<h2>When a panel may need evaluation</h2><p>An evaluation may be appropriate when equipment is older, capacity appears insufficient or a planned addition—such as a generator or EV charger—changes demand. Only a qualified professional can determine the correct work.</p>
<h2>What influences the project</h2><ul><li>Existing panel and service configuration.</li><li>Current and planned electrical load.</li><li>Access, grounding and related site conditions.</li><li>Materials, permitting and utility coordination where applicable.</li></ul>
<h2>What to include in a request</h2><p>Share the property ZIP code, the reason for the evaluation and any planned equipment. Photos may help only after a secure, approved intake channel exists; this prototype does not upload or send files.</p>
""",
        "service": "Electrical panel upgrade",
    },
    "generator-services": {
        "title": "Generator Installation & Repair in Kountze, TX | Yates",
        "description": "Ask about generator installation and repair services published by Yates Electrical Services in Kountze, TX.",
        "eyebrow": "Generator services",
        "h1": "Generator installation and repair start with the right scope.",
        "lede": "Yates publishes generator installation, repair and portable-generator services. Brands, capacities and connection types still need confirmation.",
        "content": """
<h2>Published generator services</h2><div class="service-facts"><div class="fact"><strong>Installation</strong><span>Backup-power planning and installation are listed.</span></div><div class="fact"><strong>Repair</strong><span>Generator repair is listed; supported brands are not published.</span></div><div class="fact"><strong>Portable generators</strong><span>The exact offer—sale, connection, installation or repair—needs clarification.</span></div><div class="fact"><strong>Property type</strong><span>Residential and commercial eligibility must be confirmed.</span></div></div>
<h2>Information needed for a quote</h2><p>Include the property ZIP code, whether equipment already exists, the project goal and any known equipment details. Sizing and electrical connection decisions require professional evaluation.</p>
<h2>No automatic sizing or price promise</h2><p>Backup-power needs vary by load, equipment and site conditions. This MVP intentionally avoids automated sizing, diagnosis and unverified pricing.</p>
""",
        "service": "Generator installation and repair",
    },
    "ev-charger-installation": {
        "title": "EV Charger Installation in Kountze, TX | Yates",
        "description": "Request an electrical evaluation for EV charger installation in Kountze, TX, including panel capacity and site conditions.",
        "eyebrow": "EV charging stations",
        "h1": "Plan EV charging around your panel, parking and daily use.",
        "lede": "The current website lists EV charging stations as a service. Charger types, property eligibility and installation scope must be confirmed.",
        "content": """
<h2>What an evaluation may consider</h2><ul><li>The vehicle and charger requirements supplied by the manufacturer.</li><li>Existing panel capacity and electrical configuration.</li><li>Parking location, cable path and equipment placement.</li><li>Site access and any permitting requirements.</li></ul>
<h2>Can the current panel support a charger?</h2><p>That answer depends on the existing electrical service, available capacity and the selected equipment. A qualified professional should evaluate the property before an installation plan is confirmed.</p>
<h2>Prepare a useful request</h2><p>Share the ZIP code, vehicle model, charger information if already selected, parking location and whether the property is residential or commercial. Commercial service remains unconfirmed in this prototype.</p>
""",
        "service": "EV charger installation",
    },
    "about": {
        "title": "About Yates Electrical Services | Kountze, TX",
        "description": "Learn what is publicly confirmed about Yates Electrical Services, LLC in Kountze, Texas and which credentials require owner validation.",
        "eyebrow": "About the business",
        "h1": "Local business information, with proof before promises.",
        "lede": "Yates Electrical Services, LLC publishes electrical services and a Kountze, TX location. Credentials and operating claims belong here after verification.",
        "content": """
<h2>What is publicly confirmed</h2><ul><li>The displayed business name is Yates Electrical Services, LLC.</li><li>The published phone number is (409) 434-9439.</li><li>The published location is Kountze, TX 77625.</li><li>The website publishes repair, installation, panel, generator and EV charging services.</li></ul>
<h2>What must be documented before launch</h2><div class="service-facts"><div class="fact"><strong>License</strong><span>Texas license number, status and applicable scope.</span></div><div class="fact"><strong>Insurance</strong><span>Coverage statement approved for publication.</span></div><div class="fact"><strong>Experience</strong><span>Verified start date and relevant team experience.</span></div><div class="fact"><strong>Guarantee</strong><span>Actual terms, exclusions and approved wording.</span></div></div>
<h2>Why this matters</h2><p>Specific, verifiable information builds more trust than generic claims. This concept reserves space for credentials without inventing or overstating them.</p>
""",
        "service": None,
    },
    "reviews": {
        "title": "Reviews | Yates Electrical Services in Kountze, TX",
        "description": "View the review approach for Yates Electrical Services and follow the public listing to check current feedback at the source.",
        "eyebrow": "Reviews",
        "h1": "Read current feedback at the public source.",
        "lede": "This concept does not copy testimonial text or publish a fixed rating until origin, consistency and reuse permission are confirmed.",
        "content": """
<h2>Why no fixed review count appears here</h2><p>The audited pages displayed different totals and averages in separate third-party widgets. A hard-coded number could become stale or misleading, so the MVP links to a public source instead.</p><p><a class="btn btn--secondary" href="https://maps.app.goo.gl/R9fy1XuMD3bNnQJX9" target="_blank" rel="noopener noreferrer">Open public listing</a></p>
<h2>Publication policy</h2><ul><li>Link each review to its source when practical.</li><li>Preserve wording and date faithfully.</li><li>Obtain appropriate authorization before reproducing text.</li><li>Do not use aggregate-rating schema until eligibility and consistency are verified.</li><li>Do not hide legitimate criticism or fabricate social proof.</li></ul>
<h2>Future project proof</h2><p>Reviews work best alongside authorized project photography and factual service details. The owner should provide approved cases rather than using generated imagery as completed work.</p>
""",
        "service": None,
    },
    "service-area": {
        "title": "Electrician Service Area | Kountze, TX | Yates",
        "description": "Yates Electrical Services publishes Kountze, TX 77625 as its location. Confirm nearby city, county and ZIP-code coverage by phone.",
        "eyebrow": "Service area",
        "h1": "Kountze is confirmed. Nearby coverage still needs a source of truth.",
        "lede": "The current website publishes Kountze, TX 77625. It does not provide a complete, verified list of surrounding cities, ZIP codes or travel policies.",
        "content": """
<h2>Confirmed location</h2><p><strong>Kountze, Texas 77625</strong> is the public location used in this prototype. The street address shown inside a third-party widget was not independently validated and is not republished here.</p>
<h2>Confirm before scheduling</h2><p>Provide the service and property ZIP code by phone or in the quote request. The team can confirm whether the job is within the active service area and whether travel terms apply.</p>
<h2>Owner information needed</h2><ul><li>Primary cities and ZIP codes.</li><li>Hardin County and surrounding-county coverage.</li><li>Maximum service radius and travel charges.</li><li>Differences in coverage by emergency or service type.</li></ul>
<p><a class="btn btn--ghost" href="https://maps.app.goo.gl/R9fy1XuMD3bNnQJX9" target="_blank" rel="noopener noreferrer">Open public map listing</a></p>
""",
        "service": None,
    },
    "contact": {
        "title": "Contact Yates Electrical Services | Kountze, TX",
        "description": "Call Yates Electrical Services at (409) 434-9439 or use the concept quote form for planned electrical work in Kountze, TX.",
        "eyebrow": "Contact",
        "h1": "Call for an urgent need. Request a quote for planned work.",
        "lede": "The public phone number is confirmed. Email, live form destination, response time and after-hours coverage still need owner validation.",
        "content": """
<h2>Call Yates Electrical Services</h2><p><a class="btn btn--primary" href="tel:+14094349439">Call (409) 434-9439</a></p><p>Ask the team to confirm current availability, service coverage and the next step for your job.</p>
<h2>Concept quote form</h2><form class="quote-form" data-prototype-form><div class="field-grid"><div class="field"><label for="contact-name">Name</label><input id="contact-name" name="name" autocomplete="name" required></div><div class="field"><label for="contact-phone">Phone</label><input id="contact-phone" name="phone" type="tel" autocomplete="tel" required></div></div><div class="field-grid"><div class="field"><label for="contact-email">Email <span class="fine-print">(optional)</span></label><input id="contact-email" name="email" type="email" autocomplete="email"></div><div class="field"><label for="contact-zip">ZIP code</label><input id="contact-zip" name="zip" inputmode="numeric" autocomplete="postal-code" pattern="[0-9]{5}" required></div></div><div class="field"><label for="contact-service">Service needed</label><select id="contact-service" name="service" required><option value="">Choose a service</option><option>Electrical repair</option><option>Panel upgrade</option><option>Generator service</option><option>EV charger installation</option><option>Electrical installation</option><option>Other / not sure</option></select></div><div class="field"><label for="contact-details">Job details</label><textarea id="contact-details" name="details" aria-describedby="contact-details-hint" required></textarea><span class="field-hint" id="contact-details-hint">Do not include sensitive personal information.</span></div><button class="btn btn--primary" type="submit">Request My Quote</button><p class="fine-print">Prototype only. No data is transmitted or stored. See the draft <a href="/privacy/">Privacy Policy</a>.</p><p class="form-message" data-form-message tabindex="-1" hidden>Prototype complete: your information was not sent or stored. Call (409) 434-9439 to contact the business.</p></form>
""",
        "service": None,
    },
    "privacy": {
        "title": "Privacy Policy Draft | Yates Electrical Services",
        "description": "Draft privacy requirements for the Yates Electrical Services website concept. The local prototype does not transmit, store or analyze form data.",
        "eyebrow": "Draft policy",
        "h1": "Privacy requirements before the quote form goes live.",
        "lede": "This is an operational draft for a concept prototype, not a final legal policy. It must be reviewed and completed before commercial use.",
        "content": """
<div class="notice"><strong>Prototype behavior:</strong> the local form prevents submission. Information typed into it is not sent, stored or analyzed by this project.</div>
<h2>Information proposed for collection</h2><p>Name, phone, optional email, service needed, ZIP code and job details. The live site should collect only what is necessary to answer a request.</p>
<h2>Items the owner must define</h2><ul><li>Business identity and contact for privacy requests.</li><li>Form processor and secure delivery destination.</li><li>Purpose, lawful basis and retention period.</li><li>Who can access requests and how access is controlled.</li><li>Deletion, correction and access procedures.</li><li>Separate consent rules for marketing, SMS or follow-up.</li><li>Third-party analytics, maps and review widgets.</li></ul>
<h2>Analytics and calls</h2><p>Future measurement should record only necessary events such as page views and CTA clicks, subject to applicable consent. It must not record call content, form text or sensitive details.</p>
<h2>Legal review required</h2><p>This document is a design and implementation placeholder. A qualified professional should review the final policy for the business, vendors and jurisdictions involved.</p>
""",
        "service": None,
    },
}

NAV = [
    ("/electrical-services/", "Services", "electrical-services"),
    ("/emergency-electrician-kountze-tx/", "Emergency", "emergency-electrician-kountze-tx"),
    ("/about/", "About", "about"),
    ("/reviews/", "Reviews", "reviews"),
    ("/service-area/", "Service Area", "service-area"),
    ("/contact/", "Contact", "contact"),
]


def nav_links(slug: str, mobile: bool = False) -> str:
    links = []
    for href, label, key in NAV:
        current = ' aria-current="page"' if key == slug else ""
        links.append(f'<a href="{href}"{current}>{label}</a>')
    return "".join(links)


def schema_for(slug: str, page: dict[str, object]) -> str:
    graph: list[dict[str, object]] = [
        {
            "@type": ["Electrician", "LocalBusiness"],
            "@id": f"{BASE_URL}/#business",
            "name": "Yates Electrical Services, LLC",
            "url": f"{BASE_URL}/",
            "telephone": "+1-409-434-9439",
            "address": {"@type": "PostalAddress", "addressLocality": "Kountze", "addressRegion": "TX", "postalCode": "77625", "addressCountry": "US"},
            "areaServed": {"@type": "City", "name": "Kountze"},
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE_URL}/"},
                {"@type": "ListItem", "position": 2, "name": str(page["h1"]), "item": f"{BASE_URL}/{slug}/"},
            ],
        },
    ]
    if page.get("service"):
        graph.append({"@type": "Service", "name": page["service"], "provider": {"@id": f"{BASE_URL}/#business"}, "areaServed": {"@type": "City", "name": "Kountze"}, "url": f"{BASE_URL}/{slug}/"})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, separators=(",", ":"))


def render(slug: str, page: dict[str, object]) -> str:
    title = html.escape(str(page["title"]))
    description = html.escape(str(page["description"]), quote=True)
    h1 = html.escape(str(page["h1"]))
    eyebrow = html.escape(str(page["eyebrow"]))
    lede = html.escape(str(page["lede"]))
    canonical = f"{BASE_URL}/{slug}/"
    return f'''<!doctype html>
<html lang="en-US">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title><meta name="description" content="{description}"><meta name="robots" content="noindex,nofollow"><link rel="canonical" href="{canonical}">
  <meta property="og:title" content="{title}"><meta property="og:description" content="{description}"><meta property="og:type" content="website"><meta property="og:url" content="{canonical}"><meta name="twitter:card" content="summary">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='8' fill='%23102A43'/%3E%3Cpath d='M36 7 17 36h13l-3 21 20-31H34z' fill='%23F2A900'/%3E%3C/svg%3E">
  <link rel="preload" href="../assets/fonts/barlow-condensed-700.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="../assets/fonts/barlow-condensed-600.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="../assets/fonts/source-sans-3-latin.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="../assets/site.css"><script type="application/ld+json">{schema_for(slug, page)}</script>
</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a><aside class="prototype-banner" aria-label="Prototype status">CONCEPT PROTOTYPE — NOT AN OFFICIAL WEBSITE · DETAILS MUST BE VERIFIED BEFORE LAUNCH</aside>
<header class="site-header"><div class="container nav-row"><a class="brand" href="/" aria-label="Yates Electrical Services home"><img src="../assets/yates-logo.svg" width="520" height="170" alt="Yates Electrical Services, LLC"></a><nav class="desktop-nav" aria-label="Primary navigation">{nav_links(slug)}</nav><div class="header-actions"><a class="header-phone" href="{PHONE_HREF}">{PHONE_DISPLAY}</a><a class="btn btn--primary btn--small" href="/contact/">Request a Quote</a><button class="menu-toggle" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-navigation" data-menu-toggle><span></span></button></div></div><nav id="mobile-navigation" class="mobile-nav" aria-label="Mobile navigation" data-mobile-nav hidden>{nav_links(slug, True)}</nav></header>
<main id="main"><section class="inner-hero"><div class="container"><nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span>{eyebrow}</span></nav><span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p class="lede">{lede}</p><div class="hero-actions"><a class="btn btn--primary" href="{PHONE_HREF}">Call {PHONE_DISPLAY}</a><a class="btn btn--ghost" href="/contact/">Request a Quote</a></div></div></section>
<section class="section"><div class="container content-grid"><article class="content-prose">{page["content"]}</article><div class="side-cta" role="group" aria-label="Contact options"><span class="eyebrow">Next step</span><h2>Talk with the team.</h2><p>Share the service and property ZIP code. Availability, coverage and pricing are confirmed directly.</p><a class="btn btn--primary" href="{PHONE_HREF}">Call {PHONE_DISPLAY}</a><a class="btn btn--secondary" href="/contact/">Request a Quote</a><p class="fine-print">Concept prototype. No online form data is sent.</p></div></div></section></main>
<footer class="site-footer"><div class="container"><div class="footer-grid"><div class="footer-brand"><a class="brand" href="/" aria-label="Yates Electrical Services home"><img src="../assets/yates-logo.svg" width="520" height="170" alt="Yates Electrical Services, LLC"></a><p>Electrical services published for Kountze, TX 77625. Business details require final owner verification.</p></div><div><h2>Services</h2><ul><li><a href="/electrical-repair/">Electrical repair</a></li><li><a href="/panel-upgrades/">Panel upgrades</a></li><li><a href="/generator-services/">Generators</a></li><li><a href="/ev-charger-installation/">EV chargers</a></li></ul></div><div><h2>Company</h2><ul><li><a href="/about/">About</a></li><li><a href="/reviews/">Reviews</a></li><li><a href="/service-area/">Service area</a></li><li><a href="/contact/">Contact</a></li></ul></div><div><h2>Contact</h2><ul><li><a href="{PHONE_HREF}">{PHONE_DISPLAY}</a></li><li>Kountze, TX 77625</li><li><a href="/privacy/">Privacy</a></li></ul></div></div><div class="footer-bottom"><span>© <span data-year>2026</span> Yates Electrical Services, LLC.</span><span>Concept prototype — not official. No form data is sent.</span></div></div></footer>
<nav class="mobile-call-bar" aria-label="Quick contact"><a class="btn btn--secondary" href="{PHONE_HREF}">Call Now</a><a class="btn btn--primary" href="/contact/">Request Quote</a></nav><script src="../assets/site.js" defer></script>
</body></html>'''


def main() -> None:
    for slug, page in PAGES.items():
        output = ROOT / slug / "index.html"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(render(slug, page), encoding="utf-8")
        print(output.relative_to(ROOT))


if __name__ == "__main__":
    main()
