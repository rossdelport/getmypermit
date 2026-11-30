BODY = """
<h2>What counts as a shed in Mundaring</h2>
<p>The Shire calls a shed an <strong>outbuilding</strong>: an enclosed (more than 2 sides), non-habitable building that's detached from the house. Patios, pergolas, carports and stables are not outbuildings. Read more in <a href="/what-is-a-class-10a-building">what is a Class 10a building</a>.</p>

<h2>Residential lots: size and setbacks</h2>
<p>The total area is for <strong>all outbuildings on the lot added together</strong>. Walls can be up to <strong>3.5 m</strong> and the roof up to <strong>4.5 m</strong> high on all residential codes.</p>
<table>
<tr><th>Zoning</th><th>Max total area</th><th>Secondary street / side / rear setback</th></tr>
<tr><td>R12.5 and higher</td><td>70 m² or 10% of the lot, whichever is less</td><td>2 m / 1 m / 1 m</td></tr>
<tr><td>R10</td><td>75 m² if the lot is 1,000 m² or more (otherwise the R12.5 rules)</td><td>3 m / 1 m / 1 m</td></tr>
<tr><td>R5</td><td>90 m² if the lot is 2,000 m² or more (otherwise the R10 rules)</td><td>5 m / 1.5 m / 1.5 m</td></tr>
<tr><td>R2.5</td><td>120 m² if the lot is 4,000 m² or more (otherwise the R5 rules)</td><td>5 m / 1.5 m / 1.5 m</td></tr>
</table>
<p>On R2.5 lots the shed must be behind the front of the house and never closer than 15 m to the main street. Check your size with the <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Rural residential lots</h2>
<table>
<tr><th>Lot size</th><th>Max total area</th><th>Secondary street / side / rear setback</th></tr>
<tr><td>Under 0.5 ha</td><td colspan="2">Uses the residential rules for the matching density</td></tr>
<tr><td>0.5 to 1 ha</td><td>160 m²</td><td>20 m / 5 m / 5 m</td></tr>
<tr><td>Over 1 to 2 ha</td><td>200 m²</td><td>20 m / 5 m / 5 m</td></tr>
<tr><td>Over 2 ha</td><td>260 m²</td><td>20 m / 7.5 m / 7.5 m</td></tr>
</table>
<p>On these lots walls can be up to <strong>4.0 m</strong> and the roof up to <strong>5.0 m</strong>. See also <a href="/rural-shed-approval">rural shed approval</a>.</p>

<h2>Colour rules</h2>
<ul>
<li>R12.5 and higher: no metallic silver (zincalume) unless all your outbuildings add up to 20 m² or less.</li>
<li>R5: no silver, white or off-white unless the total is 20 m² or less.</li>
<li>On residential lots, a shed that isn't fully behind the house must match the house's materials and colours.</li>
</ul>

<h2>When you always need planning approval</h2>
<ul>
<li>The shed goes up before the house, or in front of the house.</li>
<li>The ground slopes more than 20%, or the sand pad is over 0.5 m.</li>
<li>The lot is in the Flood Prone special control area.</li>
<li>It's within 20 m of a watercourse (Residential zone) or 30 m (other zones).</li>
<li>The lot is in a Landscape Natural Area, or a rural lot needs vegetation cleared.</li>
<li>The shed doesn't meet the tables above.</li>
</ul>
<p>The Shire says it generally won't support going over the area limits, or a shed before the house is practically finished (except storage for building the house).</p>

<h2>What a planning application needs</h2>
<ul>
<li>Application form and a certificate of title less than 6 months old.</li>
<li>Site plan, floor plan and elevations. See <a href="/shed-site-plan">how to draw a shed site plan</a>.</li>
<li>Earthworks details: fill counts toward the shed's height.</li>
</ul>
<p>The legal time limit for a planning decision is 60 to 90 days. You also need a building permit after that.</p>
"""

FAQS = [
    ("How big can a shed be in Mundaring without planning approval?",
     "On R12.5 and higher lots, all outbuildings together can be up to 70 m² or 10% of the lot, whichever is less. Bigger lots and rural residential lots allow more."),
    ("How close to the fence can a shed be in Mundaring?",
     "On most residential lots, 1 m from the side and rear boundaries. On R5 and R2.5 lots it's 1.5 m. On rural residential lots it's 5 m to 7.5 m."),
    ("Can I build a shed before my house in Mundaring?",
     "Only with planning approval, and the Shire generally doesn't support it unless the shed is for storage while the house is built."),
    ("Can my shed be zincalume in Mundaring?",
     "On R12.5 and higher lots, only if all your outbuildings add up to 20 m² or less. Otherwise pick a colour."),
]


def page(S):
    return {"path": "shire-of-mundaring-shed-rules.html", "published": "2026-12-01", "type": "Council guide", "icon": "pin",
            "card": "Shire of Mundaring shed rules: total area by zoning, setbacks, wall and roof heights, colour rules and when planning approval is needed.",
            "title": "Shire of Mundaring Shed Rules (2026)",
            "desc": "Shire of Mundaring shed and outbuilding rules: size limits for each zoning, setbacks, 3.5 m walls, colour rules, rural residential limits and when you always need planning approval.",
            "eyebrow": "Council guide", "h1": "Shire of Mundaring shed rules", "crumb": "Mundaring shed rules",
            "answer": "<p>In the Shire of Mundaring, on most residential lots (R12.5 and higher) all your sheds together can be up to <strong>70 m² or 10% of the lot</strong>, whichever is less, with walls up to <strong>3.5 m</strong> and 1 m side and rear setbacks. Bigger and rural lots allow more. Anything outside the rules needs <strong>planning approval</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/rural-shed-approval", "Rural shed approval"), ("/shed-site-plan", "Shed site plan")],
            "sources": [("Sheds and outbuildings, Shire of Mundaring", "https://www.mundaring.wa.gov.au/plan-build/building-and-renovating-structures/sheds-and-garages.aspx")]}
