BODY = """
<h2>The Shire's tiny home policy</h2>
<p>The Shire of Manjimup adopted Policy 5.1.16 in May 2025 for living temporarily in a caravan or tiny home on wheels on private land. It is aimed at the housing crisis and cost of living, but it is <strong>not</strong> for permanent living. It only covers homes on wheels. Fixed tiny homes without wheels are treated as buildings. See <a href="/wheels-vs-fixed-tiny-home">wheels vs fixed tiny homes</a>.</p>

<h2>Who it's for</h2>
<ul>
<li>Temporary housing after a natural disaster.</li>
<li>Staying on site while you build or renovate a house.</li>
<li>Supporting someone ageing in place.</li>
<li>Other personal circumstances the Shire considers.</li>
</ul>
<p>Short-term tourist stays in a caravan won't be supported. Read <a href="/rent-out-tiny-home-wa">renting out a tiny home in WA</a>.</p>

<h2>How long you can stay</h2>
<ul>
<li>Approval lasts up to <strong>2 years</strong>.</li>
<li>You can get one more 2-year approval, so <strong>4 years</strong> in total. After that it won't be renewed.</li>
<li>One caravan or tiny home per property. A second one needs Council's decision and can't be approved for more than 3 months.</li>
</ul>
<p>Work out your timeline with the <a href="/tiny-home-stay-calculator">tiny home stay calculator</a>.</p>

<h2>Where it can go</h2>
<p>It must meet the zone setbacks in the Shire's planning scheme or the R-Codes. If you want to be closer to a boundary, the neighbours are asked for comment over 21 days, and an objection sends it to Council.</p>

<h2>What you need to show</h2>
<ul>
<li>You own the land or have the owner's written permission.</li>
<li>Access to power, water, sewage disposal and cooking before you move in.</li>
<li>A site plan, floor plan and photos of the facilities, and proof of electrical safety.</li>
<li>A waste management plan.</li>
<li>On vacant land, how you'll stay self-contained.</li>
<li>In a bushfire prone area, a basic emergency evacuation plan.</li>
</ul>
<p>Any fixed structures, like a rainwater tank, need a building permit, and a new septic system needs a wastewater permit. Everything installed must be removed when the approval ends unless the Shire agrees otherwise.</p>

<h2>If you're refused</h2>
<p>You can apply to the Minister within <strong>35 days</strong> of the Shire's decision.</p>
"""

FAQS = [
    ("Can I live in a tiny home on wheels in Manjimup?",
     "Yes, temporarily, with Shire approval for up to 2 years, renewable once for 4 years in total."),
    ("Can I live in a tiny home permanently in Manjimup?",
     "Not on wheels. The Shire's policy is only for temporary stays. A permanent home needs to be approved as a building."),
    ("How many tiny homes can I have on one lot in Manjimup?",
     "One. A second needs Council approval and is limited to 3 months."),
    ("Can I use a tiny home for Airbnb in Manjimup?",
     "The policy says short-term tourist use of a caravan won't be supported."),
]


def page(S):
    return {"path": "shire-of-manjimup-tiny-homes.html", "published": "2026-12-06", "type": "Council guide", "icon": "pin",
            "card": "Shire of Manjimup tiny home rules: temporary stays up to 2 years (max 4), one per lot, setbacks and what to apply with.",
            "title": "Shire of Manjimup Tiny Home Rules (2026)",
            "desc": "Shire of Manjimup tiny homes on wheels: Policy 5.1.16, 2-year approvals up to 4 years, one per lot, setbacks, services, bushfire plans and what happens if you're refused.",
            "eyebrow": "Council guide", "h1": "Shire of Manjimup tiny home rules", "crumb": "Manjimup tiny homes",
            "answer": "<p>In the Shire of Manjimup, you can live in a caravan or tiny home on wheels on private land with approval for up to <strong>2 years</strong>, renewable once (4 years total). It's for temporary needs only, one per lot, and not for tourist stays.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/wheels-vs-fixed-tiny-home", "Wheels vs fixed tiny homes"), ("/tiny-home-stay-calculator", "Tiny home stay calculator"), ("/rent-out-tiny-home-wa", "Renting out a tiny home in WA")],
            "sources": [("Policy 5.1.16 Temporary Accommodation in Caravans and Tiny Homes on Wheels, Shire of Manjimup", "https://www.manjimup.wa.gov.au/repository/libraries/id:2dsd3ekxd17q9s83uxq6/hierarchy/SITE%20COLLECTION%20DOCUMENTS/our-documents/policies/health/5.1.10%20to%205.1.19/5.1.16%20Temporary%20Accommodation%20in%20Caravans%2C%20Tiny%20Homes%20on%20Wheels%20and%20Tents")]}
