BODY = """
<h2>What counts as a shed?</h2>
<p>The City of Busselton describes a shed or outbuilding as a freestanding, enclosed structure that isn't lived in. That includes sheds, workshops, storage spaces and home gyms.</p>

<h2>When do you need a building permit?</h2>
<ul>
<li>Any shed or outbuilding over <strong>10 m²</strong> needs a building permit before work starts.</li>
<li>Any masonry structure over <strong>0.75 m</strong> high needs a building permit.</li>
</ul>
<p>Check your size with our <a href="/shed-size-checker">shed size checker</a>. You may also need development approval, so check with the City's planning team. Rural lots often have different rules. See <a href="/rural-shed-approval">rural shed approval</a>.</p>

<h2>Certified or uncertified?</h2>
<ul>
<li><strong>Uncertified (BA2):</strong> the City's building surveyor checks the plans and issues the certificate. Allowed for sheds (Class 10).</li>
<li><strong>Certified (BA1):</strong> you hire a registered building surveyor first. The City then has <strong>10 business days</strong> to decide.</li>
</ul>
<p>The City has a checklist for each. See our <a href="/shed-permit-checklist">shed permit checklist</a>.</p>

<h2>How to lodge</h2>
<p>Lodge in person at the City Administration Building or by email to city@busselton.wa.gov.au. The City sends a request for payment once it gets your application.</p>
"""

FAQS = [
    ("Do I need a permit for a shed in Busselton?",
     "Yes, if it's over 10 m². Any masonry structure over 0.75 m high also needs one."),
    ("What counts as an outbuilding in Busselton?",
     "A freestanding, enclosed structure that isn't lived in, like a shed, workshop, storage space or gym."),
    ("Do I need planning approval for a shed in Busselton?",
     "You may. The City says to check with its Development and Planning team."),
    ("How do I lodge a shed application in Busselton?",
     "In person at the City Administration Building or by email to city@busselton.wa.gov.au."),
]


def page(S):
    return {"path": "city-of-busselton-shed-rules.html", "published": "2026-12-19", "type": "Council guide", "icon": "pin",
            "card": "City of Busselton shed rules: the 10 m² permit trigger, masonry sheds and how to lodge.",
            "title": "City of Busselton Shed Rules (2026)",
            "desc": "City of Busselton shed rules: building permits for sheds over 10 m², masonry over 0.75 m, certified vs uncertified applications and how to lodge.",
            "eyebrow": "Council guide", "h1": "City of Busselton shed rules", "crumb": "Busselton shed rules",
            "answer": "<p>In the City of Busselton, any shed or outbuilding over <strong>10 m²</strong> needs a building permit before work starts. Any masonry structure over <strong>0.75 m</strong> high also needs one. You may need development approval as well.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/rural-shed-approval", "Rural shed approval")],
            "sources": [("Building a Shed or Outbuilding, City of Busselton", "https://www.busselton.wa.gov.au/plan-and-build/building/building-a-shed-or-outbuilding.aspx")]}
