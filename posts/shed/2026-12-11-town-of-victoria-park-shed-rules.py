BODY = """
<h2>When a shed doesn't need a building permit</h2>
<p>The Town of Victoria Park treats sheds, garages and carports as Class 10 outbuildings. A shed is exempt only if it is <strong>all</strong> of these:</p>
<ul>
<li>Freestanding, not attached to the house or another building.</li>
<li><strong>10 m²</strong> or less in floor area.</li>
<li>No more than <strong>2.4 m</strong> high if within 1 m of a boundary, or no more than <strong>3 m</strong> high if 1 m or more from the boundary.</li>
<li>Not built of masonry.</li>
<li>Not closer to the street than the front of the house.</li>
</ul>
<p>The Town's sheet also lists freestanding sheds up to 10 m² and 2.4 m high as exempt. Bigger than 10 m²? You'll need a permit. Check with our <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Sheds that always need a permit</h2>
<table>
<tr><th>Shed type</th><th>Permit needed?</th></tr>
<tr><td>Attached to another building</td><td>Yes</td></tr>
<tr><td>Over 10 m²</td><td>Yes</td></tr>
<tr><td>Too high for its distance from the boundary</td><td>Yes</td></tr>
<tr><td>Masonry or asbestos</td><td>Yes</td></tr>
<tr><td>On vacant land</td><td>Yes</td></tr>
<tr><td>In front of the house's front line</td><td>Yes</td></tr>
</table>
<p>Turning a shed into a room or a place to live is a change of use. It needs a building permit and an occupancy permit. Not sure what counts as Class 10? Read <a href="/what-is-a-class-10a-building">what is a Class 10a building</a>.</p>

<h2>Removing an old shed</h2>
<p>You don't need a demolition permit to take down a freestanding shed under 40 m², as long as it isn't asbestos, masonry or heritage listed and is safe to remove.</p>

<h2>Applying</h2>
<p>Lodge online through the Town's e-Services portal. The Town has 10 business days for a certified BA1 and 25 for an uncertified BA2. Building over a service easement may need the authority's consent, and planning approval may also apply. Our <a href="/shed-permit-checklist">shed permit checklist</a> lists what to include.</p>
"""

FAQS = [
    ("How big can a shed be in Victoria Park without a permit?",
     "Up to 10 m², freestanding, not masonry, behind the front of the house, and no higher than 2.4 m near a boundary or 3 m further away."),
    ("Does a masonry shed need a permit in Victoria Park?",
     "Yes. The Town's sheet says any masonry or asbestos outbuilding needs a building permit, whatever its size."),
    ("Do I need a permit to remove a shed in Victoria Park?",
     "Not for a freestanding shed under 40 m² that isn't asbestos, masonry or heritage listed and is safe to remove."),
    ("Can I build a shed on vacant land in Victoria Park without a permit?",
     "No. The Town says an outbuilding on vacant land always needs a building permit."),
]


def page(S):
    return {"path": "town-of-victoria-park-shed-rules.html", "published": "2026-12-11", "type": "Council guide", "icon": "pin",
            "card": "Town of Victoria Park shed rules: the 10 m² exemption, 2.4 m or 3 m height by boundary distance, and removing old sheds.",
            "title": "Town of Victoria Park Shed Rules (2026)",
            "desc": "Town of Victoria Park shed rules: when a shed needs a building permit, the 10 m² limit, 2.4 m or 3 m heights, masonry and vacant land rules, demolition and how to apply.",
            "eyebrow": "Council guide", "h1": "Town of Victoria Park shed rules", "crumb": "Victoria Park shed rules",
            "answer": "<p>In the Town of Victoria Park, a shed needs no building permit if it's freestanding, <strong>10 m²</strong> or less, not masonry, behind the front of the house, and no higher than 2.4 m within 1 m of a boundary (3 m further away). Anything else needs a permit.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/what-is-a-class-10a-building", "What is a Class 10a building?")],
            "sources": [("Do I need a Building Permit? (PDF), Town of Victoria Park", "https://www.victoriapark.wa.gov.au/Profiles/vicpark/Assets/ClientData/Documents/Develop_and_Build/Building/Building_information_and_FAQs/Do-I-need-a-Building-Permit.pdf"),
                        ("Building information and FAQs, Town of Victoria Park", "https://www.victoriapark.wa.gov.au/develop-and-build/building/building-information-and-faqs.aspx")]}
