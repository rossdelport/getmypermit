BODY = """
<h2>Patio, verandah or pergola?</h2>
<p>The Shire of Harvey uses these meanings:</p>
<ul>
<li><strong>Patio:</strong> an open structure with a waterproof roof, attached or freestanding.</li>
<li><strong>Verandah:</strong> a roofed open platform attached to the house.</li>
<li><strong>Pergola:</strong> an open frame covered with material that lets water through, or opening louvres.</li>
</ul>
<p>More in <a href="/pergola-vs-patio">pergola vs patio</a>.</p>

<h2>When you need a permit</h2>
<table>
<tr><th>Structure</th><th>Permit needed if</th></tr>
<tr><td>Patio</td><td>Not freestanding, <strong>or</strong> over 10 m², <strong>or</strong> over 2.4 m high</td></tr>
<tr><td>Pergola</td><td>Not attached to a house, <strong>or</strong> over 20 m², <strong>or</strong> over 2.4 m high</td></tr>
</table>
<p>So an attached patio always needs a permit. Not sure? Ask the Shire's building team on 08 9729 0300.</p>

<h2>Setbacks on residential blocks</h2>
<ul>
<li>Front: no closer to the street than the R-Codes setback for your density code. Corner lots follow the same table for the side street.</li>
<li>Side and rear: as set by the R-Codes.</li>
<li>Fire separation: patios must be at least <strong>900 mm</strong> from side and rear boundaries, unless a performance solution allows posts and roof on the boundary. See <a href="/patio-on-boundary-wa">patios on the boundary</a>.</li>
<li>Keep the R-Codes minimum open space. A patio open on two sides, up to 50 m² or 10% of the site (whichever is less), counts as open space.</li>
</ul>

<h2>Bushfire areas</h2>
<p>More than <strong>6 m</strong> from the house, no bushfire building rules apply. Within 6 m of a house built after April 2016, it must meet the property's BAL. For older houses, the Shire decides case by case.</p>

<h2>Rural blocks</h2>
<p>In Rural Residential, Rural and Priority Agriculture zones, there are no size or height limits for domestic structures linked to a house.</p>

<h2>Timeframes and builders</h2>
<p>Certified (BA1) applications take up to <strong>10 working days</strong>, uncertified (BA2) up to <strong>25</strong>. Owner-builders can build patios, and the Shire's sheet says owner-builder approval is needed over $50,000. Our <a href="/patio-plans-for-council">patio plans guide</a> covers the drawings.</p>
"""

FAQS = [
    ("Do I need a permit for a patio in the Shire of Harvey?",
     "Yes if it's attached to the house, over 10 m² or over 2.4 m high."),
    ("Do I need a permit for a pergola in Harvey?",
     "Yes if it isn't attached to a house, covers over 20 m² or is over 2.4 m high."),
    ("How close to the boundary can a patio be in Harvey?",
     "At least 900 mm from side and rear boundaries for fire separation, unless a performance solution allows less."),
    ("Are there size limits for patios on rural blocks in Harvey?",
     "No. In Rural Residential, Rural and Priority Agriculture zones there are no size or height limits for domestic structures linked to a house."),
]


def page(S):
    return {"path": "shire-of-harvey-patio-rules.html", "published": "2026-12-15", "type": "Council guide", "icon": "pin",
            "card": "Shire of Harvey patio rules: when patios and pergolas need a permit, 900 mm setbacks, bushfire and rural rules.",
            "title": "Shire of Harvey Patio Rules (2026)",
            "desc": "Shire of Harvey patio, verandah and pergola rules: permit triggers, the 10 m² and 20 m² limits, 900 mm boundary setback, open space, bushfire rules and rural blocks.",
            "eyebrow": "Council guide", "h1": "Shire of Harvey patio rules", "crumb": "Harvey patio rules",
            "answer": "<p>In the Shire of Harvey, a patio needs a building permit if it's attached to the house, over <strong>10 m²</strong> or over 2.4 m high. A pergola needs one if it's not attached, over <strong>20 m²</strong> or over 2.4 m. Patios must usually be <strong>900 mm</strong> from side and rear boundaries.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/patio-on-boundary-wa", "Patios on the boundary"), ("/patio-plans-for-council", "Patio plans for council")],
            "sources": [("Building Information Sheet: Patios, Verandahs and Pergolas, Shire of Harvey", "https://www.harvey.wa.gov.au/wp-content/uploads/2026/07/Verandahs-Patios-and-Pergolas.pdf")]}
