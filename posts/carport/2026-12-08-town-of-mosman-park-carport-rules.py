BODY = """
<h2>When a carport needs a building permit</h2>
<p>The Town of Mosman Park says a freestanding carport (a Class 10a building) doesn't need a building permit if it:</p>
<ul>
<li>is 10 m² or less,</li>
<li>is no more than 2.4 m high, and</li>
<li>isn't in wind region C or D.</li>
</ul>
<p>That's smaller than a single car space, so in practice almost every carport needs a permit. See <a href="/carport-size-without-approval">carport size without approval</a>.</p>

<h2>Planning approval</h2>
<p>The Town lists carports, garages and replacement structures as examples of work that needs planning approval, unless an exemption applies. Planning is decided within 60 calendar days, or 90 if advertised to neighbours, and you can't lodge the building permit until it's granted. Carports in the front setback are the most common reason for planning review. Try our <a href="/front-setback-carport-calculator">front setback carport calculator</a>.</p>

<h2>Engineer's certification</h2>
<p>The Town says every carport must have its plans checked, certified and signed by a practising structural engineer, whether you lodge a certified BA1 or uncertified BA2.</p>

<h2>Timeframes</h2>
<table>
<tr><th>Application</th><th>Town's time limit</th></tr>
<tr><td>Certified (BA1)</td><td>10 working days</td></tr>
<tr><td>Uncertified (BA2)</td><td>25 working days</td></tr>
</table>
<p>If the Town asks for more information, you have up to 21 calendar days to send it or the application may be refused.</p>

<h2>Lodging and extras</h2>
<ul>
<li>Email applications to admin@mosmanpark.wa.gov.au with the Town's forms and checklists. Our <a href="/carport-site-plan">carport site plan</a> guide helps with drawings.</li>
<li>Work over $20,000 needs an infrastructure protection bond.</li>
<li>Skips or materials on the verge need a Permit for Activity on Thoroughfare.</li>
<li>Lodge a BA7 notice of completion when finished.</li>
</ul>
"""

FAQS = [
    ("Do I need a permit for a carport in Mosman Park?",
     "Almost always. Only freestanding carports of 10 m² or less, up to 2.4 m high, outside wind region C or D are exempt."),
    ("Do I need planning approval for a carport in Mosman Park?",
     "Often. The Town lists carports as needing planning approval unless an exemption applies."),
    ("Does a Mosman Park carport need an engineer?",
     "Yes. The Town requires a structural engineer to certify carport plans."),
    ("How long does a carport permit take in Mosman Park?",
     "Up to 10 working days for a certified BA1, or 25 for an uncertified BA2."),
]


def page(S):
    return {"path": "town-of-mosman-park-carport-rules.html", "published": "2026-12-08", "type": "Council guide", "icon": "pin",
            "card": "Town of Mosman Park carport rules: permit needed for nearly all carports, planning approval, engineer plans and timeframes.",
            "title": "Town of Mosman Park Carport Rules (2026)",
            "desc": "Town of Mosman Park carport rules: the 10 m² building permit exemption, when planning approval is needed, engineer-certified plans, BA1 vs BA2 timeframes and lodging by email.",
            "eyebrow": "Council guide", "h1": "Town of Mosman Park carport rules", "crumb": "Mosman Park carport rules",
            "answer": "<p>In the Town of Mosman Park, nearly every carport needs a building permit with engineer-certified plans. Only a freestanding carport of <strong>10 m² or less</strong> and up to 2.4 m high is exempt. Planning approval is often needed too.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-size-without-approval", "Carport size without approval"), ("/front-setback-carport-calculator", "Front setback carport calculator"), ("/carport-site-plan", "Carport site plan")],
            "sources": [("Carports, patio, pergola and shade sails, Town of Mosman Park", "https://www.mosmanpark.wa.gov.au/build/building-or-renovating/building-a-patio-pergola-or-shade-sail/"),
                        ("Approvals and timeframes, Town of Mosman Park", "https://www.mosmanpark.wa.gov.au/build/building-or-renovating/do-i-need-approval/")]}
