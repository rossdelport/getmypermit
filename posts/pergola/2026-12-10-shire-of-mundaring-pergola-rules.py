BODY = """
<h2>When a pergola doesn't need a building permit</h2>
<p>The Shire of Mundaring says you can put up a pergola without a building permit if:</p>
<ul>
<li>Its total height is under <strong>2.4 m</strong>.</li>
<li>Its total area is under <strong>20 m²</strong>.</li>
<li>It has a <strong>pervious roof</strong>, meaning rain can pass through (open battens, or permeable shade cloth).</li>
</ul>
<p>If you have more than one pergola, the 20 m² counts all of them together, not each one. Exempt work still has to be built properly, and planning approval may still apply, for example on a heritage property.</p>

<h2>Patios are different</h2>
<p>Once a pergola gets a solid roof, it's treated as a patio. The Shire's exemption for a patio is much smaller: freestanding (not attached to the house), under <strong>10 m²</strong> and under 2.4 m high. Again, that 10 m² is the total of all small sheds and patios on the lot. Anything attached to the house, or bigger, usually needs a permit. Read <a href="/pergola-vs-patio">pergola vs patio</a> and <a href="/roof-on-pergola-approval">adding a roof to a pergola</a>.</p>

<table>
<tr><th>Structure</th><th>No permit if</th></tr>
<tr><td>Pergola (open roof)</td><td>Under 2.4 m high and under 20 m² in total</td></tr>
<tr><td>Freestanding patio or shed (solid roof)</td><td>Under 2.4 m high and under 10 m² in total</td></tr>
<tr><td>Patio attached to the house</td><td>Permit needed</td></tr>
</table>

<h2>If you need a permit</h2>
<p>The Shire's fee for outbuildings is 0.32% of the estimated cost, with a $121 minimum, plus a Building Services Levy of $61.65 for work up to $45,000. Apply by email to shire@mundaring.wa.gov.au or call Building Services on (08) 9290 6660. If your block is bushfire prone, ask the Shire whether extra rules apply. Shade sails have their own rules: see <a href="/shade-sail-approval-wa">shade sail approval</a>.</p>
"""

FAQS = [
    ("How big can a pergola be in Mundaring without a permit?",
     "Under 20 m² in total and under 2.4 m high, with an open or permeable roof."),
    ("Does a patio in Mundaring need a permit?",
     "Usually yes. Only freestanding patios under 10 m² and 2.4 m high are exempt, and the 10 m² includes any small sheds."),
    ("Do two small pergolas both count in Mundaring?",
     "Yes. The Shire adds all pergolas on the property together, so the 20 m² limit is for the total."),
    ("How much is a pergola permit in Mundaring?",
     "The Shire charges 0.32% of the estimated cost, with a $121 minimum, plus a $61.65 Building Services Levy for work up to $45,000."),
]


def page(S):
    return {"path": "shire-of-mundaring-pergola-rules.html", "published": "2026-12-10", "type": "Council guide", "icon": "pin",
            "card": "Shire of Mundaring pergola rules: no permit under 20 m² and 2.4 m with an open roof, and when it becomes a patio.",
            "title": "Shire of Mundaring Pergola Rules (2026)",
            "desc": "Shire of Mundaring pergola rules: the 20 m² and 2.4 m exemption, why a solid roof makes it a patio, the 10 m² patio limit, permit fees and how to apply.",
            "eyebrow": "Council guide", "h1": "Shire of Mundaring pergola rules", "crumb": "Mundaring pergola rules",
            "answer": "<p>In the Shire of Mundaring, a pergola with an open roof doesn't need a building permit if it's under <strong>20 m²</strong> in total and under <strong>2.4 m</strong> high. Add a solid roof and it becomes a patio, which is only exempt if freestanding and under 10 m².</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/roof-on-pergola-approval", "Adding a roof to a pergola"), ("/shade-sail-approval-wa", "Shade sail approval")],
            "sources": [("Do I need a building permit?, Shire of Mundaring", "https://www.mundaring.wa.gov.au/plan-build/understanding-regulations-approvals-and-permits/do-i-need-a-building-permit.aspx"),
                        ("Building permit applications, Shire of Mundaring", "https://www.mundaring.wa.gov.au/plan-build/building-and-planning-applications/building-permit-applications.aspx")]}
