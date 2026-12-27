BODY = """
<h2>Residential lots</h2>
<p>On residential land, the state R-Code rules apply. A granny flat (ancillary dwelling) of up to <strong>70 m&sup2;</strong> that meets the R-Codes usually needs no planning approval, and there's no minimum lot size. See <a href="/granny-flat-no-planning-approval">granny flats without planning approval</a>.</p>

<h2>Rural Residential lots</h2>
<p>The Shire of Esperance's Ancillary Accommodation policy covers granny flats outside the Residential zone. In the <strong>Rural Residential</strong> zone:</p>
<ul>
<li>Living area up to <strong>80 m&sup2;</strong>.</li>
<li>Up to <strong>25% more</strong> may be allowed after neighbours are consulted, with no more than <strong>five bedrooms</strong> across all homes on the lot.</li>
<li>At least <strong>one parking bay</strong> just for the granny flat. See <a href="/granny-flat-parking">granny flat parking</a>.</li>
</ul>

<h2>Rural and other zones</h2>
<p>In zones other than Residential and Rural Residential, such as Rural:</p>
<ul>
<li>Living area up to <strong>100 m&sup2;</strong>.</li>
<li>Up to <strong>40% more</strong> may be allowed after neighbours are consulted.</li>
<li>At least one parking bay just for the granny flat.</li>
</ul>

<h2>What counts toward the size</h2>
<p>The policy measures the living area inside the walls. Carports, verandahs and patios that are open and not lived in don't count. Garages and storerooms you can reach from inside the granny flat do count.</p>

<h2>Approvals</h2>
<p>Outside the Residential zone, expect to apply for planning approval. The Shire won't accept your building permit application until planning approval and any septic approval are issued. Building and Planning: (08) 9071 0676. Councils vary, so check your zoning. See <a href="/granny-flat-setbacks-wa">granny flat setbacks</a>.</p>
"""

FAQS = [
    ("How big can a granny flat be in Esperance?",
     "70 m2 on residential lots under the R-Codes, 80 m2 in Rural Residential and 100 m2 in other zones under the Shire's policy."),
    ("Can a granny flat be bigger than 80 m2 on a rural residential lot in Esperance?",
     "Up to 25% more may be allowed after neighbours are consulted, with no more than five bedrooms on the lot."),
    ("Does a verandah count in granny flat size in Esperance?",
     "No. Open carports, verandahs and patios don't count, but garages reached from inside do."),
    ("Does a granny flat need its own parking in Esperance?",
     "Outside the Residential zone, at least one bay must be just for the granny flat."),
]


def page(S):
    return {"path": "shire-of-esperance-granny-flat-rules.html", "published": "2026-12-28", "type": "Council guide", "icon": "pin",
            "card": "Shire of Esperance granny flat rules: 70, 80 or 100 m2 by zone, variations, parking.",
            "title": "Shire of Esperance Granny Flat Rules (2026)",
            "desc": "Shire of Esperance granny flat rules: 70 m2 on residential lots, 80 m2 in Rural Residential and 100 m2 in rural zones, allowed variations, what counts, parking and approvals.",
            "eyebrow": "Council guide", "h1": "Shire of Esperance granny flat rules", "crumb": "Esperance granny flats",
            "answer": "<p>In the Shire of Esperance, a granny flat can usually be up to <strong>70 m&sup2;</strong> on residential lots, <strong>80 m&sup2;</strong> in Rural Residential and <strong>100 m&sup2;</strong> in rural zones, with one parking bay of its own outside the Residential zone.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flats without planning approval"), ("/granny-flat-parking", "Granny flat parking"), ("/granny-flat-setbacks-wa", "Granny flat setbacks")],
            "sources": [("Local Planning Policy: Ancillary Accommodation, Shire of Esperance", "https://www.esperance.wa.gov.au/documents/1482/ancillary-accommodation"),
                        ("Granny flat info sheet, WA Planning", "https://www.planning.wa.gov.au/docs/default-source/planning-reform/pr-info-sheet-granny-flat.pdf")]}
