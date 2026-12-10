BODY = """
<h2>What needs a building permit in Victoria Park</h2>
<p>The Town of Victoria Park's "Do I need a building permit?" sheet lists common jobs. Highlights:</p>
<table>
<tr><th>Work</th><th>Permit?</th></tr>
<tr><td>New house, or adding floor area</td><td>Yes</td></tr>
<tr><td>Structural alterations, or removing a load-bearing wall</td><td>Yes</td></tr>
<tr><td>Freestanding shed or patio up to 10 m² and 2.4 m high</td><td>No</td></tr>
<tr><td>Pergola up to 2.4 m high and 20 m²</td><td>No</td></tr>
<tr><td>Verandahs, decks and shade sails</td><td>Yes</td></tr>
<tr><td>Retaining wall over 150 mm high</td><td>Yes</td></tr>
<tr><td>Re-roofing, even with similar materials</td><td>Yes</td></tr>
<tr><td>Non-structural kitchen, bathroom or laundry renovation</td><td>No</td></tr>
<tr><td>Swimming pool or spa over 300 mm deep, and its fence</td><td>Yes</td></tr>
<tr><td>Side or rear fence up to 1.8 m, behind the front setback (not masonry)</td><td>No</td></tr>
</table>
<p>Note the Town's 150 mm retaining wall trigger and the re-roofing rule. Both catch people out. Planning approval may also be needed, so check the Town's "Do I need development approval?" page too.</p>

<h2>Demolition</h2>
<p>A demolition permit is needed to remove a building, except a freestanding Class 10 building (like a shed) under 40 m² that isn't asbestos, masonry or heritage listed, and is safe to take down. Read <a href="/demolition-permit-wa">demolition permits in WA</a>.</p>

<h2>How long it takes</h2>
<p>The Town has <strong>10 business days</strong> to decide a certified BA1 and <strong>25 business days</strong> for an uncertified BA2 (houses and outbuildings only). If your application is incomplete, the Town may stop the clock, ask for the missing details, or reject it. See <a href="/ba1-vs-ba2">BA1 vs BA2</a>.</p>

<h2>Other things to know</h2>
<ul>
<li>Applications are lodged and tracked online through the Town's e-Services portal.</li>
<li>Home indemnity insurance is needed for residential work over $20,000.</li>
<li>Owner-builders need approval from the Building Commission for work that needs a registered builder.</li>
<li>The builder must lodge a <a href="/ba7-notice-of-completion">BA7 notice of completion</a> within 7 days of finishing.</li>
<li>Building over a service easement may need consent from the water or power authority.</li>
</ul>
"""

FAQS = [
    ("Do I need a permit to re-roof in Victoria Park?",
     "Yes. The Town's sheet says re-roofing needs a building permit, even when you use similar materials."),
    ("How high can a retaining wall be in Victoria Park without a permit?",
     "The Town's sheet says a retaining wall over 150 mm high needs a building permit."),
    ("How long does a building permit take in Victoria Park?",
     "The Town has 10 business days for a certified BA1 and 25 business days for an uncertified BA2."),
    ("Can I lodge a building permit online in Victoria Park?",
     "Yes. The Town takes building applications through its online e-Services portal, where you can also track them."),
]


def page(S):
    return {"path": "town-of-victoria-park-building-permits.html", "published": "2026-12-11", "type": "Council guide", "icon": "pin",
            "card": "Town of Victoria Park building permits: what needs one, the 150 mm retaining wall rule, timeframes and how to lodge.",
            "title": "Town of Victoria Park Building Permits (2026)",
            "desc": "Town of Victoria Park building permits: which jobs need one, the 150 mm retaining wall and re-roofing rules, demolition, BA1 and BA2 timeframes and online lodging.",
            "eyebrow": "Council guide", "h1": "Town of Victoria Park building permits", "crumb": "Victoria Park building permits",
            "answer": "<p>In the Town of Victoria Park, most building work needs a permit, including re-roofing and retaining walls over <strong>150 mm</strong>. Small freestanding sheds (10 m², 2.4 m) and pergolas (20 m², 2.4 m) are exempt. The Town decides a BA1 in 10 business days and a BA2 in 25.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/ba1-vs-ba2", "BA1 vs BA2"), ("/demolition-permit-wa", "Demolition permits in WA"), ("/ba7-notice-of-completion", "BA7 notice of completion")],
            "sources": [("Do I need a Building Permit? (PDF), Town of Victoria Park", "https://www.victoriapark.wa.gov.au/Profiles/vicpark/Assets/ClientData/Documents/Develop_and_Build/Building/Building_information_and_FAQs/Do-I-need-a-Building-Permit.pdf"),
                        ("Building information and FAQs, Town of Victoria Park", "https://www.victoriapark.wa.gov.au/develop-and-build/building/building-information-and-faqs.aspx")]}
