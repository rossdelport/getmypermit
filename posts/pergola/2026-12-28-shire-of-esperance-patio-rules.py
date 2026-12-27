BODY = """
<h2>Do you need a building permit for a patio?</h2>
<p>Most patios do. Some minor work is exempt under the Building Regulations 2012. If you're unsure, the Shire of Esperance will give you a written answer if you send its Exempt Building Work Request form with plans. See <a href="/pergola-vs-patio">pergola vs patio</a>.</p>

<h2>Planning approval</h2>
<p>The Shire lists patios among the projects that may need planning (development) approval. In residential areas, patios are checked against the R-Codes, so setbacks and open space matter. If your patio needs planning approval, it must be issued before the Shire will accept your building application. Call Planning Services on (08) 9071 0676 to check. See <a href="/patio-on-boundary-wa">patios on the boundary</a>.</p>

<h2>What the Shire's checklist asks for</h2>
<p>The Shire's Sheds, Carports and Patios checklist (reviewed January 2025) asks for:</p>
<ul>
<li>A BA1 or BA2 form, plus your planning approval number if you have one.</li>
<li>Plans drawn to scale with a title block, including a site plan showing distances to boundaries and buildings, and spot levels.</li>
<li>Elevations with roof pitch and heights.</li>
<li>Footing and post details, with post uplift calculations for timber patios.</li>
<li>Details of how the patio connects to your house.</li>
<li>A minimum <strong>N3 wind rating</strong>, or calculations for a lower one.</li>
<li>Engineering certification for steel frames.</li>
<li>Gutters, downpipes and where the stormwater goes.</li>
</ul>

<h2>Esperance-specific traps</h2>
<ul>
<li><strong>Septic:</strong> footings must be at least <strong>1.2 m from septic tanks</strong> and <strong>1.8 m from soak wells or leach drains</strong>.</li>
<li><strong>Near the coast:</strong> within 1 km of the ocean you need corrosion-resistant fixings.</li>
<li><strong>Bushfire:</strong> bushfire resistant building may be needed in a bushfire prone area within 6 m of the house.</li>
<li><strong>Boundary:</strong> fire separation may be needed within 900 mm of a boundary, and a BA20 form if your work affects a neighbour's land.</li>
</ul>
<p>Uncertified permits take up to 25 business days. Councils vary, so check your lot. See <a href="/patio-plans-for-council">patio plans for council</a>.</p>
"""

FAQS = [
    ("Do I need a permit for a patio in Esperance?",
     "Most patios need a building permit. The Shire can confirm in writing if yours is exempt."),
    ("How far must a patio be from a septic tank in Esperance?",
     "Footings must be at least 1.2 m from a septic tank and 1.8 m from soak wells or leach drains."),
    ("What wind rating does a patio need in Esperance?",
     "The Shire's checklist asks for a minimum N3 rating, or calculations for a lower one."),
    ("How long does a patio permit take in Esperance?",
     "Up to 25 business days for an uncertified application, or 10 for a certified one."),
]


def page(S):
    return {"path": "shire-of-esperance-patio-rules.html", "published": "2026-12-28", "type": "Council guide", "icon": "pin",
            "card": "Shire of Esperance patio rules: permits, planning, checklist, septic and coastal rules.",
            "title": "Shire of Esperance Patio Rules (2026)",
            "desc": "Shire of Esperance patio rules: building permits, planning approval first, what the Shire's checklist needs, N3 wind rating, septic distances and coastal fixings.",
            "eyebrow": "Council guide", "h1": "Shire of Esperance patio rules", "crumb": "Esperance patios",
            "answer": "<p>In the Shire of Esperance, most patios need a <strong>building permit</strong>, and some need planning approval first. Footings must be <strong>1.2 m from septic tanks</strong> and <strong>1.8 m from leach drains</strong>, with an N3 wind rating and coastal-grade fixings within 1 km of the ocean.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/patio-on-boundary-wa", "Patios on the boundary"), ("/patio-plans-for-council", "Patio plans for council")],
            "sources": [("Carports, Patios and Sheds Checklist, Shire of Esperance", "https://www.esperance.wa.gov.au/documents/1551/carports-patios-and-sheds-checklist"),
                        ("Applications for Building Approvals, Shire of Esperance", "https://www.esperance.wa.gov.au/develop/building/applications-for-building-approvals.aspx")]}
