BODY = """
<h2>How Waroona treats a tiny home</h2>
<p>The Shire of Waroona treats living in a caravan or tiny home on your land as <strong>temporary accommodation</strong> under the camping regulations. Its guideline LHF046 sets the rules.</p>
<ul>
<li>You can stay up to <strong>5 nights in any 28 days</strong> with no Shire approval, if you have a legal right to be on the lot.</li>
<li>Longer stays need a temporary accommodation permit, for up to <strong>24 months</strong>.</li>
</ul>
<p>Work out your nights with our <a href="/tiny-home-stay-calculator">tiny home stay calculator</a>.</p>

<h2>When the Shire will approve it</h2>
<p>A 24-month approval is only given if:</p>
<ul>
<li>A building permit has been issued for a house on the lot, <strong>or</strong> there are extenuating circumstances.</li>
<li>You lodge the application form with the fee.</li>
<li>You lodge a statutory declaration for temporary accommodation.</li>
</ul>
<p>Approvals are only considered on Rural, Rural Residential, Rural Smallholdings or similar rural zones. Setbacks are the same as for buildings in that zone.</p>

<h2>Facilities you need</h2>
<ul>
<li>A Shire-approved effluent system connected to everything that makes wastewater. Effluent can't be released on the lot any other way.</li>
<li>A toilet, hand basin, sink, shower and laundry trough or washing machine, connected to drinking water.</li>
<li>Cooking facilities approved by the Shire, and an approved way to get rid of rubbish.</li>
<li>Mains power, unless the Shire agrees otherwise (to stop generator noise).</li>
<li>Facilities screened from neighbours and roads. Any shed used for this may need its own building permit, and a shed can't be used as a house.</li>
</ul>

<h2>Keeping the approval</h2>
<p>If your approval is tied to building a house, it ends if that building permit expires or is cancelled. A permanent effluent system must be installed within 3 months of approval. Extensions are only for extenuating circumstances with real progress on the house. The Shire can also cancel an approval after complaints. Councils vary, so compare with <a href="/live-in-caravan-on-own-land-wa">living in a caravan on your own land</a> and <a href="/renew-tiny-home-approval">renewing a tiny home approval</a>. Call the Shire on (08) 9733 7800.</p>
"""

FAQS = [
    ("Can I live in a tiny home in the Shire of Waroona?",
     "On rural-type land, yes, with a temporary accommodation permit for up to 24 months. Stays of up to 5 nights in 28 days need no approval."),
    ("Do I need a building permit for a house to get a tiny home approval in Waroona?",
     "Usually. The Shire approves 24 months if a house building permit has been issued, or if there are extenuating circumstances."),
    ("Can I put a tiny home on a residential block in Waroona?",
     "The Shire's guideline only considers Rural, Rural Residential, Rural Smallholdings and similar rural zones."),
    ("Can I extend a Waroona tiny home approval?",
     "Only for extenuating circumstances and where there's substantial progress on building the house."),
]


def page(S):
    return {"path": "shire-of-waroona-tiny-homes.html", "published": "2026-12-11", "type": "Council guide", "icon": "pin",
            "card": "Shire of Waroona tiny home rules: 5 nights free, 24-month permits on rural land, facilities and approval conditions.",
            "title": "Shire of Waroona Tiny Home Rules (2026)",
            "desc": "Shire of Waroona tiny home rules: 5 nights without approval, 24-month temporary accommodation permits on rural land, the house building permit link, facilities and effluent rules.",
            "eyebrow": "Council guide", "h1": "Shire of Waroona tiny home rules", "crumb": "Waroona tiny home rules",
            "answer": "<p>In the Shire of Waroona, you can stay in a tiny home or caravan for up to <strong>5 nights in 28 days</strong> without approval. Longer needs a temporary accommodation permit for up to <strong>24 months</strong>, usually tied to a building permit for a house, and only on rural-type land.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/tiny-home-stay-calculator", "Tiny home stay calculator"), ("/live-in-caravan-on-own-land-wa", "Live in a caravan on your own land"), ("/renew-tiny-home-approval", "Renew a tiny home approval")],
            "sources": [("LHF046 Temporary Accommodation to Occupy a Caravan or Tiny Home on Rural Land, Shire of Waroona", "https://www.waroona.wa.gov.au/documents/12468/lhf046-temporary-accomodation-to-occupy-a-caravan-or-tiny-home-on-rural-land")]}
