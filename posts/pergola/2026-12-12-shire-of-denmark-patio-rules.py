BODY = """
<h2>Patio, verandah or pergola?</h2>
<p>The Shire of Denmark's August 2026 information sheet uses these meanings:</p>
<ul>
<li>A <strong>verandah or patio</strong> has a roof, is attached to a building and is open on at least one side.</li>
<li>A <strong>pergola</strong> is an open structure with no roof, although it can have an open-weave, permeable cover.</li>
</ul>
<p>See <a href="/pergola-vs-patio">pergola vs patio</a> for the difference in plain terms.</p>

<h2>What needs a building permit</h2>
<table>
<tr><th>Structure</th><th>Permit?</th></tr>
<tr><td>Verandah or patio</td><td>Yes</td></tr>
<tr><td>Pergola attached to the house</td><td>Yes</td></tr>
<tr><td>Pergola for a house, up to 20 m², up to 2.4 m high, not in wind region C or D</td><td>No</td></tr>
<tr><td>Freestanding roofed structure up to 10 m², up to 2.4 m high, not in wind region C or D</td><td>No</td></tr>
</table>
<p>The exemption only applies if <strong>every</strong> condition is met. Adding walls, screens or a solid roof can turn a pergola into a patio, so check before you change it. Read <a href="/roof-on-pergola-approval">adding a roof to a pergola</a> and <a href="/enclose-a-patio-approval">enclosing a patio</a>.</p>

<h2>Planning still matters</h2>
<p>No building permit doesn't mean no planning approval. Setbacks, zoning, heritage and bushfire rules may still apply. If the site is bushfire prone, extra assessment and building rules may apply.</p>

<h2>What to lodge</h2>
<ul>
<li>A BA1 or BA2 form and an accurate cost estimate, including GST.</li>
<li>Planning approval, or proof it isn't needed.</li>
<li>A site plan (about 1:200) and elevations (about 1:100 on A3), plus a floor plan and cross-section.</li>
<li>Structural details: posts, beams, rafters, footings, roof pitch and materials.</li>
<li>Stormwater details, and how it connects to the house if attached.</li>
<li>Builder or owner-builder details if the work is $50,000 or more.</li>
</ul>
<p>A CTF levy of 0.2% applies to work over $100,000. Check the Shire's current fee schedule, then call Development Services on (08) 9848 0300.</p>
"""

FAQS = [
    ("Does a patio need a building permit in Denmark?",
     "Yes. The Shire's sheet says a verandah or patio requires a building permit."),
    ("How big can a pergola be in Denmark without a permit?",
     "Up to 20 m² and 2.4 m high, if it's for a house, not in wind region C or D, and not attached."),
    ("Do I need a registered builder for a patio in Denmark?",
     "Generally only if the work is valued at $50,000 or more. Below that, a builder or owner-builder approval isn't usually needed."),
    ("Does a permit-exempt pergola still need planning approval in Denmark?",
     "It might. Setbacks, zoning, heritage and bushfire rules can still apply even when no building permit is needed."),
]


def page(S):
    return {"path": "shire-of-denmark-patio-rules.html", "published": "2026-12-12", "type": "Council guide", "icon": "pin",
            "card": "Shire of Denmark patio rules: patios always need a permit, the 20 m² pergola exemption and what to lodge.",
            "title": "Shire of Denmark Patio Rules (2026)",
            "desc": "Shire of Denmark patio and pergola rules: when a building permit is needed, the 20 m² pergola and 10 m² freestanding exemptions, planning, the $50,000 builder rule and what to lodge.",
            "eyebrow": "Council guide", "h1": "Shire of Denmark patio rules", "crumb": "Denmark patio rules",
            "answer": "<p>In the Shire of Denmark, a verandah or patio always needs a building permit. An unroofed pergola for a house is exempt if it's up to <strong>20 m²</strong> and 2.4 m high and not attached. Planning rules may still apply either way.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/roof-on-pergola-approval", "Adding a roof to a pergola"), ("/enclose-a-patio-approval", "Enclosing a patio")],
            "sources": [("Building Information Sheet: Carport, Verandah/Patio & Pergola, Shire of Denmark", "https://www.denmark.wa.gov.au/documents/11819/building-information-sheet-carport-patio-pergola")]}
