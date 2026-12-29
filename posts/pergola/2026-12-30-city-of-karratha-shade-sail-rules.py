BODY = """
<h2>Do you need a permit for a shade sail?</h2>
<p>Yes. In most of WA, small shade structures can be exempt. But the City of Karratha says <strong>all shade sails need a building permit</strong>. Karratha is in cyclonic wind Region D, so posts and fixings must be engineered. See <a href="/shade-sail-approval-wa">shade sail approval in WA</a>.</p>

<h2>Take it down before a cyclone</h2>
<p>Shade sail fabric is usually water permeable, and the City says sails <strong>must be removed when a cyclone is approaching</strong>. Plan for quick-release fittings and somewhere to store the sail.</p>

<h2>What to lodge</h2>
<ul>
<li>A fully dimensioned site plan at <strong>1:200 or larger</strong>, showing the sail, your boundaries and existing buildings and structures, the sail size and the post heights.</li>
<li><strong>Engineering details</strong> for the posts, plus any connection to your roof.</li>
</ul>
<p>Either the owner or the installer can apply. You can apply uncertified (BA2, up to 25 business days) or certified (BA1, up to 10).</p>

<h2>How close to the boundary?</h2>
<p>There are no set planning setbacks for shade sails. But the City says:</p>
<ul>
<li>The <strong>footings must be wholly inside your lot</strong>.</li>
<li>Think about the impact on your neighbours.</li>
<li>Allow distance from other structures, such as pools.</li>
</ul>

<h2>Can I do it myself?</h2>
<p>Yes. A registered builder isn't needed for shade sails, whatever they cost, because they're a Class 10b structure. You still need the permit and engineering. Building Services: (08) 9186 8555. Councils vary, so check before you build. See <a href="/pergola-vs-patio">pergola vs patio</a> and <a href="/roof-on-pergola-approval">roof on a pergola</a>.</p>
"""

FAQS = [
    ("Do shade sails need a permit in Karratha?",
     "Yes. The City requires a building permit for all shade sails."),
    ("Do I have to take my shade sail down in a cyclone in Karratha?",
     "Yes. The City says shade sails must be removed when a cyclone is approaching."),
    ("How close to the boundary can a shade sail be in Karratha?",
     "There is no set setback, but footings must be wholly inside your lot."),
    ("Do I need a builder for a shade sail in Karratha?",
     "No. A registered builder isn't required for shade sails, but you still need a permit and engineering."),
]


def page(S):
    return {"path": "city-of-karratha-shade-sail-rules.html", "published": "2026-12-30", "type": "Council guide", "icon": "pin",
            "card": "City of Karratha shade sail rules: permit always needed, cyclone removal, plans and setbacks.",
            "title": "City of Karratha Shade Sail Rules (2026)",
            "desc": "City of Karratha shade sail rules: a building permit for every sail, removal before cyclones, site plan and post engineering, footings inside your lot and owner installation.",
            "eyebrow": "Council guide", "h1": "City of Karratha shade sail rules", "crumb": "Karratha shade sails",
            "answer": "<p>In the City of Karratha, <strong>every shade sail needs a building permit</strong>, with engineered posts, because it's a cyclone zone. Sails must be <strong>taken down when a cyclone is coming</strong>. Footings must be inside your lot, and you don't need a registered builder.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shade-sail-approval-wa", "Shade sail approval in WA"), ("/pergola-vs-patio", "Pergola vs patio"), ("/roof-on-pergola-approval", "Roof on a pergola")],
            "sources": [("Shade sails, City of Karratha", "https://www.karratha.wa.gov.au/building-and-land/buildings-and-structures/shade-sails"),
                        ("Building Applications General Information (BIS 001), City of Karratha", "https://www.karratha.wa.gov.au/system/files/bis_001_-_building_applications_-_general_information.pdf")]}
