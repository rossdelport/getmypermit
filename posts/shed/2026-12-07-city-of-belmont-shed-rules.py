BODY = """
<h2>When a shed needs a building permit</h2>
<p>The City of Belmont says every outbuilding (shed, garage or workshop) needs a building permit <strong>unless</strong> it is:</p>
<ul>
<li>freestanding,</li>
<li>less than <strong>2.4 m</strong> high, and</li>
<li>less than <strong>10 m²</strong> in area.</li>
</ul>
<p>Even an exempt shed must still be built and placed to meet the National Construction Code. Check yours with the <a href="/shed-size-checker">shed size checker</a>. Sheds can't be used for business.</p>

<h2>When planning approval is also needed</h2>
<p>A shed needs development approval in Belmont if it:</p>
<ul>
<li>doesn't meet the R-Codes "deemed-to-comply" rules (for example size, height or boundary setbacks),</li>
<li>doesn't meet Local Planning Scheme No. 15,</li>
<li>is in a heritage area or a Special Development Precinct, or</li>
<li>is on or next to land in the Swan River Trust development control area (usually riverside lots).</li>
</ul>
<p>If you need both approvals, the building permit can't be issued until planning approval is granted and its conditions are met. More in <a href="/how-close-can-a-shed-be-to-the-fence">how close can a shed be to the fence</a>.</p>

<h2>What to send with an uncertified (BA2) application</h2>
<ul>
<li>Site plan at 1:200 or better, showing all buildings, setbacks, ground levels and easements.</li>
<li>Elevations at 1:100.</li>
<li>Floor plan at 1:100.</li>
<li>Structural design certified by a registered structural engineer.</li>
</ul>
<p>With a certified BA1, your private building surveyor decides what's needed and issues a BA3 certificate. If the work is worth over $100,000 you also need a CTF levy receipt. See our <a href="/shed-permit-checklist">shed permit checklist</a>.</p>

<h2>How to apply</h2>
<p>Lodge online through the City's Planning and Building portal, in person at 215 Wright Street, Cloverdale, or by mail. Questions go to building@belmont.wa.gov.au or 9477 7222.</p>
"""

FAQS = [
    ("What size shed can I build without a permit in Belmont?",
     "A freestanding shed under 2.4 m high and under 10 m² doesn't need a building permit."),
    ("Do I need planning approval for a shed in Belmont?",
     "Only if it doesn't meet the R-Codes deemed-to-comply rules, the planning scheme, or it's in a heritage, special precinct or riverside area."),
    ("What plans do I need for a shed permit in Belmont?",
     "For a BA2: a 1:200 site plan, 1:100 elevations and floor plan, and engineer-certified structural details."),
    ("Can I run a business from my shed in Belmont?",
     "No. The City says outbuildings are not to be used for commercial purposes."),
]


def page(S):
    return {"path": "city-of-belmont-shed-rules.html", "published": "2026-12-07", "type": "Council guide", "icon": "pin",
            "card": "City of Belmont shed rules: the 10 m² and 2.4 m exemption, when planning approval applies, and what plans to send.",
            "title": "City of Belmont Shed Rules (2026)",
            "desc": "City of Belmont shed and outbuilding rules: building permit exemption under 10 m² and 2.4 m, when development approval is needed, riverside and heritage lots, and the BA2 plans checklist.",
            "eyebrow": "Council guide", "h1": "City of Belmont shed rules", "crumb": "Belmont shed rules",
            "answer": "<p>In the City of Belmont, a shed needs a building permit unless it's freestanding, under <strong>2.4 m</strong> high and under <strong>10 m²</strong>. Planning approval is only needed if it breaks the R-Codes or planning scheme, or sits in a heritage, special or riverside area.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/how-close-can-a-shed-be-to-the-fence", "How close can a shed be to the fence"), ("/shed-permit-checklist", "Shed permit checklist")],
            "sources": [("Outbuilding, City of Belmont", "https://www.belmont.wa.gov.au/build/demolishing-and-building/approval-for-buildings-and-structures/i-want-to-build/outbuilding")]}
