BODY = """
<h2>No planning approval for most granny flats since July 2025</h2>
<p>The City of Kwinana says that, as of July 2025, granny flats (ancillary dwellings) that meet the "deemed-to-comply" rules of the Residential Design Codes no longer need development approval. That came from a change to the City's planning scheme. Across WA, deemed-to-comply means things like a floor area of <strong>70 m² or less</strong> and meeting the normal setbacks. Check yours with the <a href="/granny-flat-size-calculator">granny flat size calculator</a>.</p>

<h2>When you still need planning approval</h2>
<ul>
<li>If your design doesn't meet a deemed-to-comply rule (for example it's too big or too close to a boundary).</li>
<li>If you're not on residential land. The R-Codes only apply to residential zones. In Special Rural and Special Residential zones, other local policies apply and approval may be required.</li>
</ul>
<p>More in <a href="/granny-flat-planning-approval">granny flat planning approval</a>.</p>

<h2>The City's older granny flat policy</h2>
<p>Kwinana also has an Ancillary Dwelling Local Planning Policy, last reviewed in 2016. It was written before the 2025 change, so some parts may no longer apply, but it shows what the City looks for when a granny flat does go to planning:</p>
<ul>
<li>One granny flat per lot, behind the main house and screened from the street.</li>
<li>At least one extra car bay. See <a href="/granny-flat-parking">granny flat parking</a>.</li>
<li>No more than 20 m from the main house.</li>
<li>Fully self-contained, with kitchen, bathroom, toilet and laundry.</li>
<li>Rural zones: up to 100 m² of living area.</li>
<li>It should look like a home, not a shed, with at least three design features such as a 20° roof pitch, 500 mm eaves, a front verandah, or two cladding colours or materials. Converted sea containers were shown as "not acceptable".</li>
</ul>
<p>Ask the City's planners which parts still apply before you design.</p>

<h2>A building permit is always needed</h2>
<p>Even without planning approval, a granny flat needs a building permit from the City's Building Services. On lots without sewer, it must connect to an approved septic system, and parts of Kwinana need a nutrient-retentive system.</p>
"""

FAQS = [
    ("Do I need planning approval for a granny flat in Kwinana?",
     "Not since July 2025, if it meets the R-Codes deemed-to-comply rules on residential land."),
    ("How big can a granny flat be in Kwinana?",
     "To skip planning approval it usually needs to be 70 m² or less. In rural zones the City's older policy allowed up to 100 m²."),
    ("Do I need a building permit for a granny flat in Kwinana?",
     "Yes. Every granny flat needs a building permit."),
    ("Can I use a sea container as a granny flat in Kwinana?",
     "The City's policy showed a converted sea container as not acceptable, so expect pushback."),
]


def page(S):
    return {"path": "city-of-kwinana-granny-flat-rules.html", "published": "2026-12-06", "type": "Council guide", "icon": "pin",
            "card": "City of Kwinana granny flat rules: no planning approval since July 2025 for deemed-to-comply flats, rural zones and design rules.",
            "title": "City of Kwinana Granny Flat Rules (2026)",
            "desc": "City of Kwinana granny flat rules: the July 2025 planning approval exemption, when approval is still needed, special rural zones, the City's design policy and building permits.",
            "eyebrow": "Council guide", "h1": "City of Kwinana granny flat rules", "crumb": "Kwinana granny flat rules",
            "answer": "<p>Since July 2025, a granny flat in the City of Kwinana that meets the R-Codes deemed-to-comply rules <strong>doesn't need planning approval</strong>. It still needs a building permit. Special Rural and Special Residential lots may still need approval.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-size-calculator", "Granny flat size calculator"), ("/granny-flat-planning-approval", "Granny flat planning approval"), ("/granny-flat-parking", "Granny flat parking")],
            "sources": [("Development/Planning Applications, City of Kwinana", "https://www.kwinana.wa.gov.au/business-and-development/development-and-subdivisions/development-planning-applications"),
                        ("Amended Ancillary Dwelling Local Planning Policy, City of Kwinana", "https://www.kwinana.wa.gov.au/council/documents,-publications-and-forms/publications,-forms,-and-public-notices/policies/2018/local-planning-policy-%E2%80%93-ancillary-dwelling")]}
