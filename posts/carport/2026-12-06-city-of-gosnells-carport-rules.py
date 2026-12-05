BODY = """
<h2>Do carports need a permit in Gosnells?</h2>
<p>The City of Gosnells says a building permit is needed for all building work unless it's exempt. Its exemption list covers small freestanding patios, sheds and gazebos (10 m² or less and 2.4 m high or less), but carports aren't on it. So plan on needing a permit for a carport, and check with the City if yours is unusually small.</p>

<h2>Which form to use</h2>
<table>
<tr><th>Application</th><th>What it means</th><th>City's time limit</th></tr>
<tr><td>Certified (BA1)</td><td>Comes with a Certificate of Design Compliance (BA3) from a registered building surveyor.</td><td>10 business days</td></tr>
<tr><td>Uncertified (BA2)</td><td>The City issues the BA3 with the permit. Only for houses and Class 10 structures like carports.</td><td>25 business days</td></tr>
</table>
<p>Applications go through the City's online portal. If the City asks for more information, you have <strong>21 calendar days</strong> to send it or the application may be refused.</p>

<h2>When planning approval is also needed</h2>
<p>A carport only needs development approval in Gosnells if it doesn't meet the "deemed-to-comply" rules of the R-Codes, goes against a local development plan, or goes against a local planning policy. The usual trigger is a carport in the front setback or on the boundary. See <a href="/front-setback-carport-calculator">front setback carport calculator</a> and <a href="/carport-on-boundary">carport on the boundary</a>.</p>
<p>The City has <strong>60 days</strong> to decide a development application, or <strong>90 days</strong> if neighbours need to comment.</p>

<h2>Builder or owner-builder</h2>
<p>For carports, sheds and patios, a registered builder is only required if the work is worth more than <strong>$50,000</strong>. Above that you can still manage it yourself with owner-builder approval from the Building Commission.</p>

<h2>Verge and completion</h2>
<ul>
<li>If you'll use or change the verge (for example a new crossover), add a verge permit to your application.</li>
<li>Lodge a BA7 notice of completion within <strong>7 days</strong> of finishing, with evidence of any inspections.</li>
</ul>
"""

FAQS = [
    ("Do I need a permit for a carport in Gosnells?",
     "Usually yes. Carports aren't on the City's exemption list, so plan on a building permit."),
    ("How long does a carport permit take in Gosnells?",
     "Up to 10 business days for a certified BA1 or 25 business days for an uncertified BA2."),
    ("When does a Gosnells carport need planning approval?",
     "When it doesn't meet the R-Codes deemed-to-comply rules or a local policy, often because it's in the front setback."),
    ("Do I need a registered builder for a carport in Gosnells?",
     "Only if the work is over $50,000. Otherwise you can build it yourself or use any builder."),
]


def page(S):
    return {"path": "city-of-gosnells-carport-rules.html", "published": "2026-12-06", "type": "Council guide", "icon": "pin",
            "card": "City of Gosnells carport rules: permit needed, BA1 vs BA2 timeframes, when planning approval applies and the $50,000 builder rule.",
            "title": "City of Gosnells Carport Rules (2026)",
            "desc": "City of Gosnells carport rules: building permit requirements, BA1 vs BA2 timeframes, when development approval is needed, 60 and 90 day planning timeframes and the $50,000 builder threshold.",
            "eyebrow": "Council guide", "h1": "City of Gosnells carport rules", "crumb": "Gosnells carport rules",
            "answer": "<p>In the City of Gosnells, carports usually need a building permit. A certified BA1 is decided within <strong>10 business days</strong> and an uncertified BA2 within <strong>25</strong>. Planning approval is only needed if the carport doesn't meet the R-Codes or a local policy.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/front-setback-carport-calculator", "Front setback carport calculator"), ("/carport-on-boundary", "Carport on the boundary"), ("/carport-site-plan", "Carport site plan")],
            "sources": [("Building Permits, City of Gosnells", "https://www.gosnells.wa.gov.au/Building-Development-and-Business/Building-Permits"),
                        ("Do I need a permit?, City of Gosnells", "https://www.gosnells.wa.gov.au/Building-Development-and-Business/Building-Permits/Do-I-need-a-permit"),
                        ("Development approval, City of Gosnells", "https://www.gosnells.wa.gov.au/Building-Development-and-Business/Building-Permits/Development-approval")]}
