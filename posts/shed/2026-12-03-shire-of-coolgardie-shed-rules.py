BODY = """
<h2>Do you need planning approval?</h2>
<p>The Shire of Coolgardie's shed fact sheet says you <strong>don't</strong> need planning approval on residential land that already has a house, as long as the shed meets the rules below. You <strong>do</strong> need it if:</p>
<ul>
<li>The shed doesn't meet any one of the rules (a "variation").</li>
<li>It's on a grouped dwelling, caravan park, commercial or industrial site.</li>
<li>You're using a sea container as a shed. See <a href="/sea-container-permit-perth">sea container permits</a>.</li>
</ul>
<p>The Shire won't allow a shed on vacant residential land unless a house is built or being built. Without a house, a shed is treated as storage, not a home shed.</p>

<h2>Small shed rules (10 m² or less)</h2>
<ul>
<li>Only one small shed.</li>
<li>No more than two walls on the boundary.</li>
<li>Walls and roof peak no higher than <strong>2.7 m</strong>.</li>
<li>Not in the street setback, and doesn't eat into required open space or outdoor living area.</li>
</ul>

<h2>Bigger or extra sheds</h2>
<ul>
<li>Total size no more than <strong>60 m²</strong> or <strong>10% of your block</strong>, whichever is smaller.</li>
<li>Walls no higher than <strong>2.4 m</strong> and the roof peak no higher than <strong>4.2 m</strong>.</li>
<li>Not in the street setback.</li>
<li>Set back from side and rear boundaries by about <strong>1 m to 1.5 m</strong>, depending on wall height and length.</li>
</ul>
<p>Check yours with our <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Building permit</h2>
<p>A building permit is needed if the shed is masonry, attached to the house, over <strong>10 m²</strong> or over <strong>2.4 m</strong> high. See the <a href="/shed-permit-checklist">shed permit checklist</a>.</p>

<h2>What to lodge for planning approval</h2>
<ul>
<li>Application form signed by all owners, the checklist and the fee.</li>
<li>Certificate of title less than 6 months old.</li>
<li>Floor plan (1:100), site plan (1:100 or 1:200) and elevations (1:100).</li>
<li>A short report explaining any rule you don't meet.</li>
</ul>
<p>Questions: Shire of Coolgardie on 9080 2111 or planning@coolgardie.wa.gov.au.</p>
"""

FAQS = [
    ("Do I need planning approval for a shed in Coolgardie?",
     "Not on residential land with a house, if the shed meets the size, height and setback rules. Otherwise yes."),
    ("Can I build a shed on a vacant block in Coolgardie?",
     "No. The Shire says a house must exist or be under construction first."),
    ("How big can a shed be in Coolgardie?",
     "All sheds together up to 60 m² or 10% of the block, whichever is smaller, with walls up to 2.4 m and a roof peak up to 4.2 m."),
    ("When does a shed need a building permit in Coolgardie?",
     "When it's masonry, attached, over 10 m² or over 2.4 m high."),
]


def page(S):
    return {"path": "shire-of-coolgardie-shed-rules.html", "published": "2026-12-03", "type": "Council guide", "icon": "pin",
            "card": "Shire of Coolgardie shed rules: no sheds on vacant blocks, 60 m² or 10% size cap, 2.4 m walls, small shed rules and when you need planning approval.",
            "title": "Shire of Coolgardie Shed Rules (2026)",
            "desc": "Shire of Coolgardie shed rules: planning exemptions, the 60 m² or 10% limit, 2.4 m walls and 4.2 m ridge, small sheds up to 10 m², vacant land and building permits.",
            "eyebrow": "Council guide", "h1": "Shire of Coolgardie shed rules", "crumb": "Coolgardie shed rules",
            "answer": "<p>In the Shire of Coolgardie, a shed on residential land with a house doesn't need planning approval if it meets the rules: up to <strong>60 m²</strong> or 10% of the block, walls up to <strong>2.4 m</strong> and a ridge up to <strong>4.2 m</strong>. A building permit is needed if it's over 10 m², over 2.4 m, attached or masonry.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/sea-container-permit-perth", "Sea container permits")],
            "sources": [("Residential sheds and outbuildings fact sheet, Shire of Coolgardie", "https://www.coolgardie.wa.gov.au/documents/12636/factsheet-residential-sheds-and-outbuildings")]}
