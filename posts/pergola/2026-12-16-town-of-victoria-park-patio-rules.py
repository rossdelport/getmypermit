BODY = """
<h2>Does a patio or pergola need a permit?</h2>
<p>The Town of Victoria Park's "do I need a building permit" guide says:</p>
<table>
<tr><th>Structure</th><th>Permit needed?</th></tr>
<tr><td>Freestanding patio, 10 m² or less and 2.4 m or lower</td><td>No</td></tr>
<tr><td>Pergola linked to a house, 2.4 m or lower, 20 m² or less, outside wind regions C and D</td><td>No</td></tr>
<tr><td>Verandahs and decks</td><td>Yes</td></tr>
<tr><td>Shade sail with waterproof cover (like vinyl)</td><td>Treated as a verandah: yes</td></tr>
<tr><td>Shade sail with shade cloth</td><td>Treated as a pergola</td></tr>
</table>
<p>Anything bigger or attached usually needs a permit. Building over an easement may need the service authority's consent. Compare <a href="/pergola-vs-patio">pergolas and patios</a> and <a href="/shade-sail-approval-wa">shade sail approval</a>.</p>

<h2>Check planning first</h2>
<p>The Town asks you to contact its Planning Unit to confirm whether development approval is needed before you lodge the building permit.</p>

<h2>What to lodge (BA2 checklist)</h2>
<ul>
<li>A BA2 form with the builder's name, address, registration number and signature, all owners' signatures, and the total value including GST.</li>
<li>The application fee and Building Services Levy, plus the Construction Training Fund levy if works are over $20,000.</li>
<li>A full site plan: block, streets, boundaries, AHD contours at 500 mm, existing structures and trees, setbacks, retaining walls, septic tanks and floor and ground levels.</li>
<li>Elevations and cross sections showing footings, walls, eaves and roof.</li>
<li>Specifications, signed engineer's details and structural plans certified by a practising structural engineer.</li>
<li>A BAL report if applicable, and home indemnity insurance if works are over $20,000.</li>
<li>The neighbour's consent or a court order, if applicable. See <a href="/patio-on-boundary-wa">patios on the boundary</a>.</li>
</ul>

<h2>How to lodge</h2>
<p>Emailed applications aren't accepted. Industry professionals lodge online. Homeowners lodge in person or by post, as a PDF on a USB stick, or on paper if the whole application is A3 or smaller and 10 pages or fewer. Call (08) 9311 8111.</p>
"""

FAQS = [
    ("Do I need a permit for a patio in Victoria Park?",
     "Not for a freestanding patio of 10 m² or less and 2.4 m or lower. Larger or attached patios, verandahs and decks usually do."),
    ("Do I need a permit for a pergola in Victoria Park?",
     "Not if it's linked to a house, 2.4 m or lower and 20 m² or less, outside wind regions C and D."),
    ("Is a shade sail a patio or pergola in Victoria Park?",
     "A waterproof cover like vinyl makes it a verandah. Shade cloth makes it a pergola."),
    ("Can I email a patio application to Victoria Park?",
     "No. Homeowners lodge in person or by post. Industry professionals lodge online."),
]


def page(S):
    return {"path": "town-of-victoria-park-patio-rules.html", "published": "2026-12-16", "type": "Council guide", "icon": "pin",
            "card": "Town of Victoria Park patio rules: patio and pergola exemptions, shade sails, the BA2 checklist and how to lodge.",
            "title": "Town of Victoria Park Patio Rules (2026)",
            "desc": "Town of Victoria Park patio and pergola rules: the 10 m² and 20 m² exemptions, verandahs and shade sails, the uncertified checklist and how homeowners lodge.",
            "eyebrow": "Council guide", "h1": "Town of Victoria Park patio rules", "crumb": "Victoria Park patio rules",
            "answer": "<p>In the Town of Victoria Park, a freestanding patio of <strong>10 m²</strong> or less and 2.4 m or lower needs no permit, nor does a pergola up to <strong>20 m²</strong> and 2.4 m high. Verandahs and decks need one. Applications can't be emailed.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/shade-sail-approval-wa", "Shade sail approval"), ("/patio-on-boundary-wa", "Patios on the boundary")],
            "sources": [("Common types of building work, Town of Victoria Park", "https://www.victoriapark.wa.gov.au/Profiles/vicpark/Assets/ClientData/Documents/Develop_and_Build/Building/Building_information_and_FAQs/Do-I-need-a-Building-Permit.pdf"),
                        ("Uncertified Building Application Checklist: Patio or Pergola, Town of Victoria Park", "https://www.victoriapark.wa.gov.au/documents/503/patio-or-pergola")]}
