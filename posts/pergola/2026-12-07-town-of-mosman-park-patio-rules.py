BODY = """
<h2>When a patio needs a building permit</h2>
<p>The Town of Mosman Park says a freestanding patio, carport or shade sail does <strong>not</strong> need a building permit if it:</p>
<ul>
<li>is 10 m² or less,</li>
<li>is no more than 2.4 m high, and</li>
<li>isn't in wind region C or D.</li>
</ul>
<p>An attached patio, or anything bigger or taller, needs a permit. See <a href="/attached-vs-freestanding-patio">attached vs freestanding patios</a>.</p>

<h2>Pergolas</h2>
<p>An open pergola with a house doesn't need a permit if it's <strong>20 m² or less</strong>, no more than 2.4 m high and not in wind region C or D. Add a solid roof and it becomes a patio, so the 10 m² rule applies instead. More in <a href="/pergola-vs-patio">pergola vs patio</a>.</p>

<h2>Planning approval too</h2>
<p>The Town lists patios, sheds, carports and replacement structures (like swapping an old patio for a new one) as examples that need planning approval, unless an exemption applies. If planning approval is needed, you can't apply for the building permit until it's granted. Planning takes up to 60 days, or 90 if advertised. Councils vary a lot on this, so check with the Town early.</p>

<h2>Engineer's sign-off</h2>
<p>The Town says every patio, carport or shade sail needs plans checked, certified and signed by a practising structural engineer, whether you lodge a certified BA1 or uncertified BA2. Our <a href="/patio-plans-for-council">patio plans for council</a> guide covers the rest of the drawings.</p>

<h2>Timeframes and lodging</h2>
<ul>
<li>Certified BA1: decided within <strong>10 working days</strong>.</li>
<li>Uncertified BA2: within <strong>25 working days</strong>.</li>
<li>If more information is requested, you have up to 21 calendar days to send it.</li>
<li>Lodge by email to admin@mosmanpark.wa.gov.au.</li>
</ul>
<p>Projects over $20,000 also need an infrastructure protection bond, and a BA7 notice of completion is due when you finish.</p>
"""

FAQS = [
    ("Do I need a permit for a patio in Mosman Park?",
     "Yes, unless it's freestanding, 10 m² or less, no more than 2.4 m high and not in wind region C or D."),
    ("Do I need a permit for a pergola in Mosman Park?",
     "Not if it's an open pergola with a house, 20 m² or less and no more than 2.4 m high."),
    ("Does my patio need engineer-certified plans in Mosman Park?",
     "Yes. The Town requires a structural engineer to certify patio, carport and shade sail plans."),
    ("Do I need planning approval to replace an old patio in Mosman Park?",
     "Often yes. The Town lists replacement structures as an example needing planning approval unless exempt."),
]


def page(S):
    return {"path": "town-of-mosman-park-patio-rules.html", "published": "2026-12-07", "type": "Council guide", "icon": "pin",
            "card": "Town of Mosman Park patio rules: 10 m² patio and 20 m² pergola exemptions, planning approval, engineer plans and timeframes.",
            "title": "Town of Mosman Park Patio Rules (2026)",
            "desc": "Town of Mosman Park patio and pergola rules: building permit exemptions, wind regions, when planning approval is needed, engineer-certified plans and BA1 vs BA2 timeframes.",
            "eyebrow": "Council guide", "h1": "Town of Mosman Park patio rules", "crumb": "Mosman Park patio rules",
            "answer": "<p>In the Town of Mosman Park, a freestanding patio of <strong>10 m² or less</strong> and up to 2.4 m high doesn't need a building permit, and an open pergola can be up to <strong>20 m²</strong>. Anything else needs a permit with engineer-certified plans, and often planning approval too.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/attached-vs-freestanding-patio", "Attached vs freestanding patios"), ("/pergola-vs-patio", "Pergola vs patio"), ("/patio-plans-for-council", "Patio plans for council")],
            "sources": [("Carports, patio, pergola and shade sails, Town of Mosman Park", "https://www.mosmanpark.wa.gov.au/build/building-or-renovating/building-a-patio-pergola-or-shade-sail/"),
                        ("Approvals and timeframes, Town of Mosman Park", "https://www.mosmanpark.wa.gov.au/build/building-or-renovating/do-i-need-approval/")]}
