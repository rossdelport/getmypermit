BODY = """
<h2>Patio, pergola or shade sail?</h2>
<p>The Shire of Serpentine Jarrahdale uses these meanings:</p>
<ul>
<li>A <strong>patio</strong> is open-sided and has a roof that water can't pass through. It can be attached to the house or freestanding.</li>
<li>A <strong>pergola</strong> is open-framed with a roof that lets water through, or no roof at all.</li>
<li>A <strong>shade sail</strong> is assessed as a patio.</li>
</ul>
<p>More on the difference in <a href="/pergola-vs-patio">pergola vs patio</a>.</p>

<h2>When you don't need a building permit</h2>
<table>
<tr><th>Structure</th><th>No permit if</th></tr>
<tr><td>Patio or shade sail</td><td>Freestanding, under 10 m² and no higher than 2.4 m</td></tr>
<tr><td>Pergola</td><td>Under 20 m² and no higher than 2.4 m</td></tr>
</table>
<p>Anything attached to the house, or bigger, usually needs a permit. Shade sails have extra rules: see <a href="/shade-sail-approval-wa">shade sail approval</a>.</p>

<h2>Patios close to the boundary</h2>
<p>This is the big one in Serpentine Jarrahdale. If the patio roofline is less than <strong>900 mm</strong> from a boundary, you must lodge a <strong>certified</strong> application (BA1) with a Certificate of Design Compliance and a performance solution from a private building surveyor. The only exceptions are boundaries next to a secondary street, a right of way or public open space. Read <a href="/patio-on-boundary-wa">patios on the boundary</a>.</p>

<h2>What to lodge</h2>
<ul>
<li>Elevations at 1:100 or larger, showing heights and finished ground levels.</li>
<li>Engineering signed by a structural engineer for all steel-framed structures and shade sails: footings, connections and span tables for your job.</li>
<li>How stormwater will be handled, such as soak wells or a rainwater tank.</li>
<li>A bushfire (BAL) assessment if the structure is within 6 m of the house and the block is bushfire prone. A BAL report from the house can be reused only if it's under 2 years old and has no expiry date.</li>
</ul>
<p>The Shire says many permits are held up because planning and health rules weren't checked first, so talk to its planning and health teams before you lodge. The Shire takes up to 25 business days for a BA2 and 10 for a BA1. Building Services is on 9526 1111.</p>
"""

FAQS = [
    ("Do I need a permit for a patio in Serpentine Jarrahdale?",
     "Usually yes. Only freestanding patios under 10 m² and no higher than 2.4 m are exempt. Shade sails are treated the same way."),
    ("How big can a pergola be without a permit in Serpentine Jarrahdale?",
     "Under 20 m² and no higher than 2.4 m, with an open or water-permeable roof."),
    ("Can I build a patio near the boundary in Serpentine Jarrahdale?",
     "If the roofline is less than 900 mm from a boundary, you need a certified BA1 with a performance solution, except next to a secondary street, right of way or public open space."),
    ("Does a patio need a bushfire assessment in Serpentine Jarrahdale?",
     "It may, if the patio is within 6 m of the house and the block is in a bushfire prone area."),
]


def page(S):
    return {"path": "shire-of-serpentine-jarrahdale-patio-rules.html", "published": "2026-12-11", "type": "Council guide", "icon": "pin",
            "card": "Shire of Serpentine Jarrahdale patio rules: 10 m² and 20 m² exemptions, the 900 mm boundary rule and what to lodge.",
            "title": "Shire of Serpentine Jarrahdale Patio Rules (2026)",
            "desc": "Shire of Serpentine Jarrahdale patio rules: when a patio, pergola or shade sail needs a building permit, the 900 mm boundary rule, engineering, stormwater and bushfire requirements.",
            "eyebrow": "Council guide", "h1": "Shire of Serpentine Jarrahdale patio rules", "crumb": "Serpentine Jarrahdale patio rules",
            "answer": "<p>In the Shire of Serpentine Jarrahdale, a patio or shade sail needs no permit only if it's freestanding, under <strong>10 m²</strong> and no higher than 2.4 m. Pergolas are exempt under 20 m². A patio roofline within <strong>900 mm</strong> of a boundary needs a certified BA1.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/patio-on-boundary-wa", "Patios on the boundary"), ("/shade-sail-approval-wa", "Shade sail approval")],
            "sources": [("Patios, Pergolas & Shade Sails, Shire of Serpentine Jarrahdale", "https://www.sjshire.wa.gov.au/planning-and-development/building/building-advice/patios-pergolas-shade-sails.aspx"),
                        ("Do I Need a Building Permit?, Shire of Serpentine Jarrahdale", "https://www.sjshire.wa.gov.au/planning-and-development/building/applications-and-permits/do-i-need-a-permit.aspx")]}
