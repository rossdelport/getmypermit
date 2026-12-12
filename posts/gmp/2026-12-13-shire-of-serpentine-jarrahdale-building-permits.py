BODY = """
<h2>What needs a building permit in Serpentine Jarrahdale</h2>
<p>The Shire of Serpentine Jarrahdale lists common work that needs a building permit:</p>
<ul>
<li>Houses, additions and alterations, including granny flats.</li>
<li><strong>"Tiny" homes</strong> (the Shire lists them by name).</li>
<li>Swimming pools, spas and their safety barriers.</li>
<li>Sheds, garages, workshops, patios, verandahs, gazebos, shade sails and pergolas (some small ones are exempt).</li>
<li>Fences over 1.8 m (not masonry) or masonry fences over 750 mm.</li>
<li>Retaining walls over 500 mm, earthworks and sand pads.</li>
<li>Sea containers kept for storage for more than a month.</li>
<li>Water tanks over 5,000 litres.</li>
</ul>
<p>For the full list of exempt work, see <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>

<h2>BA1 or BA2</h2>
<table>
<tr><th>Application</th><th>How it works</th><th>Decision time</th></tr>
<tr><td>BA1 (certified)</td><td>A private registered building surveyor issues the Certificate of Design Compliance. Required for commercial and industrial work.</td><td>Up to 10 business days</td></tr>
<tr><td>BA2 (uncertified)</td><td>The Shire issues the certificate with the permit, but only for Class 1a houses and Class 10 outbuildings.</td><td>Up to 25 business days</td></tr>
</table>
<p>If more information is needed, the Shire will ask. Compare the two in <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>Check planning and health first</h2>
<p>The Shire says <strong>80 to 90%</strong> of building permits are held up, and some refused, because planning and health rules weren't considered first. If you need development approval, the building permit can't be issued until you have it. You can ask for your building application to be put on hold while planning is decided. Talk to the Shire's planning and health teams before you lodge.</p>

<h2>Other rules</h2>
<ul>
<li>Work over $20,000 usually needs a registered builder or an approved owner-builder.</li>
<li>Stormwater must be kept within your property, using tanks, soakwells or a piped connection where available.</li>
<li>The builder lodges a <a href="/ba7-notice-of-completion">notice of completion</a> within 7 days of finishing. Houses and outbuildings don't need an occupancy permit.</li>
<li>Copies of old building plans can be requested by email to info@sjshire.wa.gov.au.</li>
</ul>
<p>Call the Shire on 9526 1111 with questions.</p>
"""

FAQS = [
    ("Does a tiny home need a building permit in Serpentine Jarrahdale?",
     "The Shire lists tiny homes among the work that needs a building permit. A tiny home on wheels may fall under different rules, so check with the Shire."),
    ("How long does a building permit take in Serpentine Jarrahdale?",
     "Up to 10 business days for a certified BA1 and up to 25 business days for an uncertified BA2."),
    ("Why do building permits get held up in Serpentine Jarrahdale?",
     "The Shire says 80 to 90% are delayed because planning and health requirements weren't considered at the design stage."),
    ("Do I need a permit for a sea container in Serpentine Jarrahdale?",
     "Yes, if it's for permanent storage and will be on the property for more than one month."),
]


def page(S):
    return {"path": "shire-of-serpentine-jarrahdale-building-permits.html", "published": "2026-12-13", "type": "Council guide", "icon": "pin",
            "card": "Shire of Serpentine Jarrahdale building permits: what needs one, BA1 or BA2, timeframes and why permits get delayed.",
            "title": "Shire of Serpentine Jarrahdale Building Permits (2026)",
            "desc": "Shire of Serpentine Jarrahdale building permits: what work needs one (including tiny homes and sea containers), BA1 vs BA2, decision times and how to avoid delays.",
            "eyebrow": "Council guide", "h1": "Shire of Serpentine Jarrahdale building permits", "crumb": "Serpentine Jarrahdale building permits",
            "answer": "<p>In the Shire of Serpentine Jarrahdale, houses, tiny homes, pools, most sheds and patios, retaining walls over 500 mm and sea containers kept over a month all need a building permit. The Shire decides a BA1 in up to <strong>10 business days</strong> and a BA2 in up to <strong>25</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/ba7-notice-of-completion", "BA7 notice of completion")],
            "sources": [("Do I Need a Building Permit?, Shire of Serpentine Jarrahdale", "https://www.sjshire.wa.gov.au/planning-and-development/building/applications-and-permits/do-i-need-a-permit.aspx")]}
