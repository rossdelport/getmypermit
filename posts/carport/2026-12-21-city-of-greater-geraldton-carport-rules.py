BODY = """
<h2>What counts as a carport in Geraldton</h2>
<p>The City of Greater Geraldton says a carport is a roofed structure for cars that is open on at least two sides, with at least one third of its edge open. It can only be closed in where it meets the house or a boundary. Any door must be see-through. If it's closed in more than that, it's a garage. See <a href="/carport-vs-garage">carport vs garage</a>.</p>

<h2>Do you need a building permit?</h2>
<p>Almost always. A freestanding carport only skips the permit if it is <strong>10 m&sup2; or less</strong> and no more than 2.4 m high, which is too small for most cars. Any carport bigger than that, or attached to the house, needs a building permit before you build. See <a href="/carport-size-without-approval">carport size without approval</a>.</p>

<h2>Planning rules</h2>
<p>The R-Codes and local policies set the setbacks, height, size and site cover based on your zoning. If you want to go outside those rules, the City may need to consult your neighbours. Planning approval can apply even when no building permit is needed, so sort it first. Check the street setback with the <a href="/front-setback-carport-calculator">front setback calculator</a>.</p>

<h2>What to lodge</h2>
<ul>
<li>BA2 (uncertified) or BA1 (certified) form, and fees when you lodge.</li>
<li>Proof of planning approval or a planning assessment, where needed.</li>
<li>Two sets of scaled plans: a site plan (at least 1:200) with boundaries, distances and levels.</li>
<li>Layout plan and elevations (1:100) and a cross-section (1:50) with beam height and roof frame.</li>
<li>Footing, connection and tie-down details, and an engineer's sign-off for steel.</li>
<li>Stormwater: downpipes within 1.5 m of a boundary need piped control.</li>
<li>Neighbour consent (BA20 or BA20A) if the work affects next door.</li>
</ul>

<h2>How long it takes</h2>
<p>The City has 10 business days for a certified application and 25 for an uncertified one.</p>
<p>Councils vary, so check your lot before you build.</p>
"""

FAQS = [
    ("Do I need a permit for a carport in Geraldton?",
     "Almost always. Only a freestanding carport of 10 m2 or less and up to 2.4 m high is exempt."),
    ("What makes a carport a garage in Geraldton?",
     "If it is closed on more than one side or has a solid door, the City treats it as more than a carport."),
    ("Does a carport need planning approval in Geraldton?",
     "Sometimes. The R-Codes set setbacks and height, and planning approval can apply even without a building permit."),
    ("How long does a carport permit take in Geraldton?",
     "Up to 10 business days for a certified application or 25 for an uncertified one."),
]


def page(S):
    return {"path": "city-of-greater-geraldton-carport-rules.html", "published": "2026-12-21", "type": "Council guide", "icon": "pin",
            "card": "City of Greater Geraldton carport rules: what counts as a carport, permits, planning and what to lodge.",
            "title": "City of Greater Geraldton Carport Rules (2026)",
            "desc": "City of Greater Geraldton carport rules: what counts as a carport, when you need a building permit, planning rules, what to lodge and how long it takes.",
            "eyebrow": "Council guide", "h1": "City of Greater Geraldton carport rules", "crumb": "Geraldton carports",
            "answer": "<p>In the City of Greater Geraldton, almost every carport needs a <strong>building permit</strong>. Only a freestanding one of 10 m&sup2; or less and up to 2.4 m high is exempt. It must stay open on at least two sides, or it counts as a garage.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-size-without-approval", "Carport size without approval"), ("/front-setback-carport-calculator", "Front setback calculator"), ("/carport-vs-garage", "Carport vs garage")],
            "sources": [("BS08 Patio and Carport Information and Checklist, City of Greater Geraldton", "https://www.cgg.wa.gov.au/documents/988/bs08-patio-carport-information-and-checklist"),
                        ("Building, City of Greater Geraldton", "https://www.cgg.wa.gov.au/build/building/building.aspx")]}
