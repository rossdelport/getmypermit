BODY = """
<h2>When a shed doesn't need planning approval</h2>
<p>On residential land (single houses R2 to R40, or grouped dwellings R2 to R25), the City of Kalamunda says a shed doesn't need a development application if it has:</p>
<ul>
<li>Walls no higher than <strong>2.4 m</strong>.</li>
<li>A ridge no higher than <strong>4.2 m</strong>.</li>
<li>A combined floor area of all sheds on the lot of <strong>60 m²</strong> or less.</li>
<li>Enough open space and outdoor living area left, and R-Code street and boundary setbacks.</li>
</ul>
<p>Sheds on rural land <strong>always</strong> need a development application. A building permit is a separate step either way. Try our <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Bigger sheds under Local Planning Policy 15</h2>
<p>On larger lots, Kalamunda's LPP 15 sets what it will usually accept with a development application:</p>
<table>
<tr><th>Zone</th><th>Single shed</th><th>All sheds</th><th>Wall / ridge</th></tr>
<tr><td>Residential R10, lot under 1,000 m²</td><td>60 m²</td><td>75 m²</td><td>3.0 / 4.2 m</td></tr>
<tr><td>Residential R10, lot over 1,000 m²</td><td>90 m²</td><td>90 m²</td><td>3.0 / 4.2 m</td></tr>
<tr><td>Residential R5</td><td>90 m²</td><td>150 m²</td><td>3.0 / 4.2 m</td></tr>
<tr><td>Residential Bushland R2.5</td><td>120 m²</td><td>180 m²</td><td>4.0 / 4.8 m</td></tr>
<tr><td>Special Rural</td><td>150 m²</td><td>200 m²</td><td>4.0 / 4.8 m</td></tr>
<tr><td>Rural Composite / Conservation</td><td>150 m²</td><td>300 m²</td><td>5.0 / 5.8 m</td></tr>
<tr><td>Rural Landscape Interest / Agriculture</td><td>180 m²</td><td>300 m²</td><td>5.0 / 5.8 m</td></tr>
</table>
<p>Bigger may be supported with a cover letter explaining why. See <a href="/rural-shed-approval">rural shed approval</a>.</p>

<h2>Bushfire areas</h2>
<p>A shed within 6 m of a house must be built to the bushfire standard (AS 3959) if the house was built in 2015 or later, or the shed work is over $20,000.</p>

<h2>What a development application needs</h2>
<ul>
<li>Pages 8 and 9 of the City's form and a Certificate of Title less than 12 months old.</li>
<li>A scaled site plan and elevations. A survey may be needed on sloping land, and fill counts toward height.</li>
<li>Extra details if you're in a drinking water area, clearing trees, or changing drainage or a crossover.</li>
</ul>
<p>Email it to enquiries@kalamunda.wa.gov.au. Planning takes 60 to 90 days. After that, the building permit takes 10 business days (BA1) or 25 (BA2). The City offers free Duty Planner meetings. Our <a href="/shed-permit-checklist">shed permit checklist</a> helps.</p>
"""

FAQS = [
    ("How big can a shed be in Kalamunda without planning approval?",
     "On residential land, up to 60 m² in total, with walls up to 2.4 m and a ridge up to 4.2 m, if setbacks are met."),
    ("Do rural sheds in Kalamunda need planning approval?",
     "Yes. The City says a development application is always required for a shed on rural zoned land."),
    ("Does a Kalamunda shed need to meet bushfire rules?",
     "If it's within 6 m of a house built in 2015 or later, or the work is over $20,000, it must meet AS 3959."),
    ("How long does a shed approval take in Kalamunda?",
     "Planning takes 60 to 90 days if needed, then 10 or 25 business days for the building permit."),
]


def page(S):
    return {"path": "city-of-kalamunda-shed-rules.html", "published": "2026-12-09", "type": "Council guide", "icon": "pin",
            "card": "City of Kalamunda shed rules: 60 m² residential limit, LPP 15 sizes for rural lots, bushfire rules and what to lodge.",
            "title": "City of Kalamunda Shed Rules (2026)",
            "desc": "City of Kalamunda shed rules: when a shed needs planning approval, the 60 m² and 2.4 m residential limits, LPP 15 sizes for rural and large lots, bushfire rules and how to apply.",
            "eyebrow": "Council guide", "h1": "City of Kalamunda shed rules", "crumb": "Kalamunda shed rules",
            "answer": "<p>In the City of Kalamunda, a shed on residential land skips planning approval if all sheds total <strong>60 m²</strong> or less, walls are under <strong>2.4 m</strong> and the ridge under 4.2 m. Sheds on rural land always need a development application. A building permit is also needed.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/rural-shed-approval", "Rural shed approval")],
            "sources": [("Outbuildings information sheet, City of Kalamunda", "https://www.kalamunda.wa.gov.au/building-development/planning/planning-information-sheets-resources/outbuildings"),
                        ("Local Planning Policy 15: Outbuildings and Sea Containers, City of Kalamunda", "https://www.kalamunda.wa.gov.au/docs/default-source/planningdocs/policies/lpp15.pdf?sfvrsn=fd633a9d_20")]}
