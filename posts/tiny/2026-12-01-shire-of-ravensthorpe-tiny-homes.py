BODY = """
<h2>Ravensthorpe has a tiny house policy</h2>
<p>In February 2024 the Shire of Ravensthorpe adopted a local planning policy for <strong>tiny houses on wheels</strong>. The Shire's 2024 building guide for rural residential properties also says tiny houses on wheels are "now an available option".</p>

<h2>What counts as a tiny house</h2>
<p>Under the policy, a tiny house is a home of <strong>no more than 50 m²</strong>, built on a wheeled trailer, made with domestic grade materials, lived in permanently, and built to look like a normal house. It can't move under its own power.</p>
<p>These are <strong>not</strong> tiny houses under the policy: converted buses, vans or trucks, sea containers, caravans, tents, yurts, dongas and park homes. A small home on fixed foundations is assessed as a normal building. See <a href="/wheels-vs-fixed-tiny-home">wheels vs fixed tiny homes</a>.</p>

<h2>Do you need approval?</h2>
<ul>
<li>Development approval is needed unless the tiny house meets <strong>every</strong> part of the policy and the planning scheme.</li>
<li>On an empty lot it's treated as a <strong>single house</strong>. On a lot with a house it's treated as an <strong>ancillary dwelling</strong> (granny flat).</li>
<li>If it's fixed to the site, you also need a <strong>building permit</strong>.</li>
<li>If it leaves and the same tiny house comes back, the approval still stands. A different tiny house may need a new approval.</li>
</ul>

<h2>What your tiny house needs</h2>
<ul>
<li>At least one car bay.</li>
<li>Sewer or an approved effluent system.</li>
<li>Power (off-grid solar is fine) and drinking water.</li>
<li>Anchored to the site, and on one lot only.</li>
<li>Not in a flood prone area, floodplain or next to a waterway.</li>
<li>Pipes, aerials and dishes kept out of view where possible.</li>
<li>Setbacks for your zone. On rural residential lots that usually means staying inside your building envelope.</li>
<li>In a bushfire prone area, a BAL assessment, the same as a house.</li>
</ul>
<p>Decks, sheds and carports can be added within the site cover rules, but shouldn't be taller than the tiny house. Fixed ones need a building permit.</p>

<h2>Holiday letting</h2>
<p>The policy lets the Shire approve a tiny house for short stays if traffic and parking work, vegetation is kept, and you provide a management plan (guest numbers and how complaints are handled). See <a href="/rent-out-tiny-home-wa">renting out a tiny home</a>.</p>

<h2>State caravan rules also changed</h2>
<p>Later in 2024 the state changed its caravan rules so a tiny home on wheels can be treated like a caravan. Under the state fact sheet you can stay up to 5 nights with the owner's OK, and up to 24 months with council approval. Ask the Shire which path suits your plans. Use the <a href="/tiny-home-stay-calculator">tiny home stay calculator</a> for the state limits.</p>

<h2>Contact</h2>
<p>Shire of Ravensthorpe planning and building: 9839 0000, shire@ravensthorpe.wa.gov.au.</p>
"""

FAQS = [
    ("Can I live in a tiny house on wheels in Ravensthorpe?",
     "Yes. The Shire adopted a tiny house on wheels policy in February 2024. You usually need development approval unless you meet every part of the policy."),
    ("How big can a tiny house be in Ravensthorpe?",
     "Under the policy, a tiny house on wheels is 50 m² or less."),
    ("Can I put a tiny house next to my existing house in Ravensthorpe?",
     "Yes, it's treated as an ancillary dwelling (granny flat) and must meet the policy's rules."),
    ("Is a caravan or converted bus a tiny house in Ravensthorpe?",
     "No. The policy excludes caravans, converted buses, vans and trucks, sea containers, tents, yurts, dongas and park homes."),
]


def page(S):
    return {"path": "shire-of-ravensthorpe-tiny-homes.html", "published": "2026-12-01", "type": "Council guide", "icon": "pin",
            "card": "Shire of Ravensthorpe tiny home rules: the 2024 tiny house on wheels policy, the 50 m² limit, what you need on site and holiday letting.",
            "title": "Shire of Ravensthorpe Tiny Home Rules (2026)",
            "desc": "Shire of Ravensthorpe tiny house on wheels rules: the February 2024 policy, 50 m² limit, when you need development approval, services, setbacks, bushfire, holiday letting and the state caravan rules.",
            "eyebrow": "Council guide", "h1": "Shire of Ravensthorpe tiny home rules", "crumb": "Ravensthorpe tiny homes",
            "answer": "<p>The Shire of Ravensthorpe has a <strong>tiny house on wheels policy</strong>, adopted in February 2024. A tiny house can be up to <strong>50 m²</strong> on a wheeled trailer. You usually need <strong>development approval</strong>, and it must have parking, power, water and an effluent system.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/wheels-vs-fixed-tiny-home", "Wheels vs fixed tiny homes"), ("/tiny-home-stay-calculator", "Tiny home stay calculator"), ("/rent-out-tiny-home-wa", "Renting out a tiny home")],
            "sources": [("Local Planning Policy: Tiny Houses on Wheels (adopted 20 Feb 2024), Shire of Ravensthorpe", "https://www.ravensthorpe.wa.gov.au/Profiles/ravensthorpe/Assets/ClientData/Images/News/Local_Planning_Policy_-_Tiny_Houses_on_Wheels_adopted_20022024.pdf"),
                        ("Chalet and tiny house policies adopted (22 Feb 2024), Shire of Ravensthorpe", "https://www.ravensthorpe.wa.gov.au/news/chalet-and-tiny-house-policies-adopted/574"),
                        ("Temporary accommodation and camping outside of caravan parks, WA Government", "https://www.wa.gov.au/government/publications/temporary-accommodation-and-camping-outside-of-caravan-parks")]}
