BODY = """
<h2>Patio, pergola or shade sail?</h2>
<p>The Shire of Toodyay uses these meanings:</p>
<ul>
<li>A <strong>patio or verandah</strong> is an open-framed structure attached to the house with a solid roof.</li>
<li>A <strong>pergola</strong> has no roof, but can be covered with open-weave material like shade cloth. Give it a solid roof and it becomes a patio.</li>
<li>A <strong>shade sail</strong> that lets water through counts as a pergola. One that doesn't counts as a patio.</li>
<li>A <strong>gazebo</strong> is a freestanding covered frame, often with screened walls.</li>
</ul>
<p>More in <a href="/pergola-vs-patio">pergola vs patio</a>.</p>

<h2>When you don't need a building permit</h2>
<table>
<tr><th>Structure</th><th>Exempt only if</th></tr>
<tr><td>Attached patio or verandah</td><td>Never exempt, always needs a permit</td></tr>
<tr><td>Freestanding patio</td><td>No more than 2.4 m high and 10 m² in total</td></tr>
<tr><td>Pergola or shade sail</td><td>No more than 2.4 m high and 20 m² in total</td></tr>
</table>
<p>Exemptions also require the site to be outside wind regions C and D. The Shire says it's in wind region A. Exempt work must still meet building standards and any planning conditions. See <a href="/shade-sail-approval-wa">shade sail approval</a>.</p>

<h2>What to lodge</h2>
<ul>
<li>A BA1 or BA2 form signed by <strong>all owners</strong>, and a cost estimate including GST.</li>
<li>Registered builder details for work over $20,000, or owner-builder approval.</li>
<li>Planning approval and a BAL report, if needed.</li>
<li>A geotechnical report or engineer-certified site classification.</li>
<li>A site plan at 1:200 with levels, setbacks, stormwater, sewer or septic, retaining walls and a north point.</li>
<li>Elevations at 1:100 or larger, showing ground and floor levels and roof pitch.</li>
<li>Engineering signed by a registered structural engineer, including footings, member sizes, spans, fixings and the standards used.</li>
</ul>
<p>Our <a href="/patio-plans-for-council">patio plans for council</a> guide shows what good plans look like. All fees must be paid before the permit is issued; check the Shire's current fee schedule. Lodge in person or by email to records@toodyay.wa.gov.au.</p>
"""

FAQS = [
    ("Does an attached patio need a permit in Toodyay?",
     "Yes. The Shire says attached patios and verandahs always need a building permit."),
    ("How big can a pergola be in Toodyay without a permit?",
     "No more than 20 m² in total and 2.4 m high, outside wind regions C and D."),
    ("Is a shade sail a patio or a pergola in Toodyay?",
     "A water-permeable shade sail is treated as a pergola. A waterproof one is treated as a patio."),
    ("Who has to sign a Toodyay patio application?",
     "The BA1 or BA2 form must be signed by all owners of the property."),
]


def page(S):
    return {"path": "shire-of-toodyay-patio-rules.html", "published": "2026-12-13", "type": "Council guide", "icon": "pin",
            "card": "Shire of Toodyay patio rules: attached patios always need a permit, 10 m² and 20 m² exemptions and what to lodge.",
            "title": "Shire of Toodyay Patio Rules (2026)",
            "desc": "Shire of Toodyay patio, pergola and shade sail rules: when a building permit is needed, the 10 m² and 20 m² exemptions, definitions and the full application checklist.",
            "eyebrow": "Council guide", "h1": "Shire of Toodyay patio rules", "crumb": "Toodyay patio rules",
            "answer": "<p>In the Shire of Toodyay, an attached patio or verandah <strong>always</strong> needs a building permit. A freestanding patio is exempt up to <strong>10 m²</strong> and 2.4 m high, and a pergola or permeable shade sail up to <strong>20 m²</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/shade-sail-approval-wa", "Shade sail approval"), ("/patio-plans-for-council", "Patio plans for council")],
            "sources": [("Information Sheet: Patios, Verandahs, Carports, Pergolas and Shade Sails, Shire of Toodyay", "https://www.toodyay.wa.gov.au/documents/536/information-sheet-patios-verandahs-carports-pergolas-and-shade-sails"),
                        ("Carports, patios and verandahs, Shire of Toodyay", "https://www.toodyay.wa.gov.au/plan-develop-build/building/carports-patios-and-verandahs.aspx")]}
