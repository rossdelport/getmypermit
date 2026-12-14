BODY = """
<h2>What needs a building permit in Harvey?</h2>
<p>The Shire of Harvey says most building work needs a permit before construction starts. That includes new homes, extensions and renovations, sheds, patios, carports and other structures. Some minor work is exempt under Schedule 4 of the state Building Regulations. See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>
<p>Even when no building permit is needed, you may still need planning approval.</p>

<h2>Quick rules for common projects</h2>
<table>
<tr><th>Project</th><th>Permit needed when</th></tr>
<tr><td>Shed or outbuilding</td><td>Over 10 m² or over 2.4 m high</td></tr>
<tr><td>Patio</td><td>Attached to the house, over 10 m² or over 2.4 m high</td></tr>
<tr><td>Pergola</td><td>Not attached to a house, over 20 m² or over 2.4 m high</td></tr>
<tr><td>Retaining wall</td><td>Holding back more than 0.5 m of soil</td></tr>
<tr><td>Water tank</td><td>Over 5,000 litres</td></tr>
<tr><td>Granny flat or tiny home used as a home</td><td>Always</td></tr>
</table>

<h2>Fees</h2>
<ul>
<li>Projects under $20,000: minimum fee of <strong>$182.65</strong>.</li>
<li>Over $20,000: see the Shire's fee schedule.</li>
<li>Over $100,000: the Construction Training Fund levy also applies.</li>
</ul>
<p>All fees are paid when you lodge, by card form, phone or in person.</p>

<h2>BA1 or BA2, and how long it takes</h2>
<ul>
<li><strong>Certified (BA1):</strong> a private building surveyor checks your plans first. The Shire has <strong>10 business days</strong>.</li>
<li><strong>Uncertified (BA2):</strong> the Shire checks the plans. It has <strong>25 business days</strong>.</li>
</ul>
<p>If the Shire asks for more information, you have <strong>21 days</strong> to send it, or it may refuse the application. The clock pauses while it waits. More in <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>Owner-builders</h2>
<p>For a house (Class 1a), work over $20,000 needs a registered builder or owner-builder approval. The approval must be sent in with the permit application. Check yours with our <a href="/owner-builder-checker">owner-builder checker</a>.</p>

<h2>Built without a permit?</h2>
<p>Get a registered private building surveyor to issue a Certificate of Building Compliance (BA18), then apply to the Shire for a Building Approval Certificate (BA13). Not everything can be approved after the fact, and the Shire can order removal. Call 08 9729 0300.</p>
"""

FAQS = [
    ("Do I need a building permit in the Shire of Harvey?",
     "For most work, yes, including homes, extensions, sheds, patios and carports. Some minor structures are exempt."),
    ("How much is a building permit in Harvey?",
     "The minimum fee is $182.65 for work under $20,000. Bigger jobs follow the Shire's fee schedule."),
    ("How long does a Harvey building permit take?",
     "10 business days for a certified (BA1) application and 25 for an uncertified (BA2) one."),
    ("What if I built without a permit in Harvey?",
     "Get a BA18 certificate from a private building surveyor, then apply to the Shire for a Building Approval Certificate (BA13)."),
]


def page(S):
    return {"path": "shire-of-harvey-building-permits.html", "published": "2026-12-15", "type": "Council guide", "icon": "pin",
            "card": "Shire of Harvey building permits: what needs one, fees, BA1 vs BA2 timeframes and fixing unapproved work.",
            "title": "Shire of Harvey Building Permits (2026)",
            "desc": "Shire of Harvey building permits: which projects need one, size limits for sheds, patios and pergolas, the $182.65 minimum fee, 10 and 25 day timeframes, and retrospective approval.",
            "eyebrow": "Council guide", "h1": "Shire of Harvey building permits", "crumb": "Harvey building permits",
            "answer": "<p>In the Shire of Harvey, most building work needs a permit, including sheds over 10 m², attached patios and carports. The minimum fee is <strong>$182.65</strong> for work under $20,000. Certified applications take up to <strong>10</strong> business days, uncertified up to <strong>25</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/owner-builder-checker", "Owner-builder checker")],
            "sources": [("Building Advice and Appointments, Shire of Harvey", "https://www.harvey.wa.gov.au/build-and-develop/building/meet-with-a-building-officer")]}
