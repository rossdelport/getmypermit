BODY = """
<h2>What counts as a shade structure</h2>
<p>The City of Subiaco's Development Approval Exemptions policy (LPP 7.7) defines a shade structure as an <strong>unenclosed structure with a permeable roof</strong>, built mainly to give shade. It includes:</p>
<ul>
<li>Pergolas</li>
<li>Gazebos</li>
<li>Shade sails and umbrellas</li>
<li>Vergolas (opening louvre roofs)</li>
</ul>
<p>A patio with a solid roof isn't a shade structure. See <a href="/pergola-vs-patio">pergola vs patio</a>.</p>

<h2>When you don't need planning approval</h2>
<p>A shade structure is exempt from planning approval if it is:</p>
<ul>
<li>Behind the <strong>main building line</strong> (the front wall of the house, not counting verandahs, porches, carports or garages).</li>
<li>At least <strong>0.5 m from every boundary</strong>.</li>
<li>No bigger than <strong>20 m&sup2;</strong>.</li>
<li>No higher than <strong>3.0 m</strong>.</li>
</ul>
<p>The policy applies this exemption on all land, including <strong>heritage areas</strong> and places on the Heritage List. If yours is bigger, taller, closer to a boundary or in front of the house, apply for planning approval first.</p>

<h2>Shade sails</h2>
<p>A shade sail counts as a shade structure, so the same 20 m&sup2;, 3.0 m and 0.5 m rules apply to its planning exemption. Measure the area the sail covers, not the fabric size. See <a href="/shade-sail-approval-wa">shade sail approval in WA</a>.</p>

<h2>Taking one down</h2>
<p>LPP 7.7 also exempts the demolition of patios, shade structures and carports from planning approval.</p>

<h2>Building permit</h2>
<p>Planning and building approval are separate. An open pergola with a permeable cover can be exempt from a building permit at state level up to 20 m&sup2; and 2.4 m high, but larger or roofed structures need one. Check with the City's Building Services before you build. Councils vary. See <a href="/roof-on-pergola-approval">putting a roof on a pergola</a>.</p>
"""

FAQS = [
    ("Do I need planning approval for a pergola in Subiaco?",
     "Not if it is behind the main building line, at least 0.5 m from boundaries, no more than 20 m2 and no higher than 3.0 m."),
    ("Is a vergola a shade structure in Subiaco?",
     "Yes. The City's policy lists vergolas with pergolas, gazebos and shade sails."),
    ("Does the pergola exemption apply in Subiaco heritage areas?",
     "Yes. LPP 7.7 applies the shade structure exemption to heritage areas and Heritage List places too."),
    ("Do I need approval to remove a patio in Subiaco?",
     "Not planning approval. Demolition of patios, shade structures and carports is exempt under LPP 7.7."),
]


def page(S):
    return {"path": "city-of-subiaco-shade-structure-rules.html", "published": "2026-12-31", "type": "Council guide", "icon": "pin",
            "card": "City of Subiaco pergola and shade structure rules: 20 m2, 3 m, 0.5 m and heritage areas.",
            "title": "City of Subiaco Pergola and Shade Structure Rules (2026)",
            "desc": "City of Subiaco pergola, gazebo, vergola and shade sail rules: LPP 7.7 planning exemption behind the main building line, 0.5 m from boundaries, up to 20 m2 and 3.0 m, heritage areas included.",
            "eyebrow": "Council guide", "h1": "City of Subiaco pergola and shade structure rules", "crumb": "Subiaco shade structures",
            "answer": "<p>In the City of Subiaco, a pergola, gazebo, vergola or shade sail needs <strong>no planning approval</strong> if it's behind the front of the house, at least <strong>0.5 m</strong> from boundaries, no more than <strong>20 m&sup2;</strong> and no higher than <strong>3.0 m</strong>. This applies in heritage areas too.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/shade-sail-approval-wa", "Shade sail approval in WA"), ("/roof-on-pergola-approval", "Roof on a pergola")],
            "sources": [("Local Planning Policy 7.7 Development Approval Exemptions, City of Subiaco", "https://www.subiaco.wa.gov.au/media/enpewcbj/local-planning-policy-7-7-development-approval-exemptions_.pdf")]}
