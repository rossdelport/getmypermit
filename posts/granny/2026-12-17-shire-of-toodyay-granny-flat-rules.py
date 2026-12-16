BODY = """
<h2>What Toodyay calls a granny flat</h2>
<p>The Shire of Toodyay calls a granny flat "ancillary accommodation". It's self-contained living space on the same lot as a house, attached or detached. Its Local Planning Policy 2 covers granny flats in every zone, including rural areas where the R-Codes don't apply.</p>

<h2>The main rules</h2>
<ul>
<li>Internal floor area up to <strong>70 m²</strong>.</li>
<li>Up to <strong>2 bedrooms</strong> and 1 bathroom.</li>
<li>Within <strong>20 m</strong> of the main house.</li>
<li>Similar design and look to the house.</li>
<li>Shares the house's driveway.</li>
<li>Behind or in line with the front of the house.</li>
<li>At least 1 extra parking bay for the occupant.</li>
<li>Only 1 granny flat per lot.</li>
</ul>
<p>See also <a href="/granny-flat-parking">granny flat parking</a> and <a href="/granny-flat-setbacks-wa">granny flat setbacks in WA</a>.</p>

<h2>Who can live there</h2>
<p>Under the policy, the granny flat can only be lived in by family members of the people in the main house. Approvals carry a condition to put a notice on the title saying this. The owner pays the cost of that notice.</p>

<h2>Water supply on rural lots</h2>
<p>Where there's no scheme water, the granny flat needs an extra <strong>22,500 litres</strong> of drinking water storage, on top of the <strong>92,000 litres</strong> for the main house.</p>

<h2>Approvals</h2>
<p>You'll usually need planning approval, then a building permit. The Shire can vary the policy where full compliance isn't practical. Talk to the Shire's planning team first. Compare this with <a href="/granny-flat-no-planning-approval">when no planning approval is needed</a> elsewhere in WA. Councils vary.</p>
"""

FAQS = [
    ("How big can a granny flat be in Toodyay?",
     "Up to 70 m² internal floor area, with up to 2 bedrooms and 1 bathroom."),
    ("Who can live in a granny flat in the Shire of Toodyay?",
     "Under Local Planning Policy 2, only family members of the people living in the main house."),
    ("How far can a granny flat be from the house in Toodyay?",
     "Within 20 m of the main house, behind or in line with its front."),
    ("Do I need extra water tanks for a Toodyay granny flat?",
     "Yes, if there's no scheme water: an extra 22,500 litres on top of the house's 92,000 litres."),
]


def page(S):
    return {"path": "shire-of-toodyay-granny-flat-rules.html", "published": "2026-12-17", "type": "Council guide", "icon": "pin",
            "card": "Shire of Toodyay granny flat rules: 70 m² limit, 20 m from the house, family only and water tanks.",
            "title": "Shire of Toodyay Granny Flat Rules (2026)",
            "desc": "Shire of Toodyay granny flat rules under Local Planning Policy 2: 70 m² and 2 bedrooms, within 20 m of the house, shared driveway, family-only occupancy and rural water supply.",
            "eyebrow": "Council guide", "h1": "Shire of Toodyay granny flat rules", "crumb": "Toodyay granny flat rules",
            "answer": "<p>In the Shire of Toodyay, a granny flat can be up to <strong>70 m²</strong> with 2 bedrooms, must be within <strong>20 m</strong> of the house and share its driveway. Only family of the main household can live there, and only one is allowed per lot.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flat with no planning approval"), ("/granny-flat-parking", "Granny flat parking"), ("/granny-flat-setbacks-wa", "Granny flat setbacks in WA")],
            "sources": [("Granny flats and ancillary dwellings, Shire of Toodyay", "https://www.toodyay.wa.gov.au/plan-develop-build/planning/granny-flats-and-ancillary-dwellings.aspx"), ("Local Planning Policy 2: Ancillary Accommodation, Shire of Toodyay", "https://www.toodyay.wa.gov.au/documents/156/ancillary-accommodation")]}
