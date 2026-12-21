BODY = """
<h2>Do you need a building permit for a deck in Capel?</h2>
<p>Yes. The Shire of Capel says a building permit is needed for <strong>any deck</strong>, no matter how high it sits off the ground. That's stricter than many people expect. See <a href="/deck-building-permit">deck building permits</a>.</p>

<h2>When you need an engineer</h2>
<p>Only decks raised more than <strong>500 mm</strong> above natural ground need a structural engineer's sign-off. That applies whatever the deck is made of, timber or steel. For more on heights, see <a href="/deck-height-rules">deck height rules</a>.</p>

<h2>Certified or uncertified</h2>
<ul>
<li><strong>Uncertified (BA2):</strong> the Shire checks the plans and issues the Certificate of Design Compliance. Up to <strong>25 business days</strong>.</li>
<li><strong>Certified (BA1):</strong> a private building surveyor certifies the plans first. Up to <strong>10 business days</strong>.</li>
</ul>
<p>If the Shire asks for more details, you usually have 21 calendar days to send them.</p>

<h2>What to lodge</h2>
<ul>
<li>BA2 form and fees. Development or health approval first, if needed.</li>
<li>Site plan (1:200): deck size and position, distances to boundaries, other buildings, stormwater and septic, ground levels and any cut and fill.</li>
<li>Elevations (1:100): decking type and materials, heights from ground and floor levels.</li>
<li>Sections (1:100): how the decking, floor, footings and beams are built.</li>
<li>Specifications showing the Australian Standards you'll build to.</li>
</ul>

<h2>Roof over the deck?</h2>
<p>Adding a solid roof makes it a patio, which has its own rules. An open pergola with a roof that lets water through is treated as a shade structure. See <a href="/pergola-vs-patio">pergola vs patio</a>.</p>

<h2>After you build</h2>
<p>Permits last 2 years, with a possible 6 month extension. The builder lodges a BA7 Notice of Completion within 7 days of finishing.</p>
<p>Councils vary, so check your lot before you build.</p>
"""

FAQS = [
    ("Do I need a permit for a deck in Capel?",
     "Yes. The Shire says any deck needs a building permit, whatever its height."),
    ("When does a deck need an engineer in Capel?",
     "When it is raised more than 500 mm above natural ground level, whatever the material."),
    ("How long does a deck permit take in Capel?",
     "Up to 25 business days uncertified or 10 business days certified."),
    ("What plans do I need for a deck in Capel?",
     "A site plan at 1:200, elevations and sections at 1:100, and specifications."),
]


def page(S):
    return {"path": "shire-of-capel-deck-rules.html", "published": "2026-12-22", "type": "Council guide", "icon": "pin",
            "card": "Shire of Capel deck rules: permits for every deck, engineer over 500 mm, timeframes and plans.",
            "title": "Shire of Capel Deck Rules (2026)",
            "desc": "Shire of Capel deck rules: a building permit for any deck, engineer sign-off over 500 mm, BA1 vs BA2 timeframes, what plans to lodge and roofs over decks.",
            "eyebrow": "Council guide", "h1": "Shire of Capel deck rules", "crumb": "Capel decks",
            "answer": "<p>The Shire of Capel says <strong>every deck</strong> needs a building permit, whatever its height. Decks more than <strong>500 mm</strong> above natural ground also need a structural engineer's sign-off. Approval takes up to 25 business days uncertified.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/deck-building-permit", "Deck building permits"), ("/deck-height-rules", "Deck height rules"), ("/pergola-vs-patio", "Pergola vs patio")],
            "sources": [("Decks Building Information Sheet, Shire of Capel", "https://www.capel.wa.gov.au/Profiles/capel/Assets/ClientData/Document-Centre/Building_Services_Information_Sheets/Decks_-_Information_Sheet.pdf"),
                        ("Unenclosed Structures Planning Information Sheet, Shire of Capel", "https://www.capel.wa.gov.au/Profiles/capel/Assets/ClientData/Document-Centre/Building_Services_Information_Sheets/NEW_INFO_SHEETS/Unenclosed_Structures_Information_Sheet.pdf")]}
