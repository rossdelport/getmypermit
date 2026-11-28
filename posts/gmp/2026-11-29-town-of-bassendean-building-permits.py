
BODY = """
<h2>When you need a building permit</h2>
<p>The Town of Bassendean says you need a building permit before you start building work, unless the work is exempt. You also need a demolition permit before pulling a building down, with a few small exceptions.</p>

<h2>What Bassendean says is exempt</h2>
<p>The Town's exempt works sheet lists these common jobs that usually don't need a permit:</p>
<ul>
<li><strong>Patios, sheds and gazebos</strong> that stand on their own and are no more than <strong>10 m²</strong> and <strong>2.4 m</strong> high.</li>
<li><strong>Pergolas and shade sails</strong> on a house, no more than <strong>20 m²</strong> and <strong>2.4 m</strong> high.</li>
<li><strong>Fences</strong> that aren't masonry and are no more than <strong>1.8 m</strong> high. Front fences may still need planning approval, and any pool fence needs a permit.</li>
<li><strong>Retaining walls</strong> no more than <strong>500 mm</strong> high that don't hold up another structure.</li>
<li><strong>Rainwater tanks</strong> up to <strong>5,000 litres</strong>, and solar panels or hot water systems on a house or its outbuilding (but not the stands or towers they sit on).</li>
<li><strong>Masts and antennas</strong> up to 3 m freestanding, or 2 m above where they attach to a building.</li>
<li><strong>Cosmetic work</strong> like cabinets and non-structural repairs.</li>
</ul>
<p>A pool or spa that can hold more than <strong>30 cm</strong> of water always needs a permit, including portable and inflatable pools. Exempt work still has to meet the building rules and the R-Codes, and may still need planning approval. More on this in <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a>.</p>

<h2>Demolition</h2>
<p>You may not need a demolition permit to take down a patio, shed, pool or similar structure of up to <strong>40 m²</strong>, as long as it's safe (for example, no asbestos) and the building isn't under a heritage order. Bigger jobs use a BA5 form. See <a href="/demolition-permit-wa">demolition permits in WA</a>.</p>

<h2>BA1 or BA2</h2>
<p>Every permit comes with a Certificate of Design Compliance. Lodge a <strong>BA1</strong> if a private building surveyor gives you the certificate, or a <strong>BA2</strong> if you want the Town to do it. The Town must answer a BA1 within <strong>10 business days</strong> and a BA2 within <strong>25 business days</strong>. Not sure which? Read <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>How to lodge</h2>
<p>The Town prefers applications by email to mail@bassendean.wa.gov.au. Paper copies are accepted but slow things down. If your work touches a neighbour's land or fence, you'll need their consent on a BA20 or BA20A form.</p>

<h2>Council fees</h2>
<p>The Town's information sheets list these fees (check the current schedule before you lodge):</p>
<ul>
<li>BA1 application fee: <strong>$121</strong> for work under $50,000, or 0.19% above that.</li>
<li>BA2 (permit and certificate together): <strong>$121</strong> for work under $34,375, or 0.32% above that.</li>
<li>Building Services Levy: <strong>$61.65</strong> for work under $45,000, or 0.137% above that.</li>
<li>Construction Training Fund levy: 0.2% for work over $100,000, paid to the CTF before the permit is issued.</li>
</ul>

<h2>Built something without a permit?</h2>
<p>Bassendean has an information sheet on getting approval for unauthorised work. This usually means a building approval certificate (BA13). Call the Town on (08) 9377 8000.</p>
"""

FAQS = [
    ("Do I need a building permit in Bassendean?",
     "Yes, for most building and demolition work. Small jobs like a freestanding shed under 10 m² and 2.4 m high are usually exempt."),
    ("How long does Bassendean take to issue a permit?",
     "The Town must respond within 10 business days for a certified BA1 and 25 business days for an uncertified BA2."),
    ("How do I lodge a building permit in Bassendean?",
     "The Town prefers you email it to mail@bassendean.wa.gov.au. Paper is accepted but slower."),
    ("Can I knock down a shed in Bassendean without a permit?",
     "Usually yes if it's 40 m² or less, safe to remove (no asbestos) and not under a heritage order."),
]


def page(S):
    return {"path": "town-of-bassendean-building-permits.html", "published": "2026-11-29", "type": "Council guide", "icon": "pin",
            "card": "Town of Bassendean building permits: what's exempt, BA1 vs BA2 timeframes, how to lodge by email and the Town's fees.",
            "title": "Town of Bassendean Building Permits (2026)",
            "desc": "Town of Bassendean building permits: which jobs are exempt, demolition under 40 m², BA1 and BA2 timeframes, lodging by email, neighbour consent and the Town's listed fees.",
            "eyebrow": "Council guide", "h1": "Town of Bassendean building permits", "crumb": "Bassendean building permits",
            "answer": "<p>In the Town of Bassendean you need a <strong>building permit</strong> for most work. Small jobs are exempt, like a freestanding shed or patio up to <strong>10 m²</strong> and <strong>2.4 m</strong> high. The Town answers a BA1 within <strong>10</strong> business days and a BA2 within <strong>25</strong>, and prefers you lodge by email.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/what-doesnt-need-a-building-permit", "What doesn't need a building permit"), ("/ba1-vs-ba2", "BA1 vs BA2"), ("/demolition-permit-wa", "Demolition permits in WA")],
            "sources": [("Building applications and information, Town of Bassendean", "https://www.bassendean.wa.gov.au/develop-build/building-demolition/applications-and-information.aspx"),
                        ("Exempt building works information sheet, Town of Bassendean", "https://www.bassendean.wa.gov.au/Profiles/bassendean/Assets/ClientData/Document-Centre/Information_Sheets/Exempt_Building_Works_-_Information_Sheet.pdf"),
                        ("Building or altering a patio or carport information sheet, Town of Bassendean", "https://www.bassendean.wa.gov.au/Profiles/bassendean/Assets/ClientData/Document-Centre/Building_Services/Information_Sheets/Building_or_Altering_a_Patio_or_Carport_-_Information_Sheet.pdf")]}
