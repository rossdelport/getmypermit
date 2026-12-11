BODY = """
<h2>Do you need a building permit in the City of Perth?</h2>
<p>Generally, yes. The City of Perth says a permit is needed before most building work, especially anything that could affect the structure, the safety of the people using the building, or how it meets building standards. Schedule 4 of the Building Regulations lists the small jobs that are exempt, usually repairs and maintenance. Even exempt work must still meet building standards. Not sure? See <a href="/what-doesnt-need-a-building-permit">what doesn't need a building permit</a> or call the City on 08 9461 3366.</p>

<h2>BA1 or BA2</h2>
<table>
<tr><th>Application</th><th>Who it's for</th><th>Decision time</th></tr>
<tr><td>BA1 (certified)</td><td>Required for commercial buildings; optional for houses and outbuildings. Needs a Certificate of Design Compliance from a registered building surveyor.</td><td>10 business days</td></tr>
<tr><td>BA2 (uncertified)</td><td>Houses and outbuildings only. A City building surveyor does the technical check and issues the certificate.</td><td>25 business days</td></tr>
</table>
<p>More in <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>Changes in 2026</h2>
<p>From <strong>1 July 2026</strong>, the City of Perth stopped collecting the Construction Training Fund levy. If your job needs it, you pay it straight to the Construction Training Fund through its online portal.</p>

<h2>Things that catch people out</h2>
<ul>
<li><strong>Construction management plans:</strong> if your planning approval asks for one, it must be approved by the City before the building permit can be issued.</li>
<li><strong>Work affecting a neighbour:</strong> if your work crosses the boundary or could affect next door's stability or drainage, you need their consent (BA20) or a court order with your application.</li>
<li><strong>Demolition:</strong> needs a BA5 demolition permit. Apart from a single-storey house, only a licensed demolition contractor can do it.</li>
<li><strong>Battery smoke alarms:</strong> only allowed in limited cases; otherwise you need City approval and a 10-year non-removable battery.</li>
<li><strong>Work on the road or verge</strong> needs a separate approval.</li>
</ul>

<h2>After the work</h2>
<p>A <a href="/ba7-notice-of-completion">BA7 notice of completion</a> must reach the City within 7 days of finishing. The Building Act sets a fine of up to $10,000 for not doing it. The City accepts BA7s by email (under 20 MB). Built something without a permit? A house or outbuilding can be approved after the fact with a BA13 building approval certificate. See <a href="/check-if-building-is-approved">how to check if a building is approved</a>.</p>
"""

FAQS = [
    ("Do I need a building permit in the City of Perth?",
     "For most building work, yes. Only small jobs listed in Schedule 4 of the Building Regulations, mostly repairs and maintenance, are exempt."),
    ("How long does a City of Perth building permit take?",
     "10 business days for a certified BA1 and 25 business days for an uncertified BA2."),
    ("Does the City of Perth collect the CTF levy?",
     "Not since 1 July 2026. You now pay the Construction Training Fund levy directly through its online portal."),
    ("How do I lodge a BA7 with the City of Perth?",
     "By email, with files under 20 MB, within 7 days of finishing the work."),
]


def page(S):
    return {"path": "city-of-perth-building-permits.html", "published": "2026-12-12", "type": "Council guide", "icon": "pin",
            "card": "City of Perth building permits: BA1 or BA2, decision times, the 2026 CTF levy change and BA7 rules.",
            "title": "City of Perth Building Permits (2026)",
            "desc": "City of Perth building permits: when you need one, BA1 vs BA2 and decision times, the July 2026 CTF levy change, demolition, neighbour consent and BA7 completion rules.",
            "eyebrow": "Council guide", "h1": "City of Perth building permits", "crumb": "City of Perth building permits",
            "answer": "<p>In the City of Perth, most building work needs a permit. A certified BA1 is decided in <strong>10 business days</strong> and an uncertified BA2 in <strong>25</strong>. Since 1 July 2026, you pay the Construction Training Fund levy directly, not to the City.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/ba7-notice-of-completion", "BA7 notice of completion"), ("/check-if-building-is-approved", "Check if a building is approved")],
            "sources": [("Permits, licences and approvals, City of Perth", "https://perth.wa.gov.au/building-and-planning/planning-and-building-applications/building-permits-licenses-and-approvals")]}
