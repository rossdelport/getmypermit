
BODY = """
<h2>Capel's tiny home policy</h2>
<p>The Shire of Capel adopted Local Planning Policy 6.14 (Temporary Residential Accommodation) in March 2025. It covers tiny homes on wheels and other short-term living set-ups in the Residential, Mixed Use Residential, Urban Development, Rural Residential, Rural and Priority Agriculture zones.</p>
<p>Capel treats a <strong>tiny home on wheels</strong> as a caravan, under the caravan and camping laws. A tiny home <strong>without</strong> wheels is a building, and is assessed like a granny flat under the R-Codes and the Shire's ancillary dwellings policy. See <a href="/wheels-vs-fixed-tiny-home">wheels vs fixed tiny homes</a>.</p>

<h2>You need approval to live in one</h2>
<p>You need the Shire's approval to camp on private land in a tiny home on wheels. A short stay of up to <strong>five nights</strong> in a caravan with the owner's consent doesn't need approval.</p>

<h2>How long approval lasts</h2>
<ul>
<li>Lots over <strong>2,000 m²</strong>: up to <strong>12 months</strong>, with an option for another 12 months.</li>
<li>Lots under <strong>2,000 m²</strong>: up to <strong>6 months</strong>.</li>
</ul>
<p>After that you need a fresh approval. See <a href="/renew-tiny-home-approval">renewing a tiny home approval</a>.</p>

<h2>Rules on a residential lot</h2>
<ul>
<li>There's already a house on the lot.</li>
<li>The tiny home sits <strong>behind</strong> the house (on lots over 2,000 m² it can be behind the building line if it's screened from the street).</li>
<li>It meets the setbacks of the scheme or the R-Codes.</li>
<li>It has water, sewer or an approved septic system, rubbish disposal and power or other services.</li>
<li>It's in sound, liveable condition and doesn't bother the neighbours.</li>
<li>It has parking to the R-Codes granny flat standard.</li>
<li>Only <strong>one</strong> tiny home is allowed.</li>
</ul>

<h2>Rules on rural land</h2>
<p>On Rural Residential land, and Rural or Priority Agriculture land under 15 ha, you also need a water supply of at least <strong>135,000 litres</strong>, and the tiny home must sit inside any building envelope. One unit only. On Rural and Priority Agriculture land over 15 ha, you can have one tiny home with no house, or up to <strong>two</strong> if there's already a house. See <a href="/more-than-one-tiny-home">more than one tiny home</a>.</p>

<h2>Living in a caravan while you build</h2>
<p>A separate part of the policy lets you live in a caravan for up to 12 months while you build a house, but only if you already have a building permit for the house. On residential land the lot must be over 2,000 m².</p>

<h2>Next step</h2>
<p>The Shire encourages you to talk to its planning officers before you apply, to check the policy fits your plans.</p>
"""

FAQS = [
    ("Can I live in a tiny home in the Shire of Capel?",
     "Yes, with the Shire's approval under policy LPP 6.14. A tiny home on wheels is treated as a caravan."),
    ("How long can I live in a tiny home in Capel?",
     "Up to 12 months on lots over 2,000 m² (with an option for 12 more), or 6 months on smaller lots. Then you need a new approval."),
    ("How many tiny homes can I have in Capel?",
     "One on most lots. On Rural or Priority Agriculture land over 15 ha you can have two if there's already a house."),
    ("Does a tiny home without wheels count as a caravan in Capel?",
     "No. A tiny home without wheels is a building, assessed like a granny flat under the R-Codes and the Shire's ancillary dwellings policy."),
]


def page(S):
    return {"path": "shire-of-capel-tiny-homes.html", "published": "2026-11-29", "type": "Council guide", "icon": "pin",
            "card": "Shire of Capel tiny home rules: approval under LPP 6.14, 6 or 12 month limits, behind the house, one unit, rural water rules.",
            "title": "Shire of Capel Tiny Home Rules (2026)",
            "desc": "Shire of Capel tiny home rules under Local Planning Policy 6.14: when you need approval, 6 and 12 month limits by lot size, where it can go, services, rural water supply and how many units.",
            "eyebrow": "Council guide", "h1": "Shire of Capel tiny home rules", "crumb": "Capel tiny homes",
            "answer": "<p>In the Shire of Capel you need approval to live in a <strong>tiny home on wheels</strong>. It's treated as a caravan. Approval lasts up to <strong>12 months</strong> on lots over 2,000 m² (plus an optional 12 more) or <strong>6 months</strong> on smaller lots. It must sit behind the house, and usually only <strong>one</strong> is allowed.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/wheels-vs-fixed-tiny-home", "Wheels vs fixed tiny homes"), ("/renew-tiny-home-approval", "Renewing a tiny home approval"), ("/more-than-one-tiny-home", "More than one tiny home")],
            "sources": [("Local Planning Policy 6.14 Temporary Residential Accommodation (adopted 26 Mar 2025), Shire of Capel", "https://www.capel.wa.gov.au/Profiles/capel/Assets/ClientData/Document-Centre/Policies/Planning/LPP_6_14_Attachment_1_Council_Policy_Temporary_Accommodation.pdf")]}
