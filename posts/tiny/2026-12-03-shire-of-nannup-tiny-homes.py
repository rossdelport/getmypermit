BODY = """
<h2>Tiny homes on wheels</h2>
<p>The Shire of Nannup's tiny homes fact sheet says a tiny home on wheels is a <strong>caravan</strong> under the law, however well it's built. That means:</p>
<ul>
<li>It <strong>can't be used as a permanent home</strong> on a property that isn't an approved caravan park.</li>
<li>It can't be approved as holiday or tourist accommodation unless it's part of an approved caravan park.</li>
</ul>
<p>Short stays may still be possible under the state caravan rules. Check how long with the <a href="/tiny-home-stay-calculator">tiny home stay calculator</a>, and see <a href="/wheels-vs-fixed-tiny-home">wheels vs fixed tiny homes</a>.</p>

<h2>Tiny homes not on wheels</h2>
<p>A fixed tiny home is usually treated as a <strong>house</strong> or a <strong>granny flat</strong> (ancillary dwelling). There's no minimum size, but it must meet:</p>
<ul>
<li>The Shire's zoning rules, setbacks or building envelope, and bushfire rules.</li>
<li>The National Construction Code, including energy efficiency and bushfire construction.</li>
<li>A kitchen, bathroom and laundry.</li>
<li>Ceiling heights of at least <strong>2.4 m</strong> in living rooms and bedrooms, and <strong>2.1 m</strong> in bathrooms, laundries and kitchens.</li>
<li>Connection to sewer or an approved septic, plus power, water and hot water.</li>
<li>Mechanical fans in bathrooms and toilets, and engineering for how it's fixed to the ground.</li>
</ul>
<p>The Shire says a <strong>private building surveyor must certify</strong> the building permit application for any tiny home.</p>

<h2>Applying for planning approval</h2>
<ul>
<li>Development application form and a current certificate of title.</li>
<li>Site plan, floor plan and elevations, all to scale.</li>
<li>Bushfire information (a BAL if in a bushfire-prone area).</li>
<li>A letter explaining how the home meets the building code and the Shire's health local laws.</li>
</ul>
<p>The Shire looks at each fixed tiny home on its merits. Questions: (08) 9756 1018 or nannup@nannup.wa.gov.au. Thinking about renting it out? Read <a href="/rent-out-tiny-home-wa">renting out a tiny home</a>.</p>
"""

FAQS = [
    ("Can I live in a tiny home on wheels in Nannup?",
     "Not permanently, unless it's on an approved caravan park. The Shire treats it as a caravan."),
    ("Can I use a tiny home on wheels as a holiday rental in Nannup?",
     "No, unless it's part of an approved caravan park."),
    ("Is there a minimum size for a tiny home in Nannup?",
     "No, but a fixed tiny home must have a kitchen, bathroom and laundry and meet ceiling heights and the building code."),
    ("Who certifies a tiny home building permit in Nannup?",
     "The Shire says a private building surveyor must certify the application."),
]


def page(S):
    return {"path": "shire-of-nannup-tiny-homes.html", "published": "2026-12-03", "type": "Council guide", "icon": "pin",
            "card": "Shire of Nannup tiny home rules: why wheels mean caravan, no permanent living outside caravan parks, and what a fixed tiny home needs to be approved.",
            "title": "Shire of Nannup Tiny Home Rules (2026)",
            "desc": "Shire of Nannup tiny home rules: tiny homes on wheels are caravans, no permanent living outside caravan parks, fixed tiny home requirements, ceiling heights, private certification and what to lodge.",
            "eyebrow": "Council guide", "h1": "Shire of Nannup tiny home rules", "crumb": "Nannup tiny homes",
            "answer": "<p>In the Shire of Nannup, a tiny home on wheels is a <strong>caravan</strong> and can't be lived in permanently outside an approved caravan park. A fixed tiny home is treated as a house or granny flat: it needs planning approval, a privately certified building permit, and must meet the building code.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/wheels-vs-fixed-tiny-home", "Wheels vs fixed tiny home"), ("/tiny-home-stay-calculator", "Tiny home stay calculator"), ("/rent-out-tiny-home-wa", "Renting out a tiny home in WA")],
            "sources": [("Tiny homes general fact sheet, Shire of Nannup", "https://www.nannup.wa.gov.au/Profiles/nannup/Assets/ClientData/Documents/Development_Services/Fact_Sheet_-_Tiny_Homes_General.pdf")]}
