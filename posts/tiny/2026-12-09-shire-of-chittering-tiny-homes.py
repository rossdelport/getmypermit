BODY = """
<h2>Tiny homes on wheels count as caravans</h2>
<p>The Shire of Chittering (Bindoon, Muchea, Lower Chittering) treats a tiny home on wheels as a caravan. Its Temporary Accommodation Policy 8.4, last reviewed in May 2026, sets the rules for living in one on private land. See <a href="/tiny-home-vs-caravan">tiny home vs caravan</a>.</p>

<h2>Who can apply</h2>
<ul>
<li>You need a current building permit for a house on the lot, <strong>or</strong> an approved house already there.</li>
<li>Only one caravan or tiny home on wheels per lot.</li>
<li>The land must be zoned Agricultural Resource, Rural Residential, Rural Smallholdings, Rural Retreat, Townsite or Residential.</li>
</ul>

<h2>How long</h2>
<p>Approval is for up to <strong>24 consecutive months</strong>. When it ends, the Shire inspects. It may approve another period (again up to 24 months) if the house is at least 50% built under a valid permit, there have been no significant complaints, and you apply and pay the renewal fee. Plan your timing with the <a href="/tiny-home-stay-calculator">tiny home stay calculator</a> and read <a href="/renew-tiny-home-approval">renewing a tiny home approval</a>.</p>

<h2>What you must have</h2>
<ul>
<li>Connection to an approved wastewater system (a dump point doesn't count).</li>
<li>Drinking water, cooking facilities and sink, and a fridge.</li>
<li>Mains power or solar with batteries. Generators aren't supported.</li>
<li>Shire bins where there's a service, and beds for everyone.</li>
</ul>
<p>A toilet, shower, sink and washing machine can go in a shed, but nobody can sleep in the shed. Tents aren't supported.</p>

<h2>Bushfire safety</h2>
<p>The tiny home must stay mobile so it can be moved off site in a bushfire. On vacant land it can be parked inside a shed, or close to where the house will go.</p>

<h2>How to apply</h2>
<p>Send the Shire's application form with a site plan, an evacuation plan and the fee. An officer may inspect first. Building a shed before the house to support your stay will likely need development approval too.</p>
"""

FAQS = [
    ("Can I live in a tiny home on wheels in Chittering?",
     "Yes, with Shire approval for up to 24 months, if there's a house building permit or an approved house on the lot."),
    ("Can I live in a shed in Chittering?",
     "No. The Shire says nobody can sleep in a shed, only in the caravan or tiny home."),
    ("Can I use a generator for a tiny home in Chittering?",
     "No. You need mains power or an alternative like solar with batteries."),
    ("Can I extend my tiny home approval in Chittering?",
     "Possibly, if the house is at least 50% built, there are no significant complaints and you apply to renew."),
]


def page(S):
    return {"path": "shire-of-chittering-tiny-homes.html", "published": "2026-12-09", "type": "Council guide", "icon": "pin",
            "card": "Shire of Chittering tiny home rules: 24-month approvals, house permit first, required services, no shed sleeping.",
            "title": "Shire of Chittering Tiny Home Rules (2026)",
            "desc": "Shire of Chittering tiny homes on wheels: Temporary Accommodation Policy 8.4, 24-month approvals, eligible zones, required services, bushfire rules, renewals and how to apply.",
            "eyebrow": "Council guide", "h1": "Shire of Chittering tiny home rules", "crumb": "Chittering tiny homes",
            "answer": "<p>In the Shire of Chittering, you can live in a tiny home on wheels for up to <strong>24 months</strong> with approval, if a house building permit has been issued or a house already exists on the lot. You need proper wastewater, water and power, and nobody can sleep in a shed.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/tiny-home-vs-caravan", "Tiny home vs caravan"), ("/tiny-home-stay-calculator", "Tiny home stay calculator"), ("/renew-tiny-home-approval", "Renewing a tiny home approval")],
            "sources": [("Shire Policy 8.4 Temporary Accommodation, Shire of Chittering", "https://www.chittering.wa.gov.au/documents/644/84-temporary-accommodation")]}
