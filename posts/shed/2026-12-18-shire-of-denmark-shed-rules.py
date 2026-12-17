BODY = """
<h2>When is a shed exempt from a permit?</h2>
<p>The Shire of Denmark says a freestanding shed can be exempt from a building permit only if it is:</p>
<ul>
<li>No more than <strong>10 m²</strong> in floor area,</li>
<li>No more than <strong>2.4 m</strong> high, and</li>
<li>Not in wind region C or D.</li>
</ul>
<p>All three must be met. Anything bigger usually needs a permit. Exempt sheds still have to meet planning rules. Check yours with our <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>How big can a shed be?</h2>
<p>Local Planning Policy 13 sets total outbuilding limits. Sheds that meet them usually don't need planning approval, unless the place is heritage-protected.</p>
<p><strong>Residential and Special Residential lots</strong> (total of all outbuildings):</p>
<ul>
<li>Under 500 m² lot: <strong>60 m²</strong></li>
<li>500 to 1,000 m²: <strong>80 m²</strong></li>
<li>1,000 to 2,000 m²: <strong>100 m²</strong></li>
<li>Over 2,000 m²: <strong>120 m²</strong></li>
<li>Walls up to 3.2 m and ridge up to 4.2 m. Not in street setbacks.</li>
</ul>
<p><strong>Special Rural and Landscape Protection:</strong> up to <strong>150 m²</strong> in total, walls up to 3.5 m and ridge up to 4.5 m, inside any building envelope, in non-reflective colours.</p>
<p><strong>Rural:</strong> up to <strong>500 m²</strong> in total, walls up to 5 m and ridge up to 6 m, at least <strong>50 m</strong> from all boundaries. See <a href="/rural-shed-approval">rural shed approval</a>.</p>

<h2>Things people often miss</h2>
<ul>
<li>Limits are a total, so existing sheds count.</li>
<li>Heights include any fill or site works.</li>
<li>You can't put a shed on a vacant lot in these zones without approvals for a house. Both can be applied for together.</li>
<li>A shed can't be lived in or fitted out as a bedroom or kitchen.</li>
<li>In bushfire-prone areas, a shed within 6 m of the house may need bushfire construction.</li>
</ul>

<h2>Who can build it?</h2>
<p>The Shire says that from 1 July 2026, a Class 10a shed worth under <strong>$50,000</strong> generally doesn't need a registered builder or owner-builder approval. A building permit is still needed. More in <a href="/what-is-a-class-10a-building">what is a Class 10a building</a>.</p>
"""

FAQS = [
    ("How big can a shed be in the Shire of Denmark?",
     "On residential lots, all outbuildings together can be 60 m² to 120 m² depending on lot size. Special Rural allows 150 m² and Rural 500 m²."),
    ("Do I need a building permit for a small shed in Denmark?",
     "Not if it's freestanding, no more than 10 m², no more than 2.4 m high and not in wind region C or D."),
    ("Can I put a shed on a vacant block in Denmark?",
     "Not in the listed zones unless planning approval and a building permit for a house are also obtained. They can be done together."),
    ("Do I need a registered builder for a shed in Denmark?",
     "The Shire says not for Class 10a work under $50,000 from 1 July 2026, but a building permit is still required."),
]


def page(S):
    return {"path": "shire-of-denmark-shed-rules.html", "published": "2026-12-18", "type": "Council guide", "icon": "pin",
            "card": "Shire of Denmark shed rules: size limits by lot, heights, rural sheds and permit exemptions.",
            "title": "Shire of Denmark Shed Rules (2026)",
            "desc": "Shire of Denmark shed rules under LPP 13: outbuilding size limits by lot and zone, wall and ridge heights, rural shed setbacks, the 10 m² permit exemption and who can build.",
            "eyebrow": "Council guide", "h1": "Shire of Denmark shed rules", "crumb": "Denmark shed rules",
            "answer": "<p>In the Shire of Denmark, residential lots can have <strong>60 m² to 120 m²</strong> of outbuildings in total, depending on lot size, with walls up to <strong>3.2 m</strong>. Rural lots allow up to <strong>500 m²</strong>. Only sheds up to 10 m² and 2.4 m high are exempt from a building permit.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/rural-shed-approval", "Rural shed approval"), ("/what-is-a-class-10a-building", "What is a Class 10a building")],
            "sources": [("Building Information Sheet: Sheds, Rural Sheds and Garages, Shire of Denmark", "https://www.denmark.wa.gov.au/documents/11828/building-information-sheet-sheds-rural-sheds-and-garages")]}
