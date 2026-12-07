BODY = """
<h2>Patio, pergola or shade sail?</h2>
<p>The Town of East Fremantle draws the line by the roof:</p>
<ul>
<li><strong>Patio:</strong> open-sided (enclosed on no more than half its perimeter) with a waterproof roof like Colorbond or polycarbonate.</li>
<li><strong>Pergola:</strong> open frame with a see-through roof like shade cloth, lattice or timber battens.</li>
<li><strong>Shade sail:</strong> permeable fabric fixed to posts.</li>
</ul>
<p>More in <a href="/pergola-vs-patio">pergola vs patio</a>.</p>

<h2>When you don't need a building permit</h2>
<table>
<tr><th>Structure</th><th>No permit if</th></tr>
<tr><td>Patio</td><td>Freestanding, 10 m² or less, and no more than 2.4 m high</td></tr>
<tr><td>Pergola (unenclosed)</td><td>20 m² or less and no more than 2.4 m high</td></tr>
<tr><td>Shade sail</td><td>10 m² or less and no more than 2.4 m high</td></tr>
</table>
<p>An attached patio always needs a permit, whatever its size. See <a href="/attached-vs-freestanding-patio">attached vs freestanding patios</a> and <a href="/shade-sail-approval-wa">shade sail approval in WA</a>.</p>

<h2>Planning approval</h2>
<p>The Town says planning approval may also be needed for a patio that doesn't meet the exemption. Call Regulatory Services on 9339 9339 (option 3) to speak with a town planner or building surveyor before you order.</p>

<h2>Timeframes and the bond</h2>
<ul>
<li>Certified BA1: decided within <strong>10 business days</strong>. Uncertified BA2: <strong>25 business days</strong>.</li>
<li>If asked for more information, you have 21 business days to send it.</li>
<li>Every building permit carries a refundable infrastructure bond, from <strong>$1,500</strong> for work under $20,000.</li>
<li>Lodge a BA7 within 7 days of finishing to start the bond refund.</li>
</ul>
"""

FAQS = [
    ("Do I need a permit for a patio in East Fremantle?",
     "Yes, unless it's freestanding, 10 m² or less and no more than 2.4 m high."),
    ("How big can a pergola be without a permit in East Fremantle?",
     "Up to 20 m² and 2.4 m high, if it's unenclosed with a see-through roof."),
    ("Do shade sails need a permit in East Fremantle?",
     "Only if they're over 10 m² or over 2.4 m high."),
    ("Is there a bond for a patio permit in East Fremantle?",
     "Yes. Every building permit has a refundable infrastructure bond, from $1,500 for work under $20,000."),
]


def page(S):
    return {"path": "town-of-east-fremantle-patio-rules.html", "published": "2026-12-08", "type": "Council guide", "icon": "pin",
            "card": "Town of East Fremantle patio rules: 10 m² patio, 20 m² pergola and 10 m² shade sail exemptions, planning and the bond.",
            "title": "Town of East Fremantle Patio Rules (2026)",
            "desc": "Town of East Fremantle patio, pergola and shade sail rules: building permit exemptions, how the Town defines each, planning approval, BA1 vs BA2 timeframes and the infrastructure bond.",
            "eyebrow": "Council guide", "h1": "Town of East Fremantle patio rules", "crumb": "East Fremantle patio rules",
            "answer": "<p>In the Town of East Fremantle, a freestanding patio of <strong>10 m² or less</strong> and up to 2.4 m high doesn't need a building permit. Open pergolas can be up to <strong>20 m²</strong>, and shade sails up to 10 m². Anything bigger needs a permit, and maybe planning approval.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/attached-vs-freestanding-patio", "Attached vs freestanding patios"), ("/shade-sail-approval-wa", "Shade sail approval in WA")],
            "sources": [("Sheds, Pergolas, Patios and Shade Sails, Town of East Fremantle", "https://www.eastfremantle.wa.gov.au/development/building/sheds-pergolas-patios-and-shade-sails.aspx"),
                        ("Building permits, applications and forms, Town of East Fremantle", "https://www.eastfremantle.wa.gov.au/development/building/building-applications.aspx")]}
