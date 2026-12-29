BODY = """
<h2>The basic rule</h2>
<p>On residential land in the City of Karratha, granny flats (ancillary dwellings) follow the state R-Codes. A granny flat of up to <strong>70 m&sup2;</strong> that meets the R-Codes usually needs no planning approval. You always need a building permit, and in Karratha it must be designed for cyclonic wind Region D. See <a href="/granny-flat-no-planning-approval">granny flats without planning approval</a>.</p>

<h2>Karratha's extra rule: second-hand and repurposed buildings</h2>
<p>The City's Residential Development policy (LPP 07, reviewed July 2026) adds one rule to the R-Codes. A granny flat <strong>shouldn't be a repurposed or second-hand dwelling</strong>, such as a relocated house or old site unit, unless it meets these standards:</p>
<ul>
<li>Single storey only, not stacked.</li>
<li>A <strong>verandah along the full length</strong> of the building, at least <strong>2.4 m wide</strong>.</li>
<li>Any underfloor space you can see from the street or public areas screened with landscaping or building materials.</li>
<li>A look that fits the houses and sheds around it, with screening if it can be seen from public areas.</li>
</ul>
<p>The City may add conditions on colour, screening, verandahs and balustrades, fencing, landscaping and driveways. The same rules apply to single bedroom dwellings.</p>

<h2>When planning approval is needed</h2>
<ul>
<li>The granny flat varies the R-Codes, such as going over 70 m&sup2; or closer to boundaries.</li>
<li>It's a second-hand house relocated from another property. The City says relocated second-hand dwellings need planning approval.</li>
</ul>
<p>Get planning approval before you lodge the building permit.</p>

<h2>Building it</h2>
<ul>
<li>Work over $20,000 needs a registered builder or an owner-builder licence.</li>
<li>The granny flat must meet energy efficiency rules for <strong>Climate Zone 1</strong>.</li>
<li>Parking: see <a href="/granny-flat-parking">granny flat parking</a>. Setbacks: see <a href="/granny-flat-setbacks-wa">granny flat setbacks</a>.</li>
</ul>
<p>Planning Services: 9186 8555. Councils vary, so check your zoning.</p>
"""

FAQS = [
    ("Can I use a second-hand building as a granny flat in Karratha?",
     "Only if it meets the City's standards, including a full-length verandah at least 2.4 m wide and screening underneath. Relocated houses need planning approval."),
    ("How big can a granny flat be in Karratha?",
     "Up to 70 m2 without planning approval on residential lots that meet the R-Codes."),
    ("Does a granny flat need a building permit in Karratha?",
     "Yes, and it must be designed for cyclonic wind Region D."),
    ("Can a granny flat be two storeys in Karratha?",
     "A repurposed or second-hand granny flat should be single storey only."),
]


def page(S):
    return {"path": "city-of-karratha-granny-flat-rules.html", "published": "2026-12-30", "type": "Council guide", "icon": "pin",
            "card": "City of Karratha granny flat rules: 70 m2, second-hand buildings, verandah rule and cyclone design.",
            "title": "City of Karratha Granny Flat Rules (2026)",
            "desc": "City of Karratha granny flat rules: 70 m2 under the R-Codes, LPP 07 standards for second-hand and repurposed buildings with a 2.4 m verandah, planning triggers and cyclone design.",
            "eyebrow": "Council guide", "h1": "City of Karratha granny flat rules", "crumb": "Karratha granny flats",
            "answer": "<p>In the City of Karratha, a granny flat of up to <strong>70 m&sup2;</strong> that meets the R-Codes usually needs no planning approval. A <strong>second-hand or repurposed</strong> building can only be used if it's single storey with a full-length verandah at least <strong>2.4 m wide</strong>. A cyclone-rated building permit is always needed.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flats without planning approval"), ("/granny-flat-parking", "Granny flat parking"), ("/granny-flat-setbacks-wa", "Granny flat setbacks")],
            "sources": [("Local Planning Policy 07 Residential Development Requirements, City of Karratha", "https://www.karratha.wa.gov.au/sites/default/files/2026-08/LPP%2007%20-%20Residential%20Development%20Requirements_0.pdf"),
                        ("New builds, extensions and alterations, City of Karratha", "https://www.karratha.wa.gov.au/building-and-land/buildings-and-structures/new-builds-extensions-and-alterations"),
                        ("Granny flat info sheet, WA Planning", "https://www.planning.wa.gov.au/docs/default-source/planning-reform/pr-info-sheet-granny-flat.pdf")]}
