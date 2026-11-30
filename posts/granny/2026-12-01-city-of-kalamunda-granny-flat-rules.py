BODY = """
<h2>What counts as a granny flat in Kalamunda</h2>
<p>The City calls it an <strong>ancillary dwelling</strong>: a self-contained home on the same lot as a house. It can be attached to, built into, or separate from the main house.</p>
<p>The City's policy (LPP5) says it must have at least <strong>one bedroom, a bathroom, a toilet, a kitchen, a laundry and a living area</strong>. It must go with a house that's already built or being built.</p>

<h2>Size limits</h2>
<ul>
<li><strong>Urban land:</strong> up to <strong>70 m²</strong>.</li>
<li><strong>Rural land:</strong> up to <strong>100 m²</strong>.</li>
<li><strong>Middle Helena drinking water catchment:</strong> 70 m², or up to 100 m² if the state water department supports it.</li>
</ul>
<p>The City says anything bigger is only considered in extenuating circumstances. A storeroom inside the flat of up to 4 m² doesn't count toward the size. Try the <a href="/granny-flat-size-calculator">granny flat size calculator</a>.</p>

<h2>Residential lots: often no planning approval</h2>
<p>On Residential zoned land, a granny flat is a permitted use. It may not need a development application if it meets the R-Codes, including:</p>
<ul>
<li>70 m² internal floor area or less.</li>
<li>Enough open space for your R-Code.</li>
<li>An outdoor living area at least 4 m by 4 m, reached directly from the main house's living area, with at least two-thirds of it uncovered.</li>
<li>Street and boundary setbacks for your R-Code.</li>
<li>Parking as the R-Codes require. See <a href="/granny-flat-parking">granny flat parking</a>.</li>
</ul>
<p>Some example setbacks from the City's table: R20 lots need a 6 m primary street setback and 50% open space. R30 lots need 4 m and 45% open space. The City notes extra rules may still apply, so check your zoning on its online map first.</p>

<h2>Rural zones: planning approval needed</h2>
<p>In Residential Bushland, Special Rural, Rural Composite, Rural Agriculture, Rural Landscape Interest and Rural Conservation zones, a granny flat is a <strong>discretionary use</strong>. That means you need <strong>planning approval</strong> first. More in <a href="/granny-flat-planning-approval">granny flat planning approval</a>.</p>

<h2>What a planning application needs</h2>
<ul>
<li>The City's application form (pages 8 and 9) and a certificate of title less than 12 months old.</li>
<li>Scaled site plan, elevations and floor plan.</li>
<li>Earthworks details if the land slopes. Fill counts toward height.</li>
<li>Possibly: a BAL assessment in bushfire areas, effluent disposal details, a stormwater plan, a landscaping plan if trees are removed, and crossover details.</li>
</ul>
<p>The legal time limit for a planning decision is 60 to 90 days. The City offers free Duty Planner meetings before you lodge.</p>

<h2>Then the building permit</h2>
<p>After planning approval, lodge your building permit. The time limit is 10 business days for a BA1 or 25 business days for a BA2.</p>
"""

FAQS = [
    ("How big can a granny flat be in Kalamunda?",
     "Up to 70 m² on urban land and 100 m² on rural land. In the Middle Helena catchment it's 70 m², or up to 100 m² with state water department support."),
    ("Do I need planning approval for a granny flat in Kalamunda?",
     "On Residential zoned land, not always: it may be exempt if it meets the R-Codes. In rural and Residential Bushland zones you need planning approval."),
    ("What does a Kalamunda granny flat need inside?",
     "At least one bedroom, a bathroom, a toilet, a kitchen, a laundry and a living area."),
    ("Can I build a granny flat before the main house in Kalamunda?",
     "The City's policy says it must go with a house that's already built or under construction."),
]


def page(S):
    return {"path": "city-of-kalamunda-granny-flat-rules.html", "published": "2026-12-01", "type": "Council guide", "icon": "pin",
            "card": "City of Kalamunda granny flat rules: 70 m² urban and 100 m² rural limits, when you skip planning approval, and what to lodge.",
            "title": "City of Kalamunda Granny Flat Rules (2026)",
            "desc": "City of Kalamunda granny flat (ancillary dwelling) rules: 70 m² urban and 100 m² rural limits, rooms required, R-Code exemption on Residential land, rural zones needing planning approval and what to lodge.",
            "eyebrow": "Council guide", "h1": "City of Kalamunda granny flat rules", "crumb": "Kalamunda granny flats",
            "answer": "<p>In the City of Kalamunda, a granny flat can be up to <strong>70 m²</strong> on urban land and <strong>100 m²</strong> on rural land. On Residential zoned lots it may not need planning approval if it meets the R-Codes. In rural zones you need <strong>planning approval</strong> first.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-size-calculator", "Granny flat size calculator"), ("/granny-flat-planning-approval", "Granny flat planning approval"), ("/granny-flat-parking", "Granny flat parking")],
            "sources": [("Ancillary dwellings information sheet, City of Kalamunda", "https://www.kalamunda.wa.gov.au/building-development/planning/planning-information-sheets-resources/ancillary-dwellings"),
                        ("Local Planning Policy 5 Ancillary Dwelling, City of Kalamunda", "https://www.kalamunda.wa.gov.au/docs/default-source/planningdocs/policies/lpp5.pdf?sfvrsn=c7a6b5d5_16")]}
