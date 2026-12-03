BODY = """
<h2>The Shire's granny flat rules</h2>
<p>The Shire of Gingin's Local Planning Policy 1.7 (Ancillary Accommodation) sets these rules on top of the R-Codes:</p>
<ul>
<li>There must be a main house on the lot, or one built at the same time.</li>
<li>Only <strong>one</strong> granny flat per lot.</li>
<li>Up to <strong>70 m²</strong> in size (plot ratio area, so verandahs and eaves don't count).</li>
<li>Up to <strong>100 m²</strong> on lots bigger than <strong>4,000 m²</strong>.</li>
<li>It must have its own bathroom, toilet, laundry and kitchen.</li>
</ul>
<p>Work out your size with the <a href="/granny-flat-size-calculator">granny flat size calculator</a>.</p>

<h2>Why the rules exist</h2>
<p>The Shire's scheme doesn't allow a full second house on many lots. So the policy is there to tell a true granny flat (smaller and linked to the main house) apart from a second, separate home.</p>

<h2>Common approval conditions</h2>
<p>When the Shire approves a granny flat, it may add conditions such as:</p>
<ul>
<li>Colours, design and materials should suit the main house where practical.</li>
<li>All stormwater collected and disposed of on your lot.</li>
<li>The approval is for a granny flat only, not a separate home or a future subdivision.</li>
</ul>
<p>Planning approval doesn't cover building, engineering or health rules. You still need a building permit, and septic systems must meet the state health regulations.</p>

<h2>Do you need planning approval?</h2>
<p>Under the state R-Codes, a granny flat on a residential lot usually doesn't need planning approval if it meets every deemed-to-comply rule. Rural lots and anything that doesn't comply usually do. Councils vary, so check with the Shire of Gingin before you start. Read <a href="/granny-flat-no-planning-approval">granny flats without planning approval</a> and <a href="/granny-flat-planning-approval">when planning approval is needed</a>.</p>
"""

FAQS = [
    ("How big can a granny flat be in Gingin?",
     "Up to 70 m², or up to 100 m² on lots bigger than 4,000 m²."),
    ("Can I have two granny flats in Gingin?",
     "No. The Shire's policy allows only one granny flat per lot."),
    ("Do I need a house before building a granny flat in Gingin?",
     "Yes, or the house must be built at the same time."),
    ("Does a Gingin granny flat need to match the house?",
     "The Shire may require the colours, design and materials to suit the main house where practical."),
]


def page(S):
    return {"path": "shire-of-gingin-granny-flat-rules.html", "published": "2026-12-04", "type": "Council guide", "icon": "pin",
            "card": "Shire of Gingin granny flat rules: 70 m² limit, 100 m² on lots over 4,000 m², one per lot, and the Shire's usual approval conditions.",
            "title": "Shire of Gingin Granny Flat Rules (2026)",
            "desc": "Shire of Gingin granny flat rules from Local Planning Policy 1.7: 70 m² limit, 100 m² on lots over 4,000 m², one per lot, required facilities, matching design and stormwater conditions.",
            "eyebrow": "Council guide", "h1": "Shire of Gingin granny flat rules", "crumb": "Gingin granny flat rules",
            "answer": "<p>In the Shire of Gingin, a granny flat can be up to <strong>70 m²</strong>, or up to <strong>100 m²</strong> on lots over 4,000 m². You can have only one per lot, it must go with a main house, and it needs its own kitchen, bathroom, toilet and laundry.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-size-calculator", "Granny flat size calculator"), ("/granny-flat-no-planning-approval", "Granny flat without planning approval"), ("/granny-flat-planning-approval", "Granny flat planning approval")],
            "sources": [("Local Planning Policy 1.7 Ancillary Accommodation, Shire of Gingin", "https://www.gingin.wa.gov.au/Profiles/gingin/Assets/ClientData/Documents/04_BUILD_Menu_Items/Planning/Local_Planning_Policies/Policy_Statement_1_7_Ancillary_Accommodation.pdf"),
                        ("Granny flats information sheet, WA Government", "https://www.wa.gov.au/system/files/2024-04/info-sheet-granny-flat.pdf")]}
