BODY = """
<h2>Size depends on zoning</h2>
<ul>
<li><strong>Residential zone:</strong> up to <strong>70 m²</strong> internal floor area.</li>
<li><strong>Other zones</strong> (Rural, Viticulture and Tourism, Rural Residential, Rural Landscape, Conservation, Bushland Protection): up to <strong>80 m²</strong>.</li>
</ul>
<p>Check your zoning on the City's online property maps.</p>

<h2>Residential zone rules</h2>
<p>Under the R-Codes, a granny flat on a residential lot is "deemed to comply" when it:</p>
<ul>
<li>Has an internal floor area of 70 m² or less.</li>
<li>Has parking as required by the R-Codes.</li>
<li>Sits behind the street setback line.</li>
<li>Doesn't stop the main house meeting open space and outdoor living area rules.</li>
<li>Meets the other R-Code rules for single houses.</li>
</ul>
<p>If it meets these and isn't heritage-protected, <strong>no development approval</strong> is usually needed. But a lot in a Special Control Area always needs approval. See <a href="/granny-flat-no-planning-approval">granny flat with no planning approval</a>.</p>

<h2>Rural and other zones</h2>
<p>The Local Planning Scheme says a granny flat must:</p>
<ul>
<li>Match the house in design, colours and materials.</li>
<li>Be linked to the house by a roof, no more than <strong>10 m</strong> apart.</li>
<li>Have no more than <strong>1 bedroom</strong>.</li>
<li>Share the laundry.</li>
<li>Be no more than 80 m².</li>
<li>Be used only by family members.</li>
</ul>
<p>In these zones, development approval is <strong>always</strong> needed.</p>

<h2>Bushfire and building permits</h2>
<p>Extra rules may apply in bushfire-prone areas on lots of 1,100 m² or more. A building permit is still needed. See <a href="/granny-flat-setbacks-wa">granny flat setbacks</a>. For planning help, call the City on 9781 1731.</p>
"""

FAQS = [
    ("How big can a granny flat be in Busselton?",
     "Up to 70 m² internal floor area in the Residential zone, and up to 80 m² in rural and other zones."),
    ("Do I need planning approval for a granny flat in Busselton?",
     "Not usually on a residential lot if it meets the R-Codes and isn't heritage or in a Special Control Area. In rural and other zones, always."),
    ("Can anyone live in a rural granny flat in Busselton?",
     "No. In rural and similar zones the scheme says it's for the exclusive use of family members."),
    ("How many bedrooms can a rural granny flat have in Busselton?",
     "One bedroom, with a shared laundry and linked to the house by a roof within 10 m."),
]


def page(S):
    return {"path": "city-of-busselton-granny-flat-rules.html", "published": "2026-12-19", "type": "Council guide", "icon": "pin",
            "card": "City of Busselton granny flat rules: 70 m² or 80 m² by zone, rural rules and when you need approval.",
            "title": "City of Busselton Granny Flat Rules (2026)",
            "desc": "City of Busselton granny flat rules: 70 m² residential and 80 m² rural limits, R-Code deemed-to-comply rules, rural conditions and when development approval is needed.",
            "eyebrow": "Council guide", "h1": "City of Busselton granny flat rules", "crumb": "Busselton granny flat rules",
            "answer": "<p>In the City of Busselton, a granny flat can be up to <strong>70 m²</strong> on residential land and <strong>80 m²</strong> in rural and other zones. Residential ones that meet the R-Codes usually need no development approval. Rural ones always do, and are limited to 1 bedroom and family use.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flat with no planning approval"), ("/granny-flat-parking", "Granny flat parking"), ("/granny-flat-setbacks-wa", "Granny flat setbacks in WA")],
            "sources": [("FAQ: Ancillary Dwellings (Granny Flats), City of Busselton", "https://www.busselton.wa.gov.au/documents/13947/faq-ancillary-dwellings")]}
