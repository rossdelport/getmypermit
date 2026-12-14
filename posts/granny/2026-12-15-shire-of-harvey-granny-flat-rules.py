BODY = """
<h2>What counts as a granny flat?</h2>
<p>The Shire of Harvey calls it an ancillary dwelling: a self-contained second home (Class 1a) on the same site as the main house. It can be attached, built into the house or separate.</p>

<h2>Do I need approval?</h2>
<ul>
<li><strong>Building permit:</strong> always. Every granny flat needs one.</li>
<li><strong>Development approval:</strong> needed in Residential zones if it doesn't meet the R-Codes deemed-to-comply rules, or in other zones if it doesn't meet Local Planning Scheme No. 2.</li>
<li><strong>Septic approval:</strong> may be needed.</li>
</ul>
<p>Get any planning and septic approvals first, then lodge the building permit. Email shire@harvey.wa.gov.au or call 08 9729 0300 to check. More in <a href="/granny-flat-no-planning-approval">granny flats without planning approval</a>.</p>

<h2>How big can it be?</h2>
<table>
<tr><th>Zone</th><th>Maximum size</th></tr>
<tr><td>Residential</td><td><strong>70 m²</strong></td></tr>
<tr><td>Rural and Priority Agriculture</td><td><strong>120 m²</strong></td></tr>
</table>
<p>Both limits leave out verandahs, garages and carports.</p>

<h2>Setbacks</h2>
<ul>
<li><strong>Residential:</strong> generally not allowed in the front yard. Front and corner setbacks follow the R-Codes for your density code. Side and rear setbacks depend on wall length and height. You can apply for a variation. See <a href="/granny-flat-setbacks-wa">granny flat setbacks in WA</a>.</li>
<li><strong>Rural Residential:</strong> 20 m front and rear, 10 m sides.</li>
<li><strong>Rural and Priority Agriculture:</strong> 20 m from all boundaries.</li>
</ul>
<p>To build closer on rural-type lots, a development application must be approved before the building permit is assessed.</p>

<h2>Fire and bushfire rules</h2>
<p>Granny flats must meet the fire separation rules in the national building code. On bushfire prone land, you need a BAL report from an accredited assessor, and the result sets extra building requirements.</p>

<h2>Owner-builders and timeframes</h2>
<p>You can build it yourself, but work over <strong>$20,000</strong> needs an owner-builder certificate or a registered builder. Certified (BA1) applications take up to <strong>10</strong> working days, uncertified (BA2) up to <strong>25</strong>. Also see <a href="/granny-flat-parking">granny flat parking</a>.</p>
"""

FAQS = [
    ("Does a granny flat need a building permit in Harvey?",
     "Yes. The Shire says all ancillary dwellings need a building permit."),
    ("How big can a granny flat be in the Shire of Harvey?",
     "70 m² in Residential zones and 120 m² in Rural and Priority Agriculture zones, not counting verandahs, garages and carports."),
    ("How far from the boundary must a rural granny flat be in Harvey?",
     "Rural Residential: 20 m front and rear, 10 m sides. Rural and Priority Agriculture: 20 m from all boundaries."),
    ("Can I owner-build a granny flat in Harvey?",
     "Yes, but work over $20,000 needs an owner-builder certificate before the permit can be issued."),
]


def page(S):
    return {"path": "shire-of-harvey-granny-flat-rules.html", "published": "2026-12-15", "type": "Council guide", "icon": "pin",
            "card": "Shire of Harvey granny flat rules: 70 m² and 120 m² limits, rural setbacks, approvals and owner-building.",
            "title": "Shire of Harvey Granny Flat Rules (2026)",
            "desc": "Shire of Harvey granny flat rules: building permit always needed, when planning and septic approval apply, 70 m² and 120 m² size limits, setbacks by zone, bushfire and owner-builders.",
            "eyebrow": "Council guide", "h1": "Shire of Harvey granny flat rules", "crumb": "Harvey granny flats",
            "answer": "<p>In the Shire of Harvey, every granny flat needs a building permit. It can be up to <strong>70 m²</strong> in Residential zones and <strong>120 m²</strong> in Rural and Priority Agriculture zones. Planning approval is needed if it doesn't meet the R-Codes or the local scheme.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flats without planning approval"), ("/granny-flat-setbacks-wa", "Granny flat setbacks in WA"), ("/granny-flat-parking", "Granny flat parking")],
            "sources": [("Building Information Sheet: Ancillary Dwelling (Granny Flat), Shire of Harvey", "https://www.harvey.wa.gov.au/wp-content/uploads/2026/08/Ancillary-Dwelling.pdf")]}
