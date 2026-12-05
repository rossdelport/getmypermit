BODY = """
<h2>Do patios need a permit in Kalamunda?</h2>
<p>The City of Kalamunda's Information Sheet 1 lists patios, pergolas, vergolas and shade sails as work that needs a building permit, with "some exemptions". In practice the exemptions come from the state Building Regulations, which usually cover small freestanding structures (around 10 m² and 2.4 m high). Most patios attached to a house need a permit. See <a href="/attached-vs-freestanding-patio">attached vs freestanding patios</a>.</p>

<h2>Which form to use</h2>
<table>
<tr><th>Application</th><th>What it means</th><th>City's time limit</th></tr>
<tr><td>Certified (BA1)</td><td>You get a Certificate of Design Compliance from a registered building surveyor first.</td><td>10 business days</td></tr>
<tr><td>Uncertified (BA2)</td><td>The City checks the plans and issues the certificate. Only for houses and Class 10 structures like patios.</td><td>25 business days</td></tr>
</table>
<p>All applications must be lodged online through the City's website.</p>

<h2>What to send</h2>
<ul>
<li>BA1 or BA2 form, and the fees paid.</li>
<li>Site plan at 1:200 or better, showing boundaries, setbacks, existing buildings, north point, street name and stormwater.</li>
<li>Elevations and a cross section at 1:50 or 1:100, showing roof pitch, eave height and ground level.</li>
<li>Engineer's details where needed.</li>
<li>Development approval first, if your patio needs one.</li>
</ul>
<p>The City publishes a "typical layouts for outbuildings, patios and front fences" drawing so you can see the level of detail expected. Our guide to <a href="/patio-plans-for-council">patio plans for council</a> covers the same ground.</p>

<h2>Bushfire areas</h2>
<p>Much of Kalamunda is bushfire prone. Normally that means a BAL assessment, but the City's checklist says detached Class 10a roof structures are exempt from that step. An attached patio may still need to meet the house's BAL rating.</p>

<h2>Turning a patio into a room</h2>
<p>Enclosing a patio to make a family room or sunroom is a "conversion to a habitable room". It needs its own building permit, and the City has a separate information sheet (Sheet 3) on what's required.</p>
"""

FAQS = [
    ("Do I need a permit for a patio in Kalamunda?",
     "Usually yes. The City lists patios as needing a permit, with some exemptions for small freestanding ones."),
    ("How long does a patio permit take in Kalamunda?",
     "Up to 10 business days for a certified BA1, or 25 business days for an uncertified BA2."),
    ("Can I lodge a patio application on paper in Kalamunda?",
     "No. The City says all applications must be lodged online."),
    ("Can I enclose my patio in Kalamunda?",
     "Only with a building permit for a conversion to a habitable room."),
]


def page(S):
    return {"path": "city-of-kalamunda-patio-rules.html", "published": "2026-12-06", "type": "Council guide", "icon": "pin",
            "card": "City of Kalamunda patio rules: when you need a permit, BA1 vs BA2 timeframes, what plans to send and bushfire areas.",
            "title": "City of Kalamunda Patio Rules (2026)",
            "desc": "City of Kalamunda patio and pergola rules: when a building permit is needed, BA1 vs BA2 timeframes, the plans checklist, bushfire prone areas and enclosing a patio.",
            "eyebrow": "Council guide", "h1": "City of Kalamunda patio rules", "crumb": "Kalamunda patio rules",
            "answer": "<p>In the City of Kalamunda, most patios need a building permit, lodged online. The City decides a certified BA1 within <strong>10 business days</strong> and an uncertified BA2 within <strong>25</strong>. Small freestanding patios may be exempt.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/attached-vs-freestanding-patio", "Attached vs freestanding patios"), ("/patio-plans-for-council", "Patio plans for council"), ("/roof-on-pergola-approval", "Putting a roof on a pergola")],
            "sources": [("Building Information Sheet 1: Do I need a building permit?, City of Kalamunda", "https://www.kalamunda.wa.gov.au/docs/default-source/building/information-sheets/1bldinfosheet-faq.pdf"),
                        ("Building Information Sheet 2: Building application checklist, City of Kalamunda", "https://www.kalamunda.wa.gov.au/docs/default-source/building/information-sheets/2bldinfosheet.pdf"),
                        ("Building Information Sheets, City of Kalamunda", "https://www.kalamunda.wa.gov.au/building-development/building/information-sheets")]}
