BODY = """
<h2>Patio or pergola?</h2>
<p>The City of Fremantle says a pergola with a waterproof roof, such as Colorbond or polycarbonate sheeting, is classed as a <strong>patio</strong>. See <a href="/pergola-vs-patio">pergola vs patio</a> and <a href="/roof-on-pergola-approval">putting a roof on a pergola</a>.</p>

<h2>Do you need planning approval?</h2>
<p>The City says that <strong>most of the time</strong> you won't need planning (development) approval for a patio if it meets:</p>
<ul>
<li>the R-Codes deemed-to-comply rules,</li>
<li>Local Planning Policy 1.7 (development exempt from planning approval), and</li>
<li>Local Planning Policy 2.9 (residential streetscapes), plus the local planning scheme.</li>
</ul>
<p>Heritage-listed places and heritage areas are different. Work there usually needs planning approval so heritage staff can check it.</p>

<h2>Patios on heritage-listed homes</h2>
<p>Under LPP 1.7, a patio on a house listed as <strong>Level 3</strong> on the City's Heritage List can skip planning approval if it:</p>
<ul>
<li>sits between the house and the rear boundary (not in a side-street setback),</li>
<li>is no more than <strong>3 m</strong> high,</li>
<li>meets the R-Codes deemed-to-comply rules, and</li>
<li>is freestanding, or only fixed to the house wall without other changes.</li>
</ul>
<p>Higher heritage levels, State Register places and some special control areas don't get this exemption.</p>

<h2>Building permit</h2>
<p>The City says a building permit is <strong>typically still needed</strong>, depending on the size and materials. Patios use the City's Class 10a checklist. Small freestanding patios of 10 m² or less and no more than 2.4 m high are usually exempt under state rules. The City has <strong>10 business days</strong> for a certified (BA1) application and <strong>25</strong> for an uncertified (BA2) one.</p>
<p>The City's streetscape policy also reminds you that patios must meet building code fire separation rules, including non-combustible materials near boundaries. See <a href="/patio-on-boundary-wa">patios on the boundary</a>.</p>

<h2>Talk to a planner</h2>
<p>You can speak to a Duty Planner by phone, or book an in-person appointment, between 10am and 3pm weekdays on 1300 693 736.</p>
"""

FAQS = [
    ("Do I need planning approval for a patio in Fremantle?",
     "Usually not, if it meets the R-Codes and the City's exemption and streetscape policies. Heritage places usually do need it."),
    ("Do I need a building permit for a patio in Fremantle?",
     "Typically yes. Small freestanding patios of 10 m² or less and up to 2.4 m high are usually exempt."),
    ("Is a pergola with a roof a patio in Fremantle?",
     "Yes. The City classes a pergola with a waterproof roof like Colorbond or polycarbonate as a patio."),
    ("Can I build a patio on a heritage-listed house in Fremantle?",
     "On a Level 3 listed house, a rear patio up to 3 m high that meets the R-Codes can be exempt from planning approval."),
]


def page(S):
    return {"path": "city-of-fremantle-patio-rules.html", "published": "2026-12-05", "type": "Council guide", "icon": "pin",
            "card": "City of Fremantle patio rules: when planning approval is needed, heritage patio exemptions, roofed pergolas and building permits.",
            "title": "City of Fremantle Patio Rules (2026)",
            "desc": "City of Fremantle patio rules: planning exemptions under LPP 1.7 and 2.9, heritage Level 3 patios up to 3 m, roofed pergolas classed as patios, building permits and timeframes.",
            "eyebrow": "Council guide", "h1": "City of Fremantle patio rules", "crumb": "Fremantle patio rules",
            "answer": "<p>In the City of Fremantle, most patios don't need planning approval if they meet the R-Codes and the City's exemption policies, but heritage places usually do. A building permit is typically still needed. A pergola with a waterproof roof counts as a patio.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/roof-on-pergola-approval", "Putting a roof on a pergola"), ("/patio-on-boundary-wa", "Patio on the boundary")],
            "sources": [("Planning FAQs, City of Fremantle", "https://www.fremantle.wa.gov.au/planning-and-building/planning-and-building-applications/planning/planning-faqs/"),
                        ("Local Planning Policy 1.7 Development Exempt from Planning Approval, City of Fremantle", "https://www.fremantle.wa.gov.au/wp-content/uploads/2026/03/LPP-1.7-Development-Exempt-From-Planning-Approval.pdf"),
                        ("Information for building approvals, City of Fremantle", "https://www.fremantle.wa.gov.au/planning-and-building/planning-and-building-applications/building/information-for-building-approvals/")]}
