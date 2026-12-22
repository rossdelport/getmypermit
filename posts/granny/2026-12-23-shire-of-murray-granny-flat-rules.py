BODY = """
<h2>Residential lots</h2>
<p>The Shire of Murray says granny flats (ancillary dwellings) in residential areas often don't need a development application if they meet the R-Codes. Under the state rules, that means up to <strong>70 m&sup2;</strong>, behind the street setback, with no minimum lot size. You still need a building permit. A flood prone or heritage area, or a request to vary a standard, means you'll need planning approval. See <a href="/granny-flat-no-planning-approval">granny flats without planning approval</a>.</p>

<h2>Rural and special rural lots</h2>
<p>On land zoned <strong>Special Rural, Farmlet</strong> or <strong>Rural</strong>, the Shire's Ancillary Dwellings policy applies, and you <strong>always need development approval</strong> before building. The rules:</p>
<ul>
<li><strong>Size:</strong> up to 70 m&sup2;, or up to half the size of the main house, whichever is bigger, to a maximum of <strong>100 m&sup2;</strong>.</li>
<li><strong>Layout:</strong> self-contained with kitchen, bathroom, toilet and laundry, but no more than one living room and two bedrooms.</li>
<li><strong>Distance:</strong> no more than <strong>20 m</strong> from the main house, inside the building envelope if there is one.</li>
<li><strong>One per lot</strong>, and the house must exist or be built at the same time.</li>
<li><strong>Parking and access:</strong> share the driveway, plus one extra car space. See <a href="/granny-flat-parking">granny flat parking</a>.</li>
</ul>

<h2>Services on rural lots</h2>
<ul>
<li>Scheme water on the same meter as the house. With no scheme water, a separate bore or rainwater tanks of at least <strong>90,000 litres</strong>.</li>
<li>The house's septic system must be upgraded to cope. A new system should be a nutrient-reducing type.</li>
<li>Power and gas on the same meter as the house, and the same postal address.</li>
</ul>
<p>Approval doesn't give any right to subdivide later.</p>

<h2>Building permit</h2>
<p>All granny flats need a building permit. The Shire takes up to 25 working days for uncertified (BA2) and 10 for certified (BA1). Councils vary, so check your zoning. See <a href="/granny-flat-setbacks-wa">granny flat setbacks</a>.</p>
"""

FAQS = [
    ("How big can a granny flat be in the Shire of Murray?",
     "70 m2 on residential lots. On rural lots, up to 70 m2 or half the main house, to a maximum of 100 m2."),
    ("Do I need planning approval for a granny flat in Murray?",
     "Often not on residential lots if it meets the R-Codes. On Special Rural, Farmlet and Rural land you always do."),
    ("How far from the house can a granny flat be on a rural lot in Murray?",
     "No more than 20 m from the main house."),
    ("How much water storage does a rural granny flat need in Murray?",
     "If there is no scheme water, at least 90,000 litres from a bore or rainwater tanks."),
]


def page(S):
    return {"path": "shire-of-murray-granny-flat-rules.html", "published": "2026-12-23", "type": "Council guide", "icon": "pin",
            "card": "Shire of Murray granny flat rules: 70 m2 residential, up to 100 m2 rural, 20 m rule and services.",
            "title": "Shire of Murray Granny Flat Rules (2026)",
            "desc": "Shire of Murray granny flat rules: residential lots under the R-Codes, rural lots up to 100 m2 with development approval, 20 m from the house, two bedrooms, water and septic.",
            "eyebrow": "Council guide", "h1": "Shire of Murray granny flat rules", "crumb": "Murray granny flats",
            "answer": "<p>In the Shire of Murray, a granny flat on a residential lot is usually up to <strong>70 m&sup2;</strong> with no planning approval if it meets the R-Codes. On rural lots it can be up to <strong>100 m&sup2;</strong>, within 20 m of the house, but always needs development approval.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flats without planning approval"), ("/granny-flat-parking", "Granny flat parking"), ("/granny-flat-setbacks-wa", "Granny flat setbacks")],
            "sources": [("Local Planning Policy: Ancillary Dwellings within Rural Residential Zones, Shire of Murray", "https://www.murray.wa.gov.au/documents/10/ancillary-dwellings-within-rural-residential-zones"),
                        ("Development Applications, Shire of Murray", "https://www.murray.wa.gov.au/plan-and-build/planning-applications/development-applications.aspx"),
                        ("Granny flat info sheet, WA Planning", "https://www.planning.wa.gov.au/docs/default-source/planning-reform/pr-info-sheet-granny-flat.pdf")]}
