BODY = """
<h2>What counts as a carport</h2>
<p>The Shire of Augusta Margaret River uses the R-Code meaning: a roofed structure for cars that is unenclosed, except where it meets the house or a boundary on one side. It can't have a door unless the door is see-through. "Unenclosed" means closed in on no more than two sides. Add a solid door or more walls and it becomes a garage. See <a href="/carport-vs-garage">carport vs garage</a>.</p>

<h2>Do you need a building permit?</h2>
<p>Almost always. Only a freestanding carport of <strong>10 m&sup2; or less</strong> and under 2.4 m high is exempt, which is too small for a car. Attached carports always need a permit. See <a href="/carport-size-without-approval">carport size without approval</a>.</p>

<h2>Planning approval</h2>
<p>The Shire says planning approval may be needed even when a building permit isn't, and it must come first. It suggests calling its Planning Team before you start. A carport in the street setback area is a common reason to need it. Check yours with the <a href="/front-setback-carport-calculator">front setback calculator</a>.</p>

<h2>Septic and owner-builder</h2>
<ul>
<li>If you need effluent disposal (septic) approval, get it before the building permit.</li>
<li>If you build it yourself and the work is over $20,000, you need owner-builder approval with the application.</li>
</ul>

<h2>Applying</h2>
<ul>
<li>BA2 (uncertified): up to 25 business days. Use the Shire's Class 10a check sheet.</li>
<li>BA1 (certified, with a BA3 from a private surveyor): up to 10 business days.</li>
<li>You get 21 calendar days to answer any request for more information, or the application can be refused.</li>
<li>Lodge online and pay when the Shire emails you.</li>
</ul>

<h2>When you finish</h2>
<p>Lodge a BA7 Notice of Completion within 7 days. Building Services: 08 9780 5255. Councils vary, so check your lot.</p>
"""

FAQS = [
    ("Do I need a permit for a carport in Margaret River?",
     "Almost always. Only a freestanding carport of 10 m2 or less and under 2.4 m high is exempt."),
    ("When does a carport become a garage in Margaret River?",
     "When it is closed in on more than two sides or has a solid door."),
    ("Does a carport need planning approval in Margaret River?",
     "Sometimes, for example in the street setback area. If it does, get it before the building permit."),
    ("How long does a carport permit take in Margaret River?",
     "Up to 25 business days uncertified or 10 business days certified."),
]


def page(S):
    return {"path": "shire-of-augusta-margaret-river-carport-rules.html", "published": "2026-12-24", "type": "Council guide", "icon": "pin",
            "card": "Shire of Augusta Margaret River carport rules: what counts, permits, planning first and timeframes.",
            "title": "Augusta Margaret River Carport Rules (2026)",
            "desc": "Shire of Augusta Margaret River carport rules: the R-Code definition, when a building permit is needed, planning and septic approval first, owner-builder and timeframes.",
            "eyebrow": "Council guide", "h1": "Shire of Augusta Margaret River carport rules", "crumb": "Margaret River carports",
            "answer": "<p>In the Shire of Augusta Margaret River, almost every carport needs a <strong>building permit</strong>. It must stay open on all but two sides, with no solid door, or it counts as a garage. Get any planning approval first.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-vs-garage", "Carport vs garage"), ("/carport-size-without-approval", "Carport size without approval"), ("/front-setback-carport-calculator", "Front setback calculator")],
            "sources": [("Pergolas, Patios, Verandahs and Carports, Shire of Augusta Margaret River", "https://www.amrshire.wa.gov.au/planning-and-building/building-your-property/pergolas,-patios,-verandahs-and-carports"),
                        ("Building Permit Application, Shire of Augusta Margaret River", "https://www.amrshire.wa.gov.au/planning-and-building/building-your-property/building-permit-application")]}
