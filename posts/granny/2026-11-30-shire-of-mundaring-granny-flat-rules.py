
BODY = """
<h2>How big can it be?</h2>
<p>The Shire of Mundaring says most granny flats (ancillary dwellings) are capped at <strong>70 m²</strong> of internal floor area. You can go up to <strong>80 m²</strong> if you design it to be accessible, with features like:</p>
<ul>
<li>doorways at least <strong>820 mm</strong> clear,</li>
<li>corridors at least <strong>1,200 mm</strong> wide where there are doors on the side walls,</li>
<li>a visitable toilet, ideally in a bathroom, and</li>
<li>a <strong>250 mm</strong> nib wall on the handle side of the toilet door, with room for grab rails.</li>
</ul>
<p>Check your numbers with the <a href="/granny-flat-size-calculator">granny flat size calculator</a>.</p>

<h2>Where it goes and parking</h2>
<p>The Shire wants the granny flat as close to the main house as is reasonable, while keeping privacy. It should use materials and colours that suit the main house, especially on heritage-listed properties. You need at least <strong>one</strong> on-site parking bay. See <a href="/granny-flat-parking">granny flat parking</a>.</p>

<h2>Who can live there</h2>
<p>There's no limit on who can rent it. But it stays on the same title as the house, so think about sub-meters, fencing and which part of the land your tenant can use. A granny flat will affect your property's GRV and may raise your rates. See <a href="/rent-out-granny-flat-wa">renting out a granny flat</a>.</p>

<h2>Approvals you may need</h2>
<ul>
<li><strong>Environmental:</strong> if your block is a mapped Local Natural Area, or has native bush or a creek, the Shire suggests an environmental asset inspection. Build on already cleared land near the house where you can.</li>
<li><strong>Health:</strong> if you're on a septic system, you need Environmental Health approval for the extra kitchen or bathroom.</li>
<li><strong>Planning:</strong> you'll likely need development approval if you're in a bushfire prone area, on a heritage property, or the design doesn't meet the R-Codes deemed-to-comply rules. For <strong>$73</strong>, the Shire's planners can do a preliminary check of your site plan, elevations and floor plan first.</li>
<li><strong>Building permit:</strong> always needed. In a bushfire prone area you'll also need a BAL report.</li>
</ul>

<h2>Building code basics</h2>
<p>The granny flat needs a proper kitchen, bathroom and laundry, minimum ceiling heights, power and water, sewer or septic, engineering certification and energy efficiency.</p>

<h2>Contact</h2>
<p>Planning Services: (08) 9290 6740. Building Services: (08) 9290 6666.</p>
"""

FAQS = [
    ("How big can a granny flat be in Mundaring?",
     "Usually up to 70 m² of internal floor area, or up to 80 m² if it's designed to be accessible."),
    ("Do I need planning approval for a granny flat in Mundaring?",
     "Likely yes if you're in a bushfire prone area, on a heritage property, or the design doesn't meet the R-Codes. A building permit is always needed."),
    ("Can I rent out a granny flat in Mundaring?",
     "Yes. The Shire says there's no restriction on leasing it on the open market, but it stays on the same title as the house."),
    ("Does a Mundaring granny flat need a parking bay?",
     "Yes. The Shire says you need at least one on-site parking space."),
]


def page(S):
    return {"path": "shire-of-mundaring-granny-flat-rules.html", "published": "2026-11-30", "type": "Council guide", "icon": "pin",
            "card": "Shire of Mundaring granny flat rules: 70 m² or 80 m² if accessible, one parking bay, bushfire and septic approvals, and renting it out.",
            "title": "Shire of Mundaring Granny Flat Rules (2026)",
            "desc": "Shire of Mundaring granny flat rules: the 70 m² cap and 80 m² accessible option, parking, who can live there, environmental, health, planning and building approvals, and the $73 pre-check.",
            "eyebrow": "Council guide", "h1": "Shire of Mundaring granny flat rules", "crumb": "Mundaring granny flat rules",
            "answer": "<p>In the Shire of Mundaring, a granny flat is usually capped at <strong>70 m²</strong>, or <strong>80 m²</strong> if it's designed to be accessible. You need one parking bay and a <strong>building permit</strong>. In bushfire prone or heritage areas you'll likely need planning approval too.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-size-calculator", "Granny flat size calculator"), ("/granny-flat-parking", "Granny flat parking"), ("/rent-out-granny-flat-wa", "Renting out a granny flat")],
            "sources": [("Ancillary dwellings and granny flats, Shire of Mundaring", "https://www.mundaring.wa.gov.au/plan-build/residential-dwellings-and-housing-options/ancillary-dwellings-and-granny-flats.aspx")]}
