
BODY = """
<h2>Esperance's old tiny home policy is gone</h2>
<p>In 2023 the Shire of Esperance was the first council in Australia to adopt a planning policy for tiny houses on wheels. In November 2024 the Shire said that policy is now <strong>obsolete</strong>, because the state changed the caravan and camping laws. It was replaced with the Shire's Temporary Accommodation Environmental Health Policy.</p>

<h2>Tiny homes on wheels are caravans</h2>
<p>Under the updated state law, a tiny house on wheels counts as a caravan. That means:</p>
<ul>
<li>Up to <strong>5 days</strong> on private land: no permit needed.</li>
<li>Between <strong>5 and 30 days</strong>: you need a permit.</li>
<li>Between <strong>30 days and 2 years</strong>: you need a permit.</li>
</ul>
<p>The Shire assesses and issues these permits. Work out how long you can stay with the <a href="/tiny-home-stay-calculator">tiny home stay calculator</a>.</p>

<h2>How the Shire assesses it</h2>
<p>Environmental Health officers do most of the assessment, with input from planning and building staff. Expect an on-site visit, your neighbours being asked for comment, and a permit with conditions you must follow.</p>

<h2>Shire fees</h2>
<p>The Shire listed these fees in November 2024 (check the current fees before you apply):</p>
<ul>
<li><strong>$150</strong> for simpler applications of up to 30 days.</li>
<li><strong>$600</strong> for stays between 30 days and 2 years.</li>
<li><strong>$300</strong> to renew with the same conditions. See <a href="/renew-tiny-home-approval">renewing a tiny home approval</a>.</li>
</ul>

<h2>Holiday letting</h2>
<p>The Shire says it still processes permits for tiny homes used as holiday stays, but each new visitor stay needs its own application. That makes short-term letting harder to make worthwhile. See <a href="/rent-out-tiny-home-wa">renting out a tiny home</a>.</p>

<h2>Tiny homes without wheels</h2>
<p>A tiny home that's fixed to the ground is a building, not a caravan. It needs a building permit, and usually planning approval, like a granny flat.</p>
"""

FAQS = [
    ("Can I live in a tiny home on wheels in Esperance?",
     "Yes, with a permit from the Shire. Stays of up to 5 days need no permit. Stays from 5 days up to 2 years need one."),
    ("Does Esperance still have a tiny house policy?",
     "No. The Shire said in November 2024 that its tiny house policy is obsolete and was replaced by its Temporary Accommodation Environmental Health Policy."),
    ("How much is a tiny home permit in Esperance?",
     "In November 2024 the Shire listed $150 for up to 30 days, $600 for 30 days to 2 years, and $300 to renew with unchanged conditions."),
    ("Can I Airbnb a tiny home in Esperance?",
     "The Shire still issues permits, but each new visitor stay needs a separate application."),
]


def page(S):
    return {"path": "shire-of-esperance-tiny-homes.html", "published": "2026-11-30", "type": "Council guide", "icon": "pin",
            "card": "Shire of Esperance tiny home rules: the old policy replaced, 5 days with no permit, permits up to 2 years, and the Shire's fees.",
            "title": "Shire of Esperance Tiny Home Rules (2026)",
            "desc": "Shire of Esperance tiny home on wheels rules: why the 2023 policy is obsolete, no permit for 5 days, permits from 5 days to 2 years, how the Shire assesses it, fees and holiday letting.",
            "eyebrow": "Council guide", "h1": "Shire of Esperance tiny home rules", "crumb": "Esperance tiny homes",
            "answer": "<p>In the Shire of Esperance, a tiny home on wheels is treated as a <strong>caravan</strong>. You can stay up to <strong>5 days</strong> with no permit. From 5 days up to <strong>2 years</strong> you need a permit from the Shire. The Shire's old tiny house policy was replaced in 2024.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/tiny-home-stay-calculator", "Tiny home stay calculator"), ("/renew-tiny-home-approval", "Renewing a tiny home approval"), ("/rent-out-tiny-home-wa", "Renting out a tiny home")],
            "sources": [("State Government changes definition of tiny houses on wheels (1 Nov 2024), Shire of Esperance", "https://www.esperance.wa.gov.au/news/state-government-changes-definition-of-tiny-houses-on-wheels/320")]}
