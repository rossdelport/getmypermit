
BODY = """
<h2>When a pergola needs a permit</h2>
<p>The Town of Bassendean says you need a building permit to build a new pergola, gazebo or shade sail, or to change an existing one. That includes changing the frame or the roof cover. Bassendean counts a pergola as a frame with an <strong>open</strong> roof, like louvres, battens or shadecloth.</p>

<h2>The exemption</h2>
<p>A pergola or shade sail on a house usually doesn't need a permit if it is:</p>
<ul>
<li>no more than <strong>20 m²</strong> in area,</li>
<li>no more than <strong>2.4 m</strong> high at the walls or posts, and</li>
<li><strong>not</strong> in a heritage area.</li>
</ul>
<p>Pergolas and shade sails on other kinds of buildings need a permit whatever their size. The Town also recommends engineer-certified designs for all shade sails, even exempt ones. Read more in <a href="/shade-sail-approval-wa">shade sail approval in WA</a>.</p>

<h2>Gazebos and patios are different</h2>
<p>A gazebo or patio with a solid roof only gets the smaller exemption: freestanding, up to <strong>10 m²</strong> and <strong>2.4 m</strong> high. Adding a solid roof to a pergola turns it into a patio. See <a href="/roof-on-pergola-approval">putting a roof on a pergola</a> and <a href="/pergola-vs-patio">pergola vs patio</a>.</p>

<h2>What to lodge</h2>
<ul>
<li>A BA1 (if a private building surveyor certifies it) or a BA2 (if the Town does).</li>
<li>The fees (see below).</li>
<li>Plans: usually a site plan, floor plan, elevations and sections, plus engineer's details and termite treatment details.</li>
<li>Neighbour consent on a BA20 or BA20A form if you need to remove a shared fence, go onto their land or build over the boundary.</li>
</ul>
<p>The Town prefers you email it to mail@bassendean.wa.gov.au. It must reply within <strong>10 business days</strong> for a BA1 and <strong>25</strong> for a BA2.</p>

<h2>Council fees</h2>
<p>The Town's pergola information sheet lists a BA1 fee of <strong>$121</strong> under $50,000, a combined BA2 fee of <strong>$121</strong> under $34,375, and a Building Services Levy of <strong>$61.65</strong> under $45,000. Bigger jobs pay a percentage.</p>

<h2>Other approvals</h2>
<p>Some pergolas need planning or heritage approval first. The Town suggests sorting these out before you lodge, so you don't have to change your plans later.</p>
"""

FAQS = [
    ("Do I need a permit for a pergola in Bassendean?",
     "Not if it's on a house, up to 20 m² and 2.4 m high, and not in a heritage area. Otherwise yes."),
    ("Does a shade sail need approval in Bassendean?",
     "The same 20 m² and 2.4 m exemption applies to shade sails on a house. The Town recommends engineer-certified designs either way."),
    ("Do I need a permit to change my pergola's roof in Bassendean?",
     "Usually yes. The Town says changes to the frame or roof cover need a permit unless the pergola is exempt."),
    ("How long does Bassendean take?",
     "Up to 10 business days for a certified BA1 and 25 business days for an uncertified BA2."),
]


def page(S):
    return {"path": "town-of-bassendean-pergola-rules.html", "published": "2026-11-29", "type": "Council guide", "icon": "pin",
            "card": "Town of Bassendean pergola rules: the 20 m² and 2.4 m exemption, shade sails, gazebos, what to lodge and the Town's fees.",
            "title": "Town of Bassendean Pergola Rules (2026)",
            "desc": "Town of Bassendean pergola, gazebo and shade sail rules: the 20 m² and 2.4 m exemption, heritage areas, roof changes, what to lodge, BA1 and BA2 timeframes and the Town's fees.",
            "eyebrow": "Council guide", "h1": "Town of Bassendean pergola rules", "crumb": "Bassendean pergola rules",
            "answer": "<p>In the Town of Bassendean, a pergola or shade sail on a house usually doesn't need a permit if it's up to <strong>20 m²</strong>, <strong>2.4 m</strong> high and not in a heritage area. Anything bigger, or any change to the frame or roof cover, needs a <strong>building permit</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shade-sail-approval-wa", "Shade sail approval in WA"), ("/roof-on-pergola-approval", "Putting a roof on a pergola"), ("/pergola-vs-patio", "Pergola vs patio")],
            "sources": [("Building or altering a pergola, gazebo or shade sail information sheet, Town of Bassendean", "https://www.bassendean.wa.gov.au/Profiles/bassendean/Assets/ClientData/Document-Centre/Building_Services/Information_Sheets/Building_or_Altering_a_Pergola__Gazebo_or_Shade_Sail_-_Information_Sheet.pdf"),
                        ("Exempt building works information sheet, Town of Bassendean", "https://www.bassendean.wa.gov.au/Profiles/bassendean/Assets/ClientData/Document-Centre/Information_Sheets/Exempt_Building_Works_-_Information_Sheet.pdf")]}
