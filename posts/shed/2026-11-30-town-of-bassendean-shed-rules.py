
BODY = """
<h2>When a shed needs a permit</h2>
<p>The Town of Bassendean says you need a building permit to build a new shed or garage, to place a sea container on your property, or to change an existing one.</p>
<p>The main exemption is a <strong>freestanding</strong> shed (not attached to anything) that is no more than <strong>10 m²</strong> and has walls no higher than <strong>2.4 m</strong>. See <a href="/garden-shed-approval">garden shed approval</a>.</p>

<h2>Sea containers</h2>
<p>Bassendean groups sea containers with sheds, so placing one on your property needs a building permit too. Read <a href="/sea-container-permit-perth">sea container permits in Perth</a>.</p>

<h2>Re-cladding</h2>
<p>Replacing roof or wall sheets is usually exempt if it's like for like (for example zincalume to Colorbond), the work isn't structural, and the property isn't in a heritage area.</p>

<h2>What to lodge</h2>
<ul>
<li>A BA1 (a private building surveyor certifies it) or a BA2 (the Town does).</li>
<li>Plans: often a site plan, floor plan, elevations and sections. See <a href="/shed-site-plan">what goes on a shed site plan</a>.</li>
<li>Structural details from a registered engineer.</li>
<li>A bushfire (BAL) assessment if you're in a bushfire prone area.</li>
<li>Termite treatment details.</li>
<li>Neighbour consent (BA20 or BA20A) if you'll remove a shared fence, go onto their land, build over the line or dig near their boundary.</li>
</ul>
<p>The Town prefers you email it to mail@bassendean.wa.gov.au. It must reply within <strong>10 business days</strong> for a BA1 or <strong>25</strong> for a BA2.</p>

<h2>Council fees</h2>
<p>The Town's shed sheet lists a BA1 fee of <strong>$121</strong> for work under $50,000, a combined BA2 fee of <strong>$121</strong> under $34,375, and a Building Services Levy of <strong>$61.65</strong> under $45,000. Bigger jobs pay a percentage.</p>

<h2>Other approvals</h2>
<p>A large shed, or one that doesn't meet the R-Codes, may need planning approval first. A shed with a toilet on a septic system needs health approval. A new crossover or use of the verge needs a separate permit from the Town's Asset Services.</p>
"""

FAQS = [
    ("Do I need a permit for a shed in Bassendean?",
     "Yes, unless it's freestanding, no more than 10 m² and has walls no higher than 2.4 m."),
    ("Do I need a permit for a sea container in Bassendean?",
     "Yes. The Town says placing a sea container on your property needs a building permit."),
    ("Can I re-clad my shed without a permit in Bassendean?",
     "Usually yes, if it's like-for-like, non-structural and not in a heritage area."),
    ("How long does Bassendean take to approve a shed?",
     "Up to 10 business days for a certified BA1 and 25 business days for a BA2."),
]


def page(S):
    return {"path": "town-of-bassendean-shed-rules.html", "published": "2026-11-30", "type": "Council guide", "icon": "pin",
            "card": "Town of Bassendean shed rules: the 10 m² and 2.4 m exemption, sea containers, re-cladding, what to lodge and the Town's fees.",
            "title": "Town of Bassendean Shed Rules (2026)",
            "desc": "Town of Bassendean shed, garage and sea container rules: the 10 m² and 2.4 m exemption, like-for-like re-cladding, what to lodge, BAL and termite details, timeframes and fees.",
            "eyebrow": "Council guide", "h1": "Town of Bassendean shed rules", "crumb": "Bassendean shed rules",
            "answer": "<p>In the Town of Bassendean, a shed needs a <strong>building permit</strong> unless it's freestanding, up to <strong>10 m²</strong> and has walls no higher than <strong>2.4 m</strong>. Placing a <strong>sea container</strong> also needs a permit. The Town answers a BA1 within 10 business days and a BA2 within 25.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/garden-shed-approval", "Garden shed approval"), ("/sea-container-permit-perth", "Sea container permits in Perth"), ("/shed-site-plan", "Shed site plan")],
            "sources": [("Building or altering a shed, garage or placing a sea container information sheet, Town of Bassendean", "https://www.bassendean.wa.gov.au/Profiles/bassendean/Assets/ClientData/Document-Centre/Building_Services/Information_Sheets/Building_or_Altering_a_Shed__Garage_or_Placing_a_Sea_Container_-_Information_Sheet.pdf"),
                        ("Building applications and information, Town of Bassendean", "https://www.bassendean.wa.gov.au/develop-build/building-demolition/applications-and-information.aspx")]}
