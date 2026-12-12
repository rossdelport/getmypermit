BODY = """
<h2>How the Shire of Murray handles temporary living</h2>
<p>In the Shire of Murray (Pinjarra and surrounds), you need <strong>Environmental Health approval</strong> to live in temporary accommodation, such as a caravan or a shed, on your land. The Shire's page talks about caravans. A tiny home on wheels is usually treated like a caravan in WA, but confirm with the Shire before you move in. See <a href="/tiny-home-vs-caravan">tiny home vs caravan</a>.</p>

<h2>What the Shire will consider</h2>
<ul>
<li>A <strong>caravan</strong>, for up to <strong>12 months</strong>, while you build a house. It must be housed inside or behind a shed.</li>
<li>A <strong>shed</strong> with a building permit and a separate approval to occupy it, for up to 12 months, while you build a house.</li>
</ul>
<p>So in Murray, temporary living is tied to building a permanent home. Approval is only considered on <strong>Rural, Special Rural, Farmlet, Hills Landscape Protection</strong> or similar rural-residential zones. State rules allow up to 24 months in some councils, but Murray's page sets 12 months, so councils vary. Compare with <a href="/live-in-caravan-on-own-land-wa">living in a caravan on your own land</a>.</p>

<h2>How to apply</h2>
<ol>
<li>Get approval for an effluent disposal system first.</li>
<li>Fill in the Temporary Accommodation Application form.</li>
<li>Attach two copies of a site plan (setbacks for every building and the effluent system, plus contours and water courses) and two copies of a floor plan showing the kitchen, bathroom, toilet and laundry.</li>
<li>Lodge it at 1915 Pinjarra Road, by post to PO Box 21 Pinjarra WA 6208, or email mailbag@murray.wa.gov.au.</li>
</ol>
<p>Setbacks are the same as for buildings in your zone.</p>

<h2>Fees and extensions</h2>
<table>
<tr><th>Item</th><th>Fee</th></tr>
<tr><td>Annual application or renewal</td><td>$170</td></tr>
<tr><td>Retrospective application (already living there)</td><td>$500</td></tr>
</table>
<p>You can apply to extend for up to another 12 months, but only with substantial progress on the house: at least the slab poured, and ideally the roof on. More on <a href="/renew-tiny-home-approval">renewing an approval</a>.</p>
"""

FAQS = [
    ("Can I live in a tiny home in the Shire of Murray?",
     "The Shire approves temporary accommodation in a caravan for up to 12 months while you build a house, on rural-type zones. Check with the Shire whether your tiny home qualifies."),
    ("How much is a temporary accommodation application in Murray?",
     "$170 for an annual application or renewal, or $500 if you apply after already moving in."),
    ("Can I extend my Murray approval?",
     "Yes, by up to 12 months, but only if the house is well under way: at least the slab poured and ideally the roof on."),
    ("Which zones allow temporary accommodation in Murray?",
     "Rural, Special Rural, Farmlet, Hills Landscape Protection and similar rural-residential zones."),
]


def page(S):
    return {"path": "shire-of-murray-tiny-homes.html", "published": "2026-12-13", "type": "Council guide", "icon": "pin",
            "card": "Shire of Murray tiny home rules: 12-month temporary approvals while you build, rural zones only, $170 fee.",
            "title": "Shire of Murray Tiny Home Rules (2026)",
            "desc": "Shire of Murray tiny home and caravan rules: 12-month temporary accommodation while building a house, rural zones only, the effluent system first, $170 fee and extensions.",
            "eyebrow": "Council guide", "h1": "Shire of Murray tiny home rules", "crumb": "Murray tiny home rules",
            "answer": "<p>In the Shire of Murray, you can get approval to live in a caravan for up to <strong>12 months</strong> while you build a house, on rural-type land only. It needs an approved effluent system first, and costs <strong>$170</strong>. A tiny home on wheels is usually treated like a caravan.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/tiny-home-vs-caravan", "Tiny home vs caravan"), ("/live-in-caravan-on-own-land-wa", "Live in a caravan on your own land"), ("/renew-tiny-home-approval", "Renew a tiny home approval")],
            "sources": [("Temporary Accommodation Application, Shire of Murray", "https://www.murray.wa.gov.au/plan-and-build/public-health-applications/temporary-accommodation-application.aspx")]}
