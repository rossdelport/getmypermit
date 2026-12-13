BODY = """
<h2>Can I have a granny flat in Serpentine Jarrahdale?</h2>
<p>The Shire generally doesn't allow a second home on a lot, but it does consider an <strong>ancillary dwelling</strong> (granny flat). This is a self-contained home on the same lot as a single house. It can be attached to, built into or separate from the main house.</p>

<h2>Where it's allowed</h2>
<p>You apply through a <strong>development application</strong>. Lots must be <strong>over 450 m²</strong> and in one of these zones: Residential, Special Residential, Special Rural, Rural, Special Use, Rural Living A or B, Farmlet, Conservation, Agricultural Protection, Urban Development, Rural Residential or Rural Groundwater Protection.</p>
<p>On urban and residential lots the state R-Codes set the rules. Read <a href="/granny-flat-no-planning-approval">granny flats without planning approval</a> and <a href="/granny-flat-setbacks-wa">granny flat setbacks</a>.</p>

<h2>Rural and semi-rural lots: Policy 4.1</h2>
<p>The Shire's Local Planning Policy 4.1 (adopted May 2023) covers rural and semi-rural areas:</p>
<ul>
<li>On lots over <strong>4,000 m²</strong>, the granny flat can be up to <strong>100 m²</strong> plot ratio.</li>
<li>Between <strong>70 m² and 100 m²</strong>, it must meet these design rules:
<ul>
<li>Sit behind the front building line of the main house.</li>
<li>Have no more than <strong>2 bedrooms</strong> and look smaller than the main house.</li>
<li>Have at most <strong>one extra covered car bay</strong>, sharing the main driveway with no new crossover.</li>
<li>Include features like verandahs or patios, finished in colours similar to the main house.</li>
</ul></li>
<li>Over 100 m² isn't supported unless there are exceptional circumstances, such as medical needs. Lifestyle choices and hobbies don't count.</li>
</ul>
<p>If your plan doesn't meet the policy, Council, not Shire staff, decides the application. More on parking in <a href="/granny-flat-parking">granny flat parking</a>.</p>

<h2>Building permit</h2>
<p>The Shire's building page lists granny flats and ancillary dwellings as needing a building permit. Work over $20,000 usually needs a registered builder or owner-builder approval. Talk to Planning on 9526 1111 or info@sjshire.wa.gov.au before you lodge.</p>
"""

FAQS = [
    ("Can I build a granny flat in Serpentine Jarrahdale?",
     "Yes, through a development application on a lot over 450 m² in an eligible zone."),
    ("How big can a granny flat be in the Shire of Serpentine Jarrahdale?",
     "On rural lots over 4,000 m², up to 100 m² plot ratio. Between 70 m² and 100 m² it must meet extra design rules. Urban lots follow the R-Codes."),
    ("How many bedrooms can a granny flat have in SJ?",
     "If it's between 70 m² and 100 m² under Policy 4.1, no more than two."),
    ("Does a granny flat need a building permit in Serpentine Jarrahdale?",
     "Yes. The Shire lists granny flats and ancillary dwellings as needing a building permit."),
]


def page(S):
    return {"path": "shire-of-serpentine-jarrahdale-granny-flat-rules.html", "published": "2026-12-14", "type": "Council guide", "icon": "pin",
            "card": "Shire of Serpentine Jarrahdale granny flat rules: 450 m² lots, eligible zones, 100 m² rural limit and design rules.",
            "title": "Shire of Serpentine Jarrahdale Granny Flat Rules (2026)",
            "desc": "Shire of Serpentine Jarrahdale granny flat rules: development approval on lots over 450 m², eligible zones, Policy 4.1 size limits up to 100 m², bedrooms, parking and building permits.",
            "eyebrow": "Council guide", "h1": "Shire of Serpentine Jarrahdale granny flat rules", "crumb": "Serpentine Jarrahdale granny flats",
            "answer": "<p>In the Shire of Serpentine Jarrahdale, a granny flat needs a development application on a lot <strong>over 450 m²</strong> in an eligible zone. On rural lots over 4,000 m² it can be up to <strong>100 m²</strong>. Over 70 m², it must have no more than two bedrooms and sit behind the main house.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flats without planning approval"), ("/granny-flat-parking", "Granny flat parking"), ("/granny-flat-setbacks-wa", "Granny flat setbacks in WA")],
            "sources": [("Second Dwelling on a Property, Shire of Serpentine Jarrahdale", "https://www.sjshire.wa.gov.au/planning-and-development/planning/development-on-a-single-lot/information-sheets/second-dwelling-on-a-property.aspx"),
                        ("Local Planning Policy 4.1 Ancillary Dwelling, Shire of Serpentine Jarrahdale", "https://www.sjshire.wa.gov.au/documents/41/lpp-41-ancillary-dwelling"),
                        ("Do I Need a Building Permit?, Shire of Serpentine Jarrahdale", "https://www.sjshire.wa.gov.au/planning-and-development/building/applications-and-permits/do-i-need-a-permit.aspx")]}
