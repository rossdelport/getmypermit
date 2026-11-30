BODY = """
<h2>Do you need a building permit in Belmont?</h2>
<p>The City of Belmont says <strong>all building work needs a building permit</strong> unless it's exempt under the Building Act 2011 and Building Regulations 2012. Some projects also need planning approval first, so check that before you lodge. Not sure if your job is exempt? See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>

<h2>Small sheds</h2>
<p>A small garden shed usually doesn't need a permit if it's freestanding, under <strong>2.4 m</strong> high and under <strong>10 m²</strong>. Anything bigger needs one.</p>

<h2>How long the City takes</h2>
<p>These are the legal time limits once the City has a complete application. The clock starts at 12am the day after it's complete.</p>
<ul>
<li><strong>BA1</strong> certified building permit: 10 business days.</li>
<li><strong>BA2</strong> uncertified building permit: 25 business days.</li>
<li><strong>BA5</strong> demolition permit: 10 business days.</li>
<li><strong>BA9</strong> occupancy permit: 10 business days.</li>
<li><strong>BA13</strong> building approval certificate: 10 business days.</li>
</ul>
<p>Not sure which form you need? Read <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>How to lodge</h2>
<ul>
<li>Online through the City's website.</li>
<li>In person at the City's office, 215 Wright Street, Cloverdale (8:30am to 4:45pm).</li>
<li>By post to Locked Bag 379, Cloverdale WA 6985.</li>
</ul>
<p>Fees are paid in full when you lodge. The Building and Construction Industry Training Fund levy applies to work over $100,000.</p>

<h2>Built without a permit?</h2>
<p>Belmont doesn't issue a "retrospective building permit". Instead you apply for a <strong>Building Approval Certificate</strong> (for houses, sheds, patios and similar) or an <strong>occupancy permit</strong> (for other building classes). Learn more in <a href="/building-without-a-permit-wa">building without a permit in WA</a>.</p>

<h2>After the work is done</h2>
<p>The City lists the BA7 notice of completion among its forms. Lodge it when your building work is finished. It also has a search for old building plans if you need records for your property.</p>

<h2>Contact</h2>
<p>City of Belmont building services: (08) 9477 7425, building@belmont.wa.gov.au.</p>
"""

FAQS = [
    ("How long does a building permit take in Belmont?",
     "Once the application is complete, the City has 10 business days for a BA1 (certified) and 25 business days for a BA2 (uncertified)."),
    ("Do I need a permit for a small shed in Belmont?",
     "Usually not if it's freestanding, under 2.4 m high and under 10 m². Bigger sheds need a building permit."),
    ("Can I get a retrospective building permit in Belmont?",
     "No. For unapproved work you apply for a Building Approval Certificate, or an occupancy permit for other building classes."),
    ("Where do I lodge a building permit in Belmont?",
     "Online, in person at 215 Wright Street Cloverdale, or by post to Locked Bag 379 Cloverdale WA 6985. Fees are paid at lodgement."),
]


def page(S):
    return {"path": "city-of-belmont-building-permits.html", "published": "2026-12-01", "type": "Council guide", "icon": "pin",
            "card": "City of Belmont building permits: what needs one, the City's time limits, how to lodge and what to do about unapproved work.",
            "title": "City of Belmont Building Permits (2026)",
            "desc": "City of Belmont building permit guide: when you need one, small shed exemption, BA1 10 days and BA2 25 days, how to lodge, fees, and Building Approval Certificates for unapproved work.",
            "eyebrow": "Council guide", "h1": "City of Belmont building permits", "crumb": "Belmont building permits",
            "answer": "<p>In the City of Belmont, <strong>all building work needs a permit</strong> unless the state rules exempt it. Once your application is complete, the City has <strong>10 business days</strong> for a BA1 and <strong>25 business days</strong> for a BA2. For work done without approval, you apply for a <strong>Building Approval Certificate</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/building-without-a-permit-wa", "Building without a permit in WA")],
            "sources": [("Approval for buildings and structures, City of Belmont", "https://www.belmont.wa.gov.au/build/demolishing-and-building/approval-for-buildings-and-structures"),
                        ("Application forms, notices and fees, City of Belmont", "https://www.belmont.wa.gov.au/build/how-to-get-started/building-approval/application-forms,-notices-and-fees"),
                        ("Unapproved buildings and structures, City of Belmont", "https://www.belmont.wa.gov.au/build/demolishing-and-building/approval-for-buildings-and-structures/unapproved-buildings-and-structures")]}
