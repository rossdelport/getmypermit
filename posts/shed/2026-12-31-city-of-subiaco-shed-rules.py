BODY = """
<h2>Do you need planning approval for a shed?</h2>
<p>Usually not, if it meets the R-Codes. The City of Subiaco's Development Approval Exemptions policy (LPP 7.7, adopted August 2023) says building an outbuilding that meets the R-Code "deemed-to-comply" rules <strong>doesn't need planning approval</strong>. Unusually, this exemption also applies in <strong>heritage areas</strong> and on places on the City's Heritage List.</p>

<h2>What counts as an outbuilding in Subiaco</h2>
<p>The policy uses the R-Code meaning (an enclosed, non-habitable structure detached from the house) and adds:</p>
<ul>
<li>Garden sheds</li>
<li>Tree houses and cubby houses</li>
<li>Domestic animal enclosures</li>
</ul>
<p>So a large cubby or chicken run is assessed like a shed.</p>

<h2>The R-Code shed rules</h2>
<p>To be exempt, your shed has to meet the standard R-Code outbuilding rules. Under the R-Codes these are usually:</p>
<ul>
<li>All outbuildings together no bigger than <strong>60 m&sup2;</strong> or <strong>10% of the lot</strong>, whichever is less.</li>
<li>Walls up to <strong>2.4 m</strong> and a ridge up to <strong>4.2 m</strong>.</li>
<li>Not in the primary or secondary street setback area, and set back from side and rear boundaries as required.</li>
</ul>
<p>If your shed goes over any of these, you'll need planning approval. See the <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Removing an old shed</h2>
<p>LPP 7.7 also exempts the demolition of outbuildings that aren't masonry and are <strong>under 25 m&sup2;</strong>, again including heritage areas. You may still need a demolition permit under the building rules.</p>

<h2>Building permit</h2>
<p>A planning exemption doesn't remove the need for a building permit. Most sheds over 10 m&sup2; or 2.4 m high need one. See the <a href="/shed-permit-checklist">shed permit checklist</a> and <a href="/garage-building-permit">garage building permits</a>. Councils vary, so check your lot.</p>
"""

FAQS = [
    ("Do I need planning approval for a shed in Subiaco?",
     "Not if it meets the R-Code deemed-to-comply outbuilding rules, even in a heritage area."),
    ("Does a cubby house count as a shed in Subiaco?",
     "Yes. The City's policy counts tree houses, cubby houses and animal enclosures as outbuildings."),
    ("How big can a shed be in Subiaco without approval?",
     "Under the R-Codes, usually up to 60 m2 or 10% of the lot, with walls up to 2.4 m and a ridge up to 4.2 m."),
    ("Do I need approval to remove an old shed in Subiaco?",
     "Not planning approval if it isn't masonry and is under 25 m2, but you may need a demolition permit."),
]


def page(S):
    return {"path": "city-of-subiaco-shed-rules.html", "published": "2026-12-31", "type": "Council guide", "icon": "pin",
            "card": "City of Subiaco shed rules: LPP 7.7 exemption, cubby houses, R-Code limits and demolition.",
            "title": "City of Subiaco Shed Rules (2026)",
            "desc": "City of Subiaco shed rules: no planning approval for R-Code compliant outbuildings under LPP 7.7 (heritage areas too), what counts as an outbuilding, R-Code limits and demolition.",
            "eyebrow": "Council guide", "h1": "City of Subiaco shed rules", "crumb": "Subiaco sheds",
            "answer": "<p>In the City of Subiaco, a shed that meets the R-Code rules needs <strong>no planning approval</strong>, even in heritage areas. That usually means up to <strong>60 m&sup2; or 10% of your lot</strong> with walls up to 2.4 m. Cubby houses and animal enclosures count as sheds. Most sheds still need a building permit.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/garage-building-permit", "Garage building permits")],
            "sources": [("Local Planning Policy 7.7 Development Approval Exemptions, City of Subiaco", "https://www.subiaco.wa.gov.au/media/enpewcbj/local-planning-policy-7-7-development-approval-exemptions_.pdf")]}
