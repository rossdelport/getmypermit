BODY = """
<h2>Every carport needs a permit</h2>
<p>The City of Karratha's carports sheet says a building permit is required for <strong>all</strong> carports, attached or freestanding. Because Karratha is in a cyclone area, the carport must be designed for <strong>Region D, Terrain Category 2</strong> winds, and a structural engineer must certify it. Most are steel framed.</p>

<h2>How close to the street and boundaries?</h2>
<ul>
<li><strong>Front:</strong> at least <strong>1.5 m</strong> from the front boundary, with at least <strong>5 m</strong> kept to any current or planned footpath.</li>
<li><strong>Corner block:</strong> at least 1.5 m from the side street. This can drop to nil if a 1.5 m x 1.5 m clear sight line is kept. See <a href="/carport-corner-block">carports on corner blocks</a>.</li>
<li><strong>Side and rear:</strong> 1 m if the carport is 9 m long or less, or 1.5 m if longer.</li>
</ul>
<p>These setbacks assume the carport is no more than <strong>3.5 m</strong> high. The City says side setbacks can sometimes be reduced. Read <a href="/carport-on-boundary">carports on the boundary</a>.</p>

<h2>How big and how high?</h2>
<table>
<tr><th>Type</th><th>Size</th><th>Height</th></tr>
<tr><td>Freestanding</td><td>All outbuildings together up to 10% of the block, max 120 m²</td><td>Walls 2.7 m, ridge 4.5 m</td></tr>
<tr><td>Attached</td><td>House, carport and outbuildings together up to 60% of the site</td><td>Usually 3.5 m max, depending on the side setback</td></tr>
</table>
<p>More on heights in <a href="/carport-height-wa">carport height rules</a>.</p>

<h2>What to lodge</h2>
<ul>
<li>Floor plan and elevations at 1:100 or larger.</li>
<li>Site plan at 1:200 or larger, showing heights and setbacks.</li>
<li>Engineer-certified structural details.</li>
</ul>
<p>The City's sheet was last reviewed in 2014, so check the current rules with Building Services on 9186 8555.</p>
"""

FAQS = [
    ("Do I need a permit for a carport in Karratha?",
     "Yes. The City says every carport needs a building permit."),
    ("How close to the street can a carport be in Karratha?",
     "At least 1.5 m from the front boundary, with 5 m kept to any footpath."),
    ("Does a Karratha carport need an engineer?",
     "Yes. It must be certified for Region D, Terrain Category 2 cyclonic winds."),
    ("How high can a carport be in Karratha?",
     "Usually up to 3.5 m for an attached carport. Freestanding carports allow 2.7 m walls and a 4.5 m ridge."),
]


def page(S):
    return {"path": "city-of-karratha-carport-rules.html", "published": "2026-12-04", "type": "Council guide", "icon": "pin",
            "card": "City of Karratha carport rules: permit for every carport, cyclone engineering, 1.5 m front setback, side setbacks and size limits.",
            "title": "City of Karratha Carport Rules (2026)",
            "desc": "City of Karratha carport rules: building permit and cyclone engineering for all carports, 1.5 m front setback with 5 m to footpaths, corner truncations, 1 m or 1.5 m side setbacks and height limits.",
            "eyebrow": "Council guide", "h1": "City of Karratha carport rules", "crumb": "Karratha carport rules",
            "answer": "<p>In the City of Karratha, <strong>every</strong> carport needs a building permit and an engineer's design for cyclonic winds. It must be at least <strong>1.5 m</strong> from the front boundary (with 5 m to any footpath), and <strong>1 m</strong> from side boundaries if 9 m long or less.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-corner-block", "Carport on a corner block"), ("/carport-on-boundary", "Carport on the boundary"), ("/carport-height-wa", "Carport height WA")],
            "sources": [("Carports information sheet BS-0013, City of Karratha", "https://www.karratha.wa.gov.au/sites/default/files/uploads/BS-0013%20Carports.pdf")]}
