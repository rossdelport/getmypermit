BODY = """
<h2>When a shed needs a permit in Cottesloe</h2>
<p>The Town of Cottesloe's "Do I need a building permit?" guide says a shed (a Class 10 building) needs a permit if any of these apply:</p>
<ul>
<li>It is bigger than <strong>10 m²</strong>.</li>
<li>It is attached to the house or another building.</li>
<li>It is built from masonry, or contains asbestos.</li>
<li>It is on a vacant lot with no house.</li>
<li>It sits closer to the street than the house.</li>
<li>It is more than <strong>2.4 m high</strong> within 1 m of a boundary.</li>
<li>It is more than <strong>3 m high</strong> when it is 1 m or more from the boundary.</li>
</ul>

<h2>Sheds that don't need one</h2>
<p>A freestanding shed of <strong>10 m² or less</strong> and no more than <strong>2.4 m high</strong> is usually exempt, as long as none of the points above apply. It still has to be built properly and kept off easements. Check yours with the <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Close to the fence</h2>
<p>Height is the thing to watch. Within 1 m of the boundary the limit is 2.4 m. Further back you have up to 3 m before the height alone triggers a permit, but the size rule still applies. More in <a href="/how-close-can-a-shed-be-to-the-fence">how close can a shed be to the fence</a>.</p>

<h2>Planning approval</h2>
<p>A building permit exemption doesn't remove planning rules. Cottesloe has heritage areas and coastal lots, so check with the Town if your shed is in front of the house, on a heritage place, or doesn't meet the normal setbacks. Councils vary on this.</p>

<h2>Taking an old shed down</h2>
<p>Demolishing a Class 10 building under <strong>40 m²</strong> is usually exempt, as long as it isn't masonry, doesn't contain asbestos and isn't heritage listed.</p>
"""

FAQS = [
    ("What size shed can I build without a permit in Cottesloe?",
     "A freestanding shed of 10 m² or less and no more than 2.4 m high is usually exempt."),
    ("Does a shed on the boundary need a permit in Cottesloe?",
     "Only if it's over 10 m² or over 2.4 m high within 1 m of the boundary, or another trigger applies."),
    ("Do I need a permit for a shed in front of my house?",
     "Yes. In Cottesloe, a shed closer to the street than the house needs a permit."),
    ("Do I need a permit to remove an old shed?",
     "Usually not if it's under 40 m², not masonry, has no asbestos and isn't heritage listed."),
]


def page(S):
    return {"path": "town-of-cottesloe-shed-rules.html", "published": "2026-12-06", "type": "Council guide", "icon": "pin",
            "card": "Town of Cottesloe shed rules: the 10 m² and 2.4 m exemption, boundary height limits and when a shed needs a permit.",
            "title": "Town of Cottesloe Shed Rules (2026)",
            "desc": "Town of Cottesloe shed rules: when a shed needs a building permit, the 10 m² and 2.4 m exemption, 2.4 m and 3 m boundary height limits, front sheds and demolition.",
            "eyebrow": "Council guide", "h1": "Town of Cottesloe shed rules", "crumb": "Cottesloe shed rules",
            "answer": "<p>In the Town of Cottesloe, a freestanding shed of <strong>10 m² or less</strong> and no more than <strong>2.4 m high</strong> usually doesn't need a building permit. Anything bigger, attached, masonry, in front of the house or too tall near the boundary does.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/how-close-can-a-shed-be-to-the-fence", "How close can a shed be to the fence"), ("/garden-shed-approval", "Garden shed approval")],
            "sources": [("Do I need a building permit?, Town of Cottesloe", "https://www.cottesloe.wa.gov.au/Profiles/cottesloe/Assets/ClientData/Do-I-need-a-Building-Permit.pdf")]}
