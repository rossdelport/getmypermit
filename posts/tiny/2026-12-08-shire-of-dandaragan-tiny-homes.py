BODY = """
<h2>The Shire's temporary accommodation policy</h2>
<p>The Shire of Dandaragan (Jurien Bay, Cervantes, Badgingarra) has published Local Planning Policy 9.3 on temporary accommodation. It was released as a draft for comment in late 2024, so check with the Shire that the version you read is current. It covers lots <strong>without a house</strong> in Residential, Rural Residential, Regional Centre, Industrial, Beachridge Estate and Jurien Bay Heights zones.</p>

<h2>What counts</h2>
<ul>
<li>A caravan, motorhome or tiny house on wheels.</li>
<li>A portable habitable structure up to <strong>80 m²</strong>, like an expandable container home or donga.</li>
<li>A shed with a habitable area up to 80 m².</li>
</ul>
<p>Staying up to 5 nights in any 28 days with the owner's consent doesn't need approval. See <a href="/tiny-home-vs-caravan">tiny home vs caravan</a>.</p>

<h2>How long</h2>
<p>Approval is given for <strong>12 months</strong> at a time. You can apply again before it expires, but going past <strong>24 months</strong> in total generally won't be supported without extraordinary circumstances. Plan it with the <a href="/tiny-home-stay-calculator">tiny home stay calculator</a>.</p>

<h2>In town vs out of town</h2>
<ul>
<li><strong>Inside a townsite:</strong> a caravan or tiny house on wheels is only approved once a building permit has been issued for a house on the lot. A portable structure up to 80 m² can be approved without that (except in Beachridge Estate).</li>
<li><strong>Outside a townsite or on Industrial land:</strong> all the types above can be considered.</li>
</ul>

<h2>Services you need</h2>
<ul>
<li>Drinking water and power.</li>
<li>Rubbish disposal and an effluent system.</li>
<li>Laundry, shower or bath, hand basin, toilet and kitchen sink.</li>
</ul>

<h2>What to apply with</h2>
<p>The Shire's application form, site, floor and elevation plans or detailed photos, and details of water, power and wastewater. If you use a shed, the living area must be decommissioned when approval ends unless it's converted to a proper house. For the state-wide picture, see <a href="/live-in-caravan-on-own-land-wa">living in a caravan on your own land in WA</a>.</p>
"""

FAQS = [
    ("Can I live in a tiny home on wheels in Dandaragan?",
     "On a lot without a house, with Shire approval for 12 months at a time, usually up to 24 months in total."),
    ("Can I live in a caravan in Jurien Bay while I build?",
     "Inside a townsite, a caravan or tiny home on wheels is only approved once a building permit for the house has been issued."),
    ("Can I live in a shed in Dandaragan?",
     "Temporarily, with approval, if the habitable area is 80 m² or less. It must be decommissioned when approval ends."),
    ("What services does temporary accommodation need in Dandaragan?",
     "Drinking water, power, rubbish and effluent disposal, plus a laundry, shower, basin, toilet and kitchen sink."),
]


def page(S):
    return {"path": "shire-of-dandaragan-tiny-homes.html", "published": "2026-12-08", "type": "Council guide", "icon": "pin",
            "card": "Shire of Dandaragan tiny home rules: 12-month approvals up to 24 months, townsite rules, 80 m² structures and services.",
            "title": "Shire of Dandaragan Tiny Home Rules (2026)",
            "desc": "Shire of Dandaragan tiny homes and temporary accommodation: Local Planning Policy 9.3, 12-month approvals, the 24-month limit, Jurien Bay townsite rules, 80 m² portable homes and required services.",
            "eyebrow": "Council guide", "h1": "Shire of Dandaragan tiny home rules", "crumb": "Dandaragan tiny homes",
            "answer": "<p>In the Shire of Dandaragan, you can live in a tiny home on wheels, caravan or portable home up to 80 m² on a lot without a house, with approval for <strong>12 months</strong> at a time and usually no more than <strong>24 months</strong> in total. In townsites, wheeled homes need a house building permit first.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/tiny-home-vs-caravan", "Tiny home vs caravan"), ("/tiny-home-stay-calculator", "Tiny home stay calculator"), ("/live-in-caravan-on-own-land-wa", "Living in a caravan on your own land in WA")],
            "sources": [("Local Planning Policy 9.3 Temporary Accommodation, Shire of Dandaragan", "https://www.dandaragan.wa.gov.au/Profiles/dandaragan/Assets/ClientData/Documents/Policy_Manual/Draft_Policy_9_3_-_C09STRA3_Temporary_Accommodation.pdf"),
                        ("Draft Local Planning Policy for Temporary Accommodation, Shire of Dandaragan", "https://www.dandaragan.wa.gov.au/news/draft-local-planning-policy-for-temporary-accommodation/10896")]}
