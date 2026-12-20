BODY = """
<h2>Do you need a building permit for a shed in Geraldton?</h2>
<p>The City of Greater Geraldton says a building permit is always needed for an outbuilding over <strong>10 m&sup2;</strong>. A shed under 10 m&sup2; and no more than 2.4 m high doesn't need one, but may still need planning approval. Check your size with the <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Bigger sheds without planning approval</h2>
<p>Geraldton's Outbuildings policy (updated November 2026) lets you build bigger sheds than the standard R-Codes without a planning application, as long as you stay inside these limits:</p>
<ul>
<li><strong>Standard R-Codes:</strong> up to 60 m&sup2; (or 10% of the lot), 2.4 m walls, 4.2 m ridge.</li>
<li><strong>Geraldton, R10 to R40 lots:</strong> up to 120 m&sup2; (or 20% of the lot), plus up to 30 m&sup2; of open-sided area. Walls up to 3.6 m, ridge up to 4.5 m (5 m if it matches the house).</li>
<li><strong>Geraldton, R5 and below:</strong> up to 210 m&sup2;, plus up to 60 m&sup2; open-sided. Walls up to 4.2 m, ridge up to 5 m (5.5 m if it matches the house).</li>
</ul>
<p>The shed can't sit in the front or side street setback area. Side and rear setbacks can be nil if your neighbour gives written consent. These bigger limits only apply where there's a house on the lot, or one is committed to.</p>

<h2>Rural residential lots</h2>
<p>On Rural Residential land, sheds are exempt from planning approval if all sheds together are no more than <strong>300 m&sup2;</strong>, with up to 120 m&sup2; open-sided, up to 6.5 m high and walls no higher than 4.8 m. See <a href="/rural-shed-approval">rural shed approval</a>.</p>

<h2>Shed on a vacant block</h2>
<p>On vacant residential land, the City usually wants the house slab poured, or a house building permit plus a signed contract starting within 6 months. The side and rear boundaries must be fenced.</p>

<h2>Rules on use</h2>
<p>Sheds are for household use only, not for a business. You can't live in a shed, even short term, unless it's built to house standard.</p>

<h2>What to lodge</h2>
<p>A BA1 or BA2 form, two sets of scaled plans (site plan, floor plan, elevations, cross-section), an engineer's sign-off for steel sheds, and proof of planning approval if needed. Owner-builder approval is needed if the work is over $50,000. See the <a href="/shed-permit-checklist">shed permit checklist</a>.</p>
<p>Councils vary, so check your zoning and R-Code first.</p>
"""

FAQS = [
    ("Do I need a permit for a shed in Geraldton?",
     "A building permit is always needed for a shed over 10 m2. Smaller, low sheds are exempt but may need planning approval."),
    ("How big can a shed be in Geraldton without planning approval?",
     "Usually up to 120 m2 on R10 to R40 lots, or 210 m2 on R5 and below, if it meets the height and setback limits."),
    ("How high can a shed be in Geraldton?",
     "On R10 to R40 lots, walls up to 3.6 m and a ridge up to 4.5 m, or 5 m if it matches the house."),
    ("Can I build a shed before my house in Geraldton?",
     "Usually only once the house slab is poured, or a house permit and building contract are in place."),
]


def page(S):
    return {"path": "city-of-greater-geraldton-shed-rules.html", "published": "2026-12-21", "type": "Council guide", "icon": "pin",
            "card": "City of Greater Geraldton shed rules: size and height limits, rural lots, vacant land and permits.",
            "title": "City of Greater Geraldton Shed Rules (2026)",
            "desc": "City of Greater Geraldton shed rules: when a building permit is needed, the Outbuildings policy size and height limits, rural residential lots, vacant land and what to lodge.",
            "eyebrow": "Council guide", "h1": "City of Greater Geraldton shed rules", "crumb": "Geraldton sheds",
            "answer": "<p>In the City of Greater Geraldton, a shed over <strong>10 m&sup2;</strong> always needs a building permit. Under the City's Outbuildings policy, sheds up to <strong>120 m&sup2;</strong> (R10 to R40) or <strong>210 m&sup2;</strong> (R5 and below) usually need no planning approval if they meet the height and setback limits.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/rural-shed-approval", "Rural shed approval")],
            "sources": [("Local Planning Policy 1.2 Outbuildings (Nov 2026), City of Greater Geraldton", "https://www.cgg.wa.gov.au/documents/1611/lpp-12-outbuildings"),
                        ("BS13 Shed and Outbuilding Information and Checklist, City of Greater Geraldton", "https://www.cgg.wa.gov.au/documents/996/bs13-shed-and-outbuilding-information-and-checklist")]}
