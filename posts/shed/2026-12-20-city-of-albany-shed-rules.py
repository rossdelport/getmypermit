BODY = """
<h2>Do you need a permit for a garden shed?</h2>
<p>The City of Albany says a garden shed needs a building permit when it is over <strong>2.4 m</strong> high and over <strong>10 m²</strong> in floor area. It must be freestanding, not attached to the house. Check yours with our <a href="/shed-size-checker">shed size checker</a>.</p>
<p>Even if no permit is needed, the shed must still meet building rules. You may also need development approval, so confirm with the City.</p>

<h2>Garages and carports</h2>
<p>Garages and carports always need a building permit in Albany. Development approval may also apply.</p>

<h2>Who can build it?</h2>
<p>Sheds, carports and garages are usually Class 10a. The City says builder registration isn't required for Class 10a work under <strong>$50,000</strong>. Engineering may still be needed. See <a href="/what-is-a-class-10a-building">what is a Class 10a building</a>.</p>

<h2>Water tanks</h2>
<p>For water tanks over <strong>5,000 litres</strong>, a registered structural engineer must certify the plans.</p>

<h2>Water Corporation approval</h2>
<p>You may need Water Corporation approval to protect water and sewer pipes. The City lists some exemptions, including lightweight demountable sheds up to <strong>42 m²</strong>.</p>

<h2>Replacing an old shed?</h2>
<p>Replacing an existing shed doesn't automatically avoid approval. A permit, development approval or both may still be needed.</p>

<h2>Before you build</h2>
<p>Have any development approval, building permit, Water Corporation approval and engineering in place. Permits are generally valid for 2 years. See our <a href="/shed-permit-checklist">shed permit checklist</a>.</p>
"""

FAQS = [
    ("Do I need a permit for a shed in Albany?",
     "Yes, if it is over 2.4 m high and over 10 m² in floor area. It must be freestanding to use the exemption."),
    ("Do I need a registered builder for a shed in Albany?",
     "The City says builder registration isn't required for Class 10a work under $50,000."),
    ("Do water tanks need a permit in Albany?",
     "It depends. Tanks over 5,000 litres need plans certified by a registered structural engineer."),
    ("Do I need Water Corporation approval for a shed in Albany?",
     "Possibly. Lightweight demountable sheds up to 42 m² are listed as exempt."),
]


def page(S):
    return {"path": "city-of-albany-shed-rules.html", "published": "2026-12-20", "type": "Council guide", "icon": "pin",
            "card": "City of Albany shed rules: when a shed needs a permit, builders, water tanks and Water Corporation.",
            "title": "City of Albany Shed Rules (2026)",
            "desc": "City of Albany shed rules: the 2.4 m and 10 m² permit trigger, Class 10a builder rules, water tanks over 5,000 L, Water Corporation exemptions and replacing sheds.",
            "eyebrow": "Council guide", "h1": "City of Albany shed rules", "crumb": "Albany shed rules",
            "answer": "<p>In the City of Albany, a freestanding garden shed needs a building permit when it is over <strong>2.4 m</strong> high and over <strong>10 m²</strong>. Garages and carports always need one. You may also need development approval.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/what-is-a-class-10a-building", "What is a Class 10a building")],
            "sources": [("Sheds, Outbuildings & Water Tanks, City of Albany", "https://www.albany.wa.gov.au/develop-build-do-business/building-structures/sheds-outbuildings-water-tanks.aspx")]}
