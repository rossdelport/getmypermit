BODY = """
<h2>When a shed doesn't need a building permit</h2>
<p>The Town of Mosman Park says you don't need a building permit for a freestanding shed (a Class 10a building) if it is:</p>
<ul>
<li><strong>10 m²</strong> or smaller in floor area.</li>
<li>No more than <strong>2.4 m</strong> high.</li>
<li>Not in wind region C or D.</li>
</ul>
<p>Anything bigger needs a permit. Planning approval may also be needed, so check the Town's "do I need approval" page too. Not sure what counts as Class 10a? See <a href="/what-is-a-class-10a-building">what is a Class 10a building</a>.</p>

<h2>What the Town asks for</h2>
<ul>
<li><strong>Structural engineer certification</strong> is always required for a shed in Mosman Park.</li>
<li>A site plan, elevations and the right BA1 or BA2 form.</li>
<li>An owner-builder certificate if you're building it yourself and the work is over $20,000.</li>
<li>An Infrastructure Protection Bond for projects over $20,000, to cover damage to footpaths and verges.</li>
</ul>
<p>Our <a href="/shed-permit-checklist">shed permit checklist</a> covers the rest.</p>

<h2>How long it takes</h2>
<p>A certified BA1 is usually decided in 10 working days, and an uncertified BA2 in 25. If the Town asks for more information, you have up to 21 calendar days to supply it, or the application may be refused.</p>

<h2>On site</h2>
<ul>
<li>Using the verge for materials or a skip needs a Permit for Activity on Thoroughfare.</li>
<li>Check for pipes and cables with Water Corporation, Western Power and Before You Dig.</li>
<li>Noisy work is only allowed 7am to 7pm, Monday to Saturday. None on Sundays or public holidays.</li>
<li>Lodge a BA7 notice of completion when the shed is finished.</li>
</ul>
<p>Apply by email to admin@mosmanpark.wa.gov.au or call (08) 9383 6600. Check your size first with our <a href="/shed-size-checker">shed size checker</a>.</p>
"""

FAQS = [
    ("How big can a shed be in Mosman Park without a permit?",
     "Up to 10 m² in floor area and no more than 2.4 m high, as long as it's freestanding and not in wind region C or D."),
    ("Does a Mosman Park shed need an engineer?",
     "Yes. The Town says structural engineer certification is always required for a shed."),
    ("Is there a bond for building a shed in Mosman Park?",
     "An Infrastructure Protection Bond applies to projects over $20,000, to cover any damage to the verge or footpath."),
    ("How long does a shed permit take in Mosman Park?",
     "Usually 10 working days for a certified BA1 or 25 for an uncertified BA2, once the application is complete."),
]


def page(S):
    return {"path": "town-of-mosman-park-shed-rules.html", "published": "2026-12-10", "type": "Council guide", "icon": "pin",
            "card": "Town of Mosman Park shed rules: the 10 m² and 2.4 m exemption, engineer certification, the bond and how to apply.",
            "title": "Town of Mosman Park Shed Rules (2026)",
            "desc": "Town of Mosman Park shed rules: when a shed needs a building permit, the 10 m² and 2.4 m limits, engineer certification, the infrastructure bond, timeframes and how to apply.",
            "eyebrow": "Council guide", "h1": "Town of Mosman Park shed rules", "crumb": "Mosman Park shed rules",
            "answer": "<p>In the Town of Mosman Park, a freestanding shed of <strong>10 m²</strong> or less and no more than <strong>2.4 m</strong> high doesn't need a building permit. Bigger sheds do, and the Town always asks for structural engineer certification.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/what-is-a-class-10a-building", "What is a Class 10a building?")],
            "sources": [("Building a shed or outbuilding, Town of Mosman Park", "https://www.mosmanpark.wa.gov.au/build/building-or-renovating/building-a-shed-or-outbuilding/")]}
