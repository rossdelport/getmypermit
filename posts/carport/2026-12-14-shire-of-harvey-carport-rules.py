BODY = """
<h2>Does a carport need a permit in Harvey?</h2>
<p>The Shire of Harvey says most building work, including <strong>carports</strong>, sheds and patios, needs a building permit before construction starts. A few minor structures are exempt under Schedule 4 of the state Building Regulations, but a single car space is already bigger than the usual 10 m² limit. See <a href="/carport-size-without-approval">carport size without approval</a>.</p>
<p>Even without a building permit, you may still need planning approval or other approvals.</p>

<h2>How far from the boundary?</h2>
<p>Setbacks depend on your zoning:</p>
<table>
<tr><th>Zone</th><th>Setbacks</th></tr>
<tr><td>Residential</td><td>R-Codes and the Shire's Policy 3.1, unless the planning scheme varies them</td></tr>
<tr><td>Rural Residential</td><td>20 m front and rear, 10 m sides</td></tr>
<tr><td>Rural and Priority Agriculture</td><td>10 m from all boundaries</td></tr>
</table>
<p>You can apply for an R-Codes variation to build closer. Building outside an approved building envelope usually needs planning approval. Our <a href="/front-setback-carport-calculator">front setback carport calculator</a> helps on residential blocks.</p>

<h2>Fees and timeframes</h2>
<ul>
<li>Projects under $20,000: a minimum fee of <strong>$182.65</strong>.</li>
<li>Over $20,000: see the Shire's fee schedule.</li>
<li>Fees are paid in full when you lodge.</li>
<li>Certified (BA1): <strong>10 business days</strong>. Uncertified (BA2): <strong>25 business days</strong>.</li>
<li>If the Shire asks for more information, you have <strong>21 days</strong> to provide it or the application may be refused.</li>
</ul>

<h2>Already built it without a permit?</h2>
<p>The Shire's process: get a registered private building surveyor to issue a Certificate of Building Compliance (BA18), then apply to the Shire for a Building Approval Certificate (BA13). Not everything can be approved after the fact. See <a href="/carport-site-plan">what goes on a carport site plan</a> if you're starting fresh.</p>
<p>Questions: call 08 9729 0300 or book an appointment with the building team.</p>
"""

FAQS = [
    ("Do I need a permit for a carport in the Shire of Harvey?",
     "Usually yes. The Shire says carports need a building permit unless they meet a Schedule 4 exemption, which most carports don't."),
    ("How far from the boundary can a carport be in Harvey?",
     "It depends on zoning. Residential blocks follow the R-Codes. Rural Residential needs 20 m front and rear and 10 m sides. Rural zones need 10 m from all boundaries."),
    ("How much is a carport permit in Harvey?",
     "For work under $20,000 the minimum fee is $182.65. Larger jobs follow the Shire's fee schedule."),
    ("How long does a carport permit take in Harvey?",
     "10 business days for a certified application and 25 for an uncertified one."),
]


def page(S):
    return {"path": "shire-of-harvey-carport-rules.html", "published": "2026-12-14", "type": "Council guide", "icon": "pin",
            "card": "Shire of Harvey carport rules: permits, setbacks by zone, fees, timeframes and fixing an unapproved carport.",
            "title": "Shire of Harvey Carport Rules (2026)",
            "desc": "Shire of Harvey carport rules: when a building permit is needed, setbacks for residential, rural residential and rural zones, minimum fee, timeframes and retrospective approval.",
            "eyebrow": "Council guide", "h1": "Shire of Harvey carport rules", "crumb": "Harvey carport rules",
            "answer": "<p>In the Shire of Harvey, carports usually need a building permit before work starts. Setbacks depend on zoning: R-Codes on residential blocks, <strong>20 m</strong> front and rear on Rural Residential, and <strong>10 m</strong> on rural land. The minimum fee is $182.65 for work under $20,000.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-size-without-approval", "Carport size without approval"), ("/front-setback-carport-calculator", "Front setback carport calculator"), ("/carport-site-plan", "Carport site plan")],
            "sources": [("Building Advice and Appointments, Shire of Harvey", "https://www.harvey.wa.gov.au/build-and-develop/building/meet-with-a-building-officer")]}
