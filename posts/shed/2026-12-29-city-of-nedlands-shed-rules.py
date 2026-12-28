BODY = """
<h2>Do you need a building permit for a shed?</h2>
<p>Usually yes. Across WA, only a freestanding shed of <strong>10 m&sup2; or less</strong> and no more than 2.4 m high skips the building permit. The City of Nedlands' Building Services team can confirm if you're unsure. See the <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Planning: the R-Code shed rules</h2>
<p>In Nedlands, sheds on residential lots are usually checked against the state R-Code "deemed-to-comply" rules for outbuildings. A shed that meets them doesn't usually need planning approval:</p>
<ul>
<li>All sheds together no bigger than <strong>60 m&sup2;</strong> or <strong>10% of your lot</strong>, whichever is less.</li>
<li>Walls up to <strong>2.4 m</strong> and a ridge up to <strong>4.2 m</strong>.</li>
<li>Not in the street setback area, and set back from side and rear boundaries as the R-Codes require.</li>
</ul>
<p>The City notes that even when no building permit is needed, you may still need planning approval or a "deemed to comply" check from its planners. Heritage-listed places have extra rules.</p>

<h2>Nedlands exemptions worth knowing</h2>
<p>The City's Exempt Development policy (LPP 7.1) lets these go ahead without planning approval:</p>
<ul>
<li><strong>Pool pump shed:</strong> one per lot, up to <strong>10 m&sup2;</strong> and <strong>1.8 m</strong> high, meeting the R-Code outbuilding rules. It doesn't count toward your shed area.</li>
<li><strong>Sea container:</strong> one per lot, up to 6 m long, for storage only, inside your lot and removed within <strong>14 days</strong>. A container kept longer is treated like any other structure.</li>
<li><strong>Animal enclosure:</strong> for small animals or a dog, at least 2 m from boundaries and meeting the R-Code outbuilding rules.</li>
</ul>

<h2>Built without approval?</h2>
<p>The City says unapproved work may need retrospective approval to avoid compliance action. For a house or shed, that's a BA13 building approval certificate. See the <a href="/shed-permit-checklist">shed permit checklist</a> before you apply. Councils vary, so check your lot. See <a href="/shed-vs-garage">shed vs garage</a>.</p>
"""

FAQS = [
    ("How big can a shed be in Nedlands without planning approval?",
     "Usually up to 60 m2 or 10% of your lot, whichever is less, with walls up to 2.4 m and a ridge up to 4.2 m."),
    ("Does a pool pump shed need approval in Nedlands?",
     "Not planning approval, if it is the only one, up to 10 m2 and 1.8 m high, and meets the R-Code outbuilding rules."),
    ("Can I put a sea container on my lot in Nedlands?",
     "Without approval only for up to 14 days, one per lot, up to 6 m long and for storage."),
    ("How do I approve a shed built without a permit in Nedlands?",
     "Apply for a BA13 building approval certificate."),
]


def page(S):
    return {"path": "city-of-nedlands-shed-rules.html", "published": "2026-12-29", "type": "Council guide", "icon": "pin",
            "card": "City of Nedlands shed rules: R-Code limits, pool pump sheds, sea containers and permits.",
            "title": "City of Nedlands Shed Rules (2026)",
            "desc": "City of Nedlands shed rules: building permits, the R-Code 60 m2 or 10% limit, pool pump shed and sea container exemptions under LPP 7.1, and retrospective approval.",
            "eyebrow": "Council guide", "h1": "City of Nedlands shed rules", "crumb": "Nedlands sheds",
            "answer": "<p>In the City of Nedlands, most sheds need a <strong>building permit</strong>. A shed usually needs no planning approval if all sheds total no more than <strong>60 m&sup2; or 10% of your lot</strong>, with walls up to 2.4 m. A small pool pump shed (10 m&sup2;, 1.8 m) is exempt.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/shed-vs-garage", "Shed vs garage")],
            "sources": [("LPP 7.1 Exempt Development, City of Nedlands", "https://www.nedlands.wa.gov.au/documents/829/71-exempt-development"),
                        ("Do I need a permit?, City of Nedlands", "https://www.nedlands.wa.gov.au/development/building/do-i-need-a-permit.aspx")]}
