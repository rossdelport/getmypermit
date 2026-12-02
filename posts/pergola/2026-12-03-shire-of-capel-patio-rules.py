BODY = """
<h2>What the Shire calls a patio</h2>
<p>The Shire of Capel's patio sheet says a patio is open-sided, enclosed on no more than two sides, with a roof that keeps out water. It can be attached to the house or freestanding. Not sure which suits you? See <a href="/attached-vs-freestanding-patio">attached vs freestanding patios</a>.</p>

<h2>When you need a building permit</h2>
<p>Only a <strong>freestanding</strong> patio of <strong>10 m² or less</strong> and no more than <strong>2.4 m</strong> high is exempt. Anything bigger, taller or attached to the house needs a building permit. Planning approval may also be needed first, so the Shire suggests checking with its planning team.</p>

<h2>Two ways to apply</h2>
<table>
<tr><th>Application</th><th>Who checks the design</th><th>Shire's time limit</th></tr>
<tr><td>Uncertified (BA2)</td><td>The Shire</td><td>25 business days</td></tr>
<tr><td>Certified (BA1)</td><td>A private building surveyor first</td><td>10 business days</td></tr>
</table>
<p>If the Shire asks for more information, you have up to <strong>21 days</strong> to send it or the application may be refused.</p>

<h2>What to lodge with a BA2</h2>
<ul>
<li>Site plan at 1:200 showing boundaries, distances, drainage, septic, levels and north point.</li>
<li>Floor plan and elevations at 1:100.</li>
<li>Sections at 1:100 and specifications.</li>
<li>Engineer-certified structural plans (footings, frame, tie-downs).</li>
<li>A BAL assessment if you're in a bushfire-prone area.</li>
<li>Registered builder or owner-builder details if the work is $50,000 or more.</li>
</ul>
<p>Our <a href="/patio-plans-for-council">patio plans for council</a> guide explains each drawing.</p>

<h2>Permit life and completion</h2>
<p>A building permit lasts <strong>2 years</strong>, with up to 6 more months on request (fee applies). The builder lodges a BA7 notice within <strong>7 days</strong> of finishing. Questions: Shire of Capel on (08) 9727 0222.</p>
"""

FAQS = [
    ("Do I need a permit for a patio in Capel?",
     "Yes, unless it's freestanding, 10 m² or less and no more than 2.4 m high."),
    ("Does an attached patio need a permit in Capel?",
     "Yes. The exemption only covers small freestanding patios."),
    ("How long does a patio permit take in Capel?",
     "Up to 25 business days for an uncertified BA2, or 10 business days for a certified BA1."),
    ("Do I need engineering for a patio in Capel?",
     "Yes for a BA2. The Shire asks for structural plans signed by an engineer."),
]


def page(S):
    return {"path": "shire-of-capel-patio-rules.html", "published": "2026-12-03", "type": "Council guide", "icon": "pin",
            "card": "Shire of Capel patio rules: the 10 m² freestanding exemption, BA1 vs BA2 timeframes, what plans to lodge and how long a permit lasts.",
            "title": "Shire of Capel Patio Rules (2026)",
            "desc": "Shire of Capel patio rules: when a patio needs a building permit, the 10 m² and 2.4 m exemption, BA1 vs BA2 timeframes, BA2 checklist, engineering and permit expiry.",
            "eyebrow": "Council guide", "h1": "Shire of Capel patio rules", "crumb": "Capel patio rules",
            "answer": "<p>In the Shire of Capel, a patio needs a building permit unless it's <strong>freestanding</strong>, <strong>10 m² or less</strong> and no more than <strong>2.4 m</strong> high. The Shire has up to 25 business days for a BA2 application, or 10 for a certified BA1.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/attached-vs-freestanding-patio", "Attached vs freestanding patio"), ("/patio-plans-for-council", "Patio plans for council"), ("/roof-on-pergola-approval", "Putting a roof on a pergola")],
            "sources": [("Patios information sheet, Shire of Capel", "https://www.capel.wa.gov.au/Profiles/capel/Assets/ClientData/Document-Centre/Building_Services_Information_Sheets/Patios_-_Information_Sheet.pdf")]}
