BODY = """
<h2>The state rules first</h2>
<p>Across WA, a granny flat (ancillary dwelling) of up to <strong>70 m&sup2;</strong> can usually be built without planning approval if it meets the R-Codes. There's no minimum lot size, and anyone can live in it. A building permit is still always needed. See <a href="/granny-flat-no-planning-approval">granny flats without planning approval</a>.</p>

<h2>Geraldton's local policy</h2>
<p>The City of Greater Geraldton has its own Ancillary Dwellings policy. It sets these limits:</p>
<ul>
<li><strong>R10 and higher:</strong> up to 70 m&sup2;, with a total roof area of no more than <strong>140 m&sup2;</strong>, counting verandahs, patios and carports.</li>
<li><strong>R5 and lower:</strong> up to <strong>80 m&sup2;</strong>, with total roof area up to 160 m&sup2;.</li>
<li><strong>Other zones</strong> (like rural): up to <strong>90 m&sup2;</strong>, with total roof area up to 180 m&sup2;.</li>
</ul>
<p>The policy was last updated in 2015, before the state's 2024 changes, so check with the City which limits apply to your lot.</p>

<h2>Stay close to the house</h2>
<p>The policy says a granny flat should be no more than <strong>10 m</strong> from the main house. Normal setbacks still apply. See <a href="/granny-flat-setbacks-wa">granny flat setbacks</a>.</p>

<h2>What makes it a granny flat</h2>
<p>It must be self-contained, with at least its own kitchen, bathroom and toilet. A shed or games room without these isn't a granny flat. The City also says a shed can't be lived in unless it's built to house standard.</p>

<h2>Build order</h2>
<p>The policy expects the main house to be finished first. The City may still decide an application where the house and granny flat are built at the same time.</p>

<h2>Building permit</h2>
<p>You'll lodge a BA1 or BA2 with two sets of plans. The City has 10 business days for certified applications and 25 for uncertified. Unsewered lots need septic approval too. Parking rules depend on location: see <a href="/granny-flat-parking">granny flat parking</a>.</p>
<p>Councils vary, so check your zoning before you buy a design.</p>
"""

FAQS = [
    ("How big can a granny flat be in Geraldton?",
     "Usually 70 m2 on R10 and higher lots. The City's policy allows 80 m2 on R5 and lower, and 90 m2 in other zones."),
    ("How far from the house can a granny flat be in Geraldton?",
     "The City's policy says no more than 10 m from the main house."),
    ("Do I need planning approval for a granny flat in Geraldton?",
     "Often not, if it meets the R-Codes and the City's policy. A building permit is always needed."),
    ("Can I live in a shed in Geraldton?",
     "No. The City says a shed can't be lived in, even short term, unless it's built to house standard."),
]


def page(S):
    return {"path": "city-of-greater-geraldton-granny-flat-rules.html", "published": "2026-12-21", "type": "Council guide", "icon": "pin",
            "card": "City of Greater Geraldton granny flat rules: size by zone, roof area, distance from house and permits.",
            "title": "City of Greater Geraldton Granny Flat Rules (2026)",
            "desc": "City of Greater Geraldton granny flat rules: 70, 80 or 90 m2 by zone, roof area limits, 10 m from the house, self-contained rules and building permits.",
            "eyebrow": "Council guide", "h1": "City of Greater Geraldton granny flat rules", "crumb": "Geraldton granny flats",
            "answer": "<p>In the City of Greater Geraldton, a granny flat is usually up to <strong>70 m&sup2;</strong> on R10 and higher lots. The City's policy allows <strong>80 m&sup2;</strong> on R5 and lower and <strong>90 m&sup2;</strong> in other zones. It should sit within 10 m of the house, and a building permit is always needed.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flats without planning approval"), ("/granny-flat-setbacks-wa", "Granny flat setbacks"), ("/granny-flat-parking", "Granny flat parking")],
            "sources": [("R-Codes Ancillary Dwellings Local Planning Policy, City of Greater Geraldton", "https://www.cgg.wa.gov.au/documents/1099/r-codes-ancillary-dwellings-lpp"),
                        ("Local Planning Policy 1.2 Outbuildings, City of Greater Geraldton", "https://www.cgg.wa.gov.au/documents/1611/lpp-12-outbuildings"),
                        ("Granny flat info sheet, WA Planning", "https://www.planning.wa.gov.au/docs/default-source/planning-reform/pr-info-sheet-granny-flat.pdf")]}
