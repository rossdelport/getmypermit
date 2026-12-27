BODY = """
<h2>Do you need a building permit for a carport?</h2>
<p>Almost always. Only very small structures are exempt under the Building Regulations 2012. The Shire of Esperance will confirm in writing if you send its Exempt Building Work Request form with plans. See <a href="/carport-size-without-approval">carport size without approval</a>.</p>

<h2>When a carport counts as a shed</h2>
<p>This catches people out. The Shire's Outbuildings policy says a <strong>carport attached to a shed</strong> counts as part of the outbuilding. So its area adds to your shed total:</p>
<ul>
<li>Without planning approval, total outbuildings can be up to <strong>10% of your lot or 100 m&sup2;</strong>, whichever is smaller, with walls up to 3.0 m and a ridge up to 4.2 m.</li>
<li>Rural residential lots can have up to 200 m&sup2; with planning approval.</li>
</ul>
<p>A carport attached to the house, or freestanding, is checked against the R-Codes instead. If it's in front of the house, check your setback with the <a href="/front-setback-carport-calculator">front setback calculator</a>. If your carport needs planning approval, it must be issued before the Shire accepts your building application.</p>

<h2>What to include in your application</h2>
<p>The Shire's Sheds, Carports and Patios checklist asks for:</p>
<ul>
<li>A BA1 or BA2 form and your planning approval number, if any.</li>
<li>A scaled site plan with boundary distances, existing buildings, septic tanks, leach drains and spot levels. See the <a href="/carport-site-plan">carport site plan guide</a>.</li>
<li>Elevations with roof pitch and heights, and footing and post details.</li>
<li>A minimum N3 wind rating, and engineering certification for steel frames.</li>
<li>Stormwater details.</li>
</ul>

<h2>Distances to watch</h2>
<ul>
<li>Footings at least <strong>1.2 m from a septic tank</strong> and <strong>1.8 m from soak wells or leach drains</strong>.</li>
<li>Fire separation may be needed within <strong>900 mm of a boundary</strong>.</li>
<li>Corrosion-resistant fixings within 1 km of the ocean.</li>
<li>A BA20 form signed by your neighbour if the work affects their land.</li>
</ul>
<p>Uncertified permits take up to 25 business days, certified up to 10. Building Services: (08) 9071 0676. Councils vary, so check your lot.</p>
"""

FAQS = [
    ("Do I need a permit for a carport in Esperance?",
     "Almost always. Only very small structures are exempt from a building permit."),
    ("Does a carport count as a shed in Esperance?",
     "A carport attached to a shed counts as part of the outbuilding, so its area adds to your shed total."),
    ("Can a carport be near the boundary in Esperance?",
     "Yes, but fire separation may be needed within 900 mm of a boundary, and a BA20 if it affects the neighbour's land."),
    ("How far must a carport be from a septic system in Esperance?",
     "Footings at least 1.2 m from a septic tank and 1.8 m from soak wells or leach drains."),
]


def page(S):
    return {"path": "shire-of-esperance-carport-rules.html", "published": "2026-12-28", "type": "Council guide", "icon": "pin",
            "card": "Shire of Esperance carport rules: permits, carports attached to sheds, checklist and distances.",
            "title": "Shire of Esperance Carport Rules (2026)",
            "desc": "Shire of Esperance carport rules: building permits, carports attached to sheds counted as outbuildings, the Shire's checklist, N3 wind rating, septic and boundary distances.",
            "eyebrow": "Council guide", "h1": "Shire of Esperance carport rules", "crumb": "Esperance carports",
            "answer": "<p>In the Shire of Esperance, almost every carport needs a <strong>building permit</strong>. A carport attached to a shed counts toward the shed limit of <strong>10% of your lot or 100 m&sup2;</strong>. Keep footings 1.2 m from septic tanks and 1.8 m from leach drains.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-size-without-approval", "Carport size without approval"), ("/front-setback-carport-calculator", "Front setback calculator"), ("/carport-site-plan", "Carport site plan")],
            "sources": [("Local Planning Policy: Outbuildings, Shire of Esperance", "https://www.esperance.wa.gov.au/documents/1477/outbuildings"),
                        ("Carports, Patios and Sheds Checklist, Shire of Esperance", "https://www.esperance.wa.gov.au/documents/1551/carports-patios-and-sheds-checklist")]}
