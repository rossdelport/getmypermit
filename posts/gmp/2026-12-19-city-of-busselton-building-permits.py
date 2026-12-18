BODY = """
<h2>When do you need a building permit in Busselton?</h2>
<p>The City of Busselton says you need a building permit before you start building a house, renovation or addition. Sheds over 10 m², garages, carports and most patios also need one. Check with the City's planning team too, as you may also need development approval. See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>

<h2>Certified (BA1) or uncertified (BA2)?</h2>
<ul>
<li><strong>Certified (BA1):</strong> a registered building surveyor checks your plans first and issues a certificate of design compliance. Any building type can use it. The City has <strong>10 business days</strong> to decide.</li>
<li><strong>Uncertified (BA2):</strong> the City's surveyor checks the plans. Only for houses (Class 1a) and Class 10 structures like sheds, carports and patios. Usually up to 25 business days.</li>
</ul>
<p>Shops, offices and other Class 2 to 9 buildings must use BA1. More in <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>How to lodge</h2>
<ul>
<li>In person at the City Administration Building, or</li>
<li>By email to city@busselton.wa.gov.au.</li>
</ul>
<p>The City has a checklist for each type. Once it receives your application, it sends a request for payment. The City has an online calculator for its council fees.</p>

<h2>CTF levy</h2>
<p>If the work is worth more than <strong>$100,000</strong>, pay the Construction Training Fund levy first. It's <strong>0.2%</strong> of the total value, including GST. Send the invoice with your application.</p>

<h2>Built without a permit?</h2>
<p>The City accepts retrospective applications using a BA13 form for a building approval certificate. See <a href="/check-if-building-is-approved">check if a building is approved</a>.</p>
"""

FAQS = [
    ("Do I need a building permit in the City of Busselton?",
     "Yes, for a new house, renovation or addition, and for most sheds, garages, carports and patios."),
    ("How do I lodge a building application in Busselton?",
     "In person at the City Administration Building or by email to city@busselton.wa.gov.au."),
    ("How long does a certified building permit take in Busselton?",
     "The City has 10 business days to decide on a certified (BA1) application."),
    ("When do I pay the CTF levy in Busselton?",
     "When the work is worth over $100,000. It's 0.2% of the total value including GST."),
]


def page(S):
    return {"path": "city-of-busselton-building-permits.html", "published": "2026-12-19", "type": "Council guide", "icon": "pin",
            "card": "City of Busselton building permits: BA1 vs BA2, how to lodge and the CTF levy.",
            "title": "City of Busselton Building Permits (2026)",
            "desc": "City of Busselton building permits: when you need one, certified vs uncertified applications, how to lodge in person or by email, the CTF levy and retrospective approval.",
            "eyebrow": "Council guide", "h1": "City of Busselton building permits", "crumb": "Busselton building permits",
            "answer": "<p>In the City of Busselton, you need a building permit before building a house, renovation or addition. Lodge in person or by email to city@busselton.wa.gov.au. The City has <strong>10</strong> business days for a certified (BA1) application.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/check-if-building-is-approved", "Check if a building is approved")],
            "sources": [("Building a Residential Dwelling, Renovations and Additions, City of Busselton", "https://www.busselton.wa.gov.au/plan-and-build/building/building-a-residential-dwelling-or-renovations-and-additions.aspx"), ("Retrospective Building Application, City of Busselton", "https://www.busselton.wa.gov.au/plan-and-build/building/retrospective-building-application.aspx")]}
