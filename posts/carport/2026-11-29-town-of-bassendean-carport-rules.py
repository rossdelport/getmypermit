
BODY = """
<h2>When a carport needs a permit</h2>
<p>The Town of Bassendean says you need a building permit for a new carport or for changes to an existing one. The Town counts a carport as any open-sided structure that cars park under.</p>
<p>The only common exemption is a <strong>freestanding</strong> structure no more than <strong>10 m²</strong> and <strong>2.4 m</strong> high. That's smaller than a normal single carport, so nearly every carport needs a permit. See <a href="/carport-size-without-approval">carport size without approval</a>.</p>

<h2>Re-roofing</h2>
<p>Replacing the roof sheets is usually exempt if it's like for like (for example zincalume to Colorbond), the work isn't structural, and the property isn't in a heritage area. Changing the frame needs a permit. See <a href="/replacing-a-carport">replacing a carport</a>.</p>

<h2>What to lodge</h2>
<ul>
<li>A BA1 (certified by a private building surveyor) or a BA2 (the Town checks it).</li>
<li>Plans the certifier asks for: often a site plan, floor plan, elevations and sections.</li>
<li>Structural details from a registered engineer.</li>
<li>A bushfire (BAL) assessment if your property is in a bushfire prone area.</li>
<li>Termite treatment details.</li>
<li>Neighbour consent (BA20 or BA20A) if you'll remove a shared fence, go onto their land or build over the boundary. See <a href="/carport-neighbour-permission">neighbour permission for a carport</a>.</li>
</ul>
<p>The Town prefers applications by email to mail@bassendean.wa.gov.au. It must reply within <strong>10 business days</strong> for a BA1 or <strong>25</strong> for a BA2.</p>

<h2>Driveways and verges</h2>
<p>If your carport needs a new crossover, uses the verge during building, connects to the street drains or is near a verge tree, you need a separate permit from the Town's Asset Services. You can apply online.</p>

<h2>Council fees</h2>
<p>The Town's sheet lists a BA1 fee of <strong>$121</strong> for work under $50,000, a combined BA2 fee of <strong>$121</strong> under $34,375, and a Building Services Levy of <strong>$61.65</strong> under $45,000.</p>

<h2>Planning approval</h2>
<p>A carport in front of the house, or one that doesn't meet the R-Codes, may need planning (development) approval first. Heritage places need heritage approval too. The Town suggests getting these before you lodge for the building permit.</p>
"""

FAQS = [
    ("Do I need a permit for a carport in Bassendean?",
     "Almost always. Only freestanding structures up to 10 m² and 2.4 m high are exempt, which is smaller than most carports."),
    ("Can I replace my carport roof without a permit in Bassendean?",
     "Usually yes, if it's like for like, non-structural and not in a heritage area."),
    ("Do I need a separate permit for a new driveway crossover in Bassendean?",
     "Yes. Crossovers, verge use, street drain connections and verge tree protection need a separate permit from the Town's Asset Services."),
    ("How long does a Bassendean carport permit take?",
     "Up to 10 business days for a certified BA1 or 25 business days for a BA2."),
]


def page(S):
    return {"path": "town-of-bassendean-carport-rules.html", "published": "2026-11-29", "type": "Council guide", "icon": "pin",
            "card": "Town of Bassendean carport rules: why nearly every carport needs a permit, re-roofing, crossover permits and the Town's fees.",
            "title": "Town of Bassendean Carport Rules (2026)",
            "desc": "Town of Bassendean carport rules: the 10 m² exemption, like-for-like re-roofing, what to lodge, BAL and termite details, crossover and verge permits, timeframes and fees.",
            "eyebrow": "Council guide", "h1": "Town of Bassendean carport rules", "crumb": "Bassendean carport rules",
            "answer": "<p>In the Town of Bassendean, almost every carport needs a <strong>building permit</strong>. Only freestanding structures up to <strong>10 m²</strong> and <strong>2.4 m</strong> high are exempt. A new crossover or use of the verge needs a <strong>separate</strong> permit from the Town.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-size-without-approval", "Carport size without approval"), ("/replacing-a-carport", "Replacing a carport"), ("/carport-neighbour-permission", "Neighbour permission for a carport")],
            "sources": [("Building or altering a patio or carport information sheet, Town of Bassendean", "https://www.bassendean.wa.gov.au/Profiles/bassendean/Assets/ClientData/Document-Centre/Building_Services/Information_Sheets/Building_or_Altering_a_Patio_or_Carport_-_Information_Sheet.pdf"),
                        ("Building applications and information, Town of Bassendean", "https://www.bassendean.wa.gov.au/develop-build/building-demolition/applications-and-information.aspx")]}
