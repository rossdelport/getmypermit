BODY = """
<h2>The basic rule</h2>
<p>The City of Fremantle's Local Planning Policy 2.9 (Residential Streetscapes, updated May 2026) aims to stop carports and garages dominating the street. Its starting point is that carports sit <strong>in line with or behind</strong> the front wall of the house.</p>

<h2>Carports in front of the house</h2>
<p>A carport can go in front of the house without breaking the deemed-to-comply rules if all of these are met:</p>
<ul>
<li>The whole carport, including roof, eaves and posts, is at least <strong>1.5 m</strong> from the front and side-street boundaries.</li>
<li>Posts and pillars are no bigger than <strong>450 mm x 450 mm</strong>.</li>
<li>It's no more than <strong>3 m</strong> high above natural ground, as seen from the street.</li>
<li>Any part in the front setback is open on all sides. Gates or doors are OK if they meet the City's fence policy.</li>
<li>The view between the house and the street stays open.</li>
<li>It's no wider than <strong>6 m</strong> on lots with a 12 m or wider frontage, or <strong>3 m</strong> on narrower lots.</li>
<li>Side setbacks follow the R-Codes, but posts can go on the side boundary if the carport is under <strong>10 m</strong> long.</li>
</ul>
<p>Check your setback with the <a href="/front-setback-carport-calculator">front setback calculator</a> and read <a href="/carport-on-boundary">carports on the boundary</a>.</p>

<h2>Driveways and sight lines</h2>
<ul>
<li>Driveways must be at least 3 m wide, and no more than <strong>4.5 m</strong> wide at the street boundary (6 m total per property).</li>
<li>Within 1.5 m of where the driveway meets the street, structures must be cut back so drivers can see.</li>
</ul>

<h2>Heritage areas</h2>
<p>This policy doesn't apply to heritage-protected places, including homes in heritage areas. Those follow the City's heritage policy and usually need planning approval.</p>

<h2>Building permit</h2>
<p>The City treats carports as Class 10a building work, which needs a building permit. Carports must also meet building code fire separation rules, including non-combustible materials near boundaries. More in <a href="/carport-height-wa">carport height rules</a>. Duty Planner: 1300 693 736, 10am to 3pm weekdays.</p>
"""

FAQS = [
    ("Can I build a carport in front of my house in Fremantle?",
     "Yes, if it's at least 1.5 m from the street, no more than 3 m high, open-sided in the setback and within the width limits."),
    ("How wide can a carport be in Fremantle?",
     "Up to 6 m on lots with a 12 m or wider frontage, or 3 m on narrower lots, when it's in front of the house."),
    ("Can carport posts go on the boundary in Fremantle?",
     "Yes, on the side boundary, if the carport is under 10 m long and meets the other rules."),
    ("Do I need a building permit for a carport in Fremantle?",
     "Yes. The City treats carports as Class 10a building work that needs a permit."),
]


def page(S):
    return {"path": "city-of-fremantle-carport-rules.html", "published": "2026-12-05", "type": "Council guide", "icon": "pin",
            "card": "City of Fremantle carport rules: 1.5 m street setback, 3 m height, 6 m or 3 m width limits, posts on the boundary and heritage areas.",
            "title": "City of Fremantle Carport Rules (2026)",
            "desc": "City of Fremantle carport rules from LPP 2.9: carports behind the house, or in front with a 1.5 m setback, 3 m height, 450 mm posts, 6 m or 3 m width, boundary posts under 10 m and driveway widths.",
            "eyebrow": "Council guide", "h1": "City of Fremantle carport rules", "crumb": "Fremantle carport rules",
            "answer": "<p>In the City of Fremantle, a carport can go in front of the house if it's at least <strong>1.5 m</strong> from the street, no more than <strong>3 m</strong> high, open-sided and no wider than <strong>6 m</strong> (3 m on lots under 12 m wide). A building permit is needed.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/front-setback-carport-calculator", "Front setback carport calculator"), ("/carport-on-boundary", "Carport on the boundary"), ("/carport-height-wa", "Carport height WA")],
            "sources": [("Local Planning Policy 2.9 Residential Streetscapes, City of Fremantle", "https://www.fremantle.wa.gov.au/wp-content/uploads/2025/05/Local-Planning-Policy-2.9-Residential-Streetscape.pdf"),
                        ("Information for building approvals, City of Fremantle", "https://www.fremantle.wa.gov.au/planning-and-building/planning-and-building-applications/building/information-for-building-approvals/")]}
