BODY = """
<h2>What counts as a carport in Toodyay?</h2>
<p>The Shire of Toodyay defines a carport as a roofed, open structure, freestanding or attached to the house, <strong>without a garage door</strong>, unless the door is see-through enough to meet "visual permeability". A solid door makes it a garage. Read <a href="/carport-vs-garage">carport vs garage</a>.</p>

<h2>Does it need a building permit?</h2>
<table>
<tr><th>Carport type</th><th>Permit?</th></tr>
<tr><td>Attached to the house</td><td>Always</td></tr>
<tr><td>Freestanding, over 10 m² or over 2.4 m high</td><td>Yes</td></tr>
<tr><td>Freestanding, 10 m² or less and 2.4 m or lower</td><td>No (outside wind regions C and D)</td></tr>
</table>
<p>A single car space is bigger than 10 m², so nearly every real carport needs a permit. The Shire notes it's in wind region A. Even exempt structures must meet building standards and planning conditions. See <a href="/attached-vs-freestanding-carport">attached vs freestanding carports</a>.</p>

<h2>What to lodge</h2>
<ul>
<li>A BA1 (certified) or BA2 (uncertified) form, signed by all owners.</li>
<li>An accurate cost estimate including GST.</li>
<li>Registered builder details for work over $20,000, or owner-builder approval.</li>
<li>Planning approval if needed, and a BAL report if the block is bushfire prone.</li>
<li>A geotechnical report or engineer-certified site classification.</li>
<li>A site plan at 1:200: street names, lot number, boundaries, existing and new structures, levels, setbacks, stormwater, sewer or septic, and a north point. Our <a href="/carport-site-plan">carport site plan guide</a> helps.</li>
<li>Elevations at 1:100 or larger with ground level, floor level and roof pitch.</li>
<li>Structural engineering signed by a registered engineer, with footing and slab details, member sizes, spans and fixings. Attached carports also need connection details.</li>
</ul>
<p>Fees must be paid before the permit is issued, so check the Shire's current schedule. Lodge in person or email records@toodyay.wa.gov.au.</p>
"""

FAQS = [
    ("Does a carport need a permit in Toodyay?",
     "Almost always. Attached carports always do, and freestanding ones are only exempt if 10 m² or less and no higher than 2.4 m."),
    ("Can a Toodyay carport have a door?",
     "Only if the door meets visual permeability. A solid garage door makes it a garage."),
    ("Does a Toodyay carport need engineering?",
     "Yes. The Shire asks for structural engineering signed by a registered engineer, including footings, spans and fixings."),
    ("How do I lodge a carport application in Toodyay?",
     "In person at the Shire or by email to records@toodyay.wa.gov.au."),
]


def page(S):
    return {"path": "shire-of-toodyay-carport-rules.html", "published": "2026-12-13", "type": "Council guide", "icon": "pin",
            "card": "Shire of Toodyay carport rules: attached carports always need a permit, the door rule and the full checklist.",
            "title": "Shire of Toodyay Carport Rules (2026)",
            "desc": "Shire of Toodyay carport rules: when a carport needs a building permit, the garage door rule, the 10 m² exemption, engineering and what to lodge.",
            "eyebrow": "Council guide", "h1": "Shire of Toodyay carport rules", "crumb": "Toodyay carport rules",
            "answer": "<p>In the Shire of Toodyay, an attached carport <strong>always</strong> needs a building permit. A freestanding one is only exempt if it's <strong>10 m²</strong> or less and no higher than 2.4 m. A carport can't have a solid garage door, or it becomes a garage.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-vs-garage", "Carport vs garage"), ("/attached-vs-freestanding-carport", "Attached vs freestanding carports"), ("/carport-site-plan", "Carport site plan")],
            "sources": [("Carports, patios and verandahs, Shire of Toodyay", "https://www.toodyay.wa.gov.au/plan-develop-build/building/carports-patios-and-verandahs.aspx"),
                        ("Information Sheet: Patios, Verandahs, Carports, Pergolas and Shade Sails, Shire of Toodyay", "https://www.toodyay.wa.gov.au/documents/536/information-sheet-patios-verandahs-carports-pergolas-and-shade-sails")]}
