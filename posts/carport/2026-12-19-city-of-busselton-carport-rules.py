BODY = """
<h2>Carport or garage?</h2>
<p>The City of Busselton defines a carport as a roofed structure for vehicles that is unenclosed. It can have a see-through door. If you add a solid door you can't see through, the City treats it as a <strong>garage</strong>. See <a href="/carport-vs-garage">carport vs garage</a>.</p>

<h2>Do you need a building permit?</h2>
<p>Yes. The City says you need a building permit before you start building any garage or carport. Check with the City's planning team too, as you may also need development approval, for example if it's in the front setback. Try our <a href="/front-setback-carport-calculator">front setback carport calculator</a>.</p>

<h2>Certified or uncertified?</h2>
<ul>
<li><strong>Uncertified (BA2):</strong> the City's surveyor checks your plans. Allowed for carports (Class 10).</li>
<li><strong>Certified (BA1):</strong> a registered building surveyor checks them first. The City then has <strong>10 business days</strong> to decide.</li>
</ul>

<h2>What to prepare</h2>
<p>You'll need the right form, the City's checklist and drawings including a site plan. See <a href="/carport-site-plan">carport site plan</a>.</p>

<h2>How to lodge</h2>
<p>In person at the City Administration Building or by email to city@busselton.wa.gov.au. The City sends a request for payment when it receives your application.</p>
"""

FAQS = [
    ("Do I need a permit for a carport in Busselton?",
     "Yes. The City says a building permit is needed before building any garage or carport."),
    ("When does a carport become a garage in Busselton?",
     "When it has a solid door you can't see through."),
    ("Do I need planning approval for a carport in Busselton?",
     "You may. The City says to check with its Development and Planning team."),
    ("How do I lodge a carport application in Busselton?",
     "In person at the City Administration Building or by email to city@busselton.wa.gov.au."),
]


def page(S):
    return {"path": "city-of-busselton-carport-rules.html", "published": "2026-12-19", "type": "Council guide", "icon": "pin",
            "card": "City of Busselton carport rules: permit needed, carport vs garage and how to lodge.",
            "title": "City of Busselton Carport Rules (2026)",
            "desc": "City of Busselton carport rules: why every carport needs a building permit, when a carport becomes a garage, planning approval and how to lodge.",
            "eyebrow": "Council guide", "h1": "City of Busselton carport rules", "crumb": "Busselton carport rules",
            "answer": "<p>In the City of Busselton, every carport and garage needs a <strong>building permit</strong> before work starts. A carport with a solid, non-see-through door counts as a garage. You may also need development approval.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-vs-garage", "Carport vs garage"), ("/front-setback-carport-calculator", "Front setback carport calculator"), ("/carport-site-plan", "Carport site plan")],
            "sources": [("Building a Garage or Carport, City of Busselton", "https://www.busselton.wa.gov.au/plan-and-build/building/building-a-garage-or-carport.aspx")]}
