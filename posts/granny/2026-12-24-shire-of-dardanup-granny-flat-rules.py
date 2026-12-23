BODY = """
<h2>Residential lots</h2>
<p>On residential land, the state R-Code rules apply. A granny flat (ancillary dwelling) of up to <strong>70 m&sup2;</strong> that meets the R-Codes usually needs no planning approval, and there's no minimum lot size. See <a href="/granny-flat-no-planning-approval">granny flats without planning approval</a>.</p>

<h2>Rural lots: Dardanup's policy</h2>
<p>The Shire of Dardanup's policy CP100 (reviewed August 2025) covers granny flats in the <strong>Rural Residential, Rural Smallholdings, Rural</strong> and <strong>Priority Agriculture</strong> zones, including the Ferguson Valley. You don't need planning approval if:</p>
<ul>
<li>There's already a lived-in house on the lot.</li>
<li>It's the only granny flat on the lot.</li>
<li>It meets the policy's standards (below).</li>
<li>There are no heritage or bushfire issues that need approval.</li>
</ul>

<h2>The standards</h2>
<ul>
<li>Up to <strong>100 m&sup2;</strong> floor area, not counting carports, garages, verandahs, patios and pergolas.</li>
<li>No more than <strong>one bedroom</strong>.</li>
<li>Clustered with the main house, in a matching style, sharing access and services.</li>
<li>Inside the building envelope if there is one.</li>
<li>Shared driveway. No new crossover to the road.</li>
<li>At least <strong>one extra parking space</strong>. See <a href="/granny-flat-parking">granny flat parking</a>.</li>
<li>No transportables or dongas.</li>
<li>No right to subdivide later.</li>
</ul>

<h2>Lot size limits</h2>
<p>On Rural Residential lots over 2 ha, the Shire supports at most two homes on a lot. In the other rural zones, that applies to lots over 20 ha.</p>

<h2>Bushfire areas</h2>
<p>In a bushfire prone area, the granny flat must be built to AS 3959 for its BAL rating. If the BAL is 40 or Flame Zone, the exemption doesn't apply and you need planning approval.</p>

<h2>Building permit</h2>
<p>All granny flats need a building permit. Councils vary, so check your zoning. See <a href="/granny-flat-setbacks-wa">granny flat setbacks</a>.</p>
"""

FAQS = [
    ("How big can a granny flat be on a rural lot in Dardanup?",
     "Up to 100 m2, not counting carports, garages, verandahs, patios and pergolas."),
    ("How many bedrooms can a granny flat have in Dardanup?",
     "On rural zoned lots, the Shire's policy allows no more than one bedroom."),
    ("Do I need planning approval for a rural granny flat in Dardanup?",
     "Not if there is already a house, it is the only one, it meets the standards and there are no heritage or bushfire issues."),
    ("Can I use a transportable as a granny flat in Dardanup?",
     "Not under this policy. The Shire won't support transportable or donga-style homes on rural lots."),
]


def page(S):
    return {"path": "shire-of-dardanup-granny-flat-rules.html", "published": "2026-12-24", "type": "Council guide", "icon": "pin",
            "card": "Shire of Dardanup granny flat rules: rural lots up to 100 m2, one bedroom, parking and bushfire.",
            "title": "Shire of Dardanup Granny Flat Rules (2026)",
            "desc": "Shire of Dardanup granny flat rules: residential lots under the R-Codes, rural zone policy CP100 with 100 m2, one bedroom, shared access, parking, lot limits and bushfire.",
            "eyebrow": "Council guide", "h1": "Shire of Dardanup granny flat rules", "crumb": "Dardanup granny flats",
            "answer": "<p>On rural lots in the Shire of Dardanup, a granny flat of up to <strong>100 m&sup2;</strong> with <strong>one bedroom</strong> usually needs no planning approval if a house already exists and the policy is met. On residential lots, the 70 m&sup2; R-Code rule applies. A building permit is always needed.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flats without planning approval"), ("/granny-flat-parking", "Granny flat parking"), ("/granny-flat-setbacks-wa", "Granny flat setbacks")],
            "sources": [("CP100 Local Planning Policy: Ancillary Dwellings (rural zones), Shire of Dardanup", "https://www.dardanup.wa.gov.au/documents/459/cp100-local-planning-policy-ancillary-group-and-caretaker-dwellings"),
                        ("Granny flat info sheet, WA Planning", "https://www.planning.wa.gov.au/docs/default-source/planning-reform/pr-info-sheet-granny-flat.pdf")]}
