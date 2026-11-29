
BODY = """
<h2>When a deck needs a permit</h2>
<p>The Town of Bassendean says you need a building permit to build a new deck or change an existing one. A deck is usually exempt if <strong>all</strong> of these are true:</p>
<ul>
<li>no part of it sits more than <strong>500 mm</strong> above the ground right below it,</li>
<li>it's no more than <strong>20 m²</strong> in area, and</li>
<li>the property isn't in a heritage area.</li>
</ul>
<p>So a big low deck, or a small deck that's high off the ground, needs a permit. See <a href="/deck-height-rules">deck height rules</a>.</p>

<h2>Retaining walls under the deck</h2>
<p>Retaining walls are covered by the same sheet. A wall up to <strong>500 mm</strong> high that doesn't hold up another building's footings is usually exempt. Anything else needs a permit.</p>

<h2>Exempt still means it must be built right</h2>
<p>The Town reminds owners that exempt decks still have to meet the building standards. If you're not sure, check with the Town before you start.</p>

<h2>What to lodge</h2>
<ul>
<li>A BA1 (a private building surveyor certifies it) or a BA2 (the Town does).</li>
<li>Plans: usually a site plan, elevations and sections.</li>
<li>Structural details from a registered engineer.</li>
<li>Neighbour consent (BA20 or BA20A) if you'll remove a shared fence, go onto their land, build over the line or dig near their boundary.</li>
</ul>
<p>The Town prefers you email it to mail@bassendean.wa.gov.au. It must reply within <strong>10 business days</strong> for a BA1 or <strong>25</strong> for a BA2.</p>

<h2>Council fees</h2>
<p>The Town's sheet lists a BA1 fee of <strong>$121</strong> for work under $50,000, a combined BA2 fee of <strong>$121</strong> under $34,375, and a Building Services Levy of <strong>$61.65</strong> under $45,000. For more on costs, see <a href="/deck-permit-cost">deck permit cost</a>.</p>

<h2>Adding a roof</h2>
<p>If you put a pergola or patio roof over the deck, that's a separate structure with its own rules. A pergola on a house is usually exempt up to 20 m² and 2.4 m high in Bassendean. See <a href="/pergola-vs-patio">pergola vs patio</a>.</p>
"""

FAQS = [
    ("Do I need a permit for a deck in Bassendean?",
     "Not if no part is more than 500 mm above the ground below, it's 20 m² or less, and it's not in a heritage area. Otherwise yes."),
    ("Does a retaining wall need a permit in Bassendean?",
     "Not if it's 500 mm or lower and doesn't support another building's footings."),
    ("How long does a Bassendean deck permit take?",
     "Up to 10 business days for a certified BA1 and 25 business days for a BA2."),
    ("How do I lodge a deck application in Bassendean?",
     "The Town prefers email to mail@bassendean.wa.gov.au. Paper is accepted but slower."),
]


def page(S):
    return {"path": "town-of-bassendean-deck-rules.html", "published": "2026-11-30", "type": "Council guide", "icon": "pin",
            "card": "Town of Bassendean deck rules: the 500 mm height and 20 m² exemption, retaining walls, what to lodge and the Town's fees.",
            "title": "Town of Bassendean Deck Rules (2026)",
            "desc": "Town of Bassendean deck rules: when a deck is exempt (500 mm high, 20 m², not heritage), retaining walls, what to lodge, BA1 and BA2 timeframes and the Town's fees.",
            "eyebrow": "Council guide", "h1": "Town of Bassendean deck rules", "crumb": "Bassendean deck rules",
            "answer": "<p>In the Town of Bassendean, a deck is usually exempt if no part is more than <strong>500 mm</strong> above the ground below, it's <strong>20 m²</strong> or less, and it's not in a heritage area. Anything bigger or higher needs a <strong>building permit</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/deck-height-rules", "Deck height rules"), ("/deck-permit-cost", "Deck permit cost"), ("/pergola-vs-patio", "Pergola vs patio")],
            "sources": [("Building or altering a retaining wall or a deck information sheet, Town of Bassendean", "https://www.bassendean.wa.gov.au/Profiles/bassendean/Assets/ClientData/Document-Centre/Building_Services/Information_Sheets/Building_or_Altering_a_Retaining_Wall_or_a_Deck_-_Information_Sheet.pdf"),
                        ("Building or altering a pergola, gazebo or shade sail information sheet, Town of Bassendean", "https://www.bassendean.wa.gov.au/Profiles/bassendean/Assets/ClientData/Document-Centre/Building_Services/Information_Sheets/Building_or_Altering_a_Pergola__Gazebo_or_Shade_Sail_-_Information_Sheet.pdf")]}
