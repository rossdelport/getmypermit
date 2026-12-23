BODY = """
<h2>Patio, verandah or pergola?</h2>
<p>The Shire of Augusta Margaret River uses the R-Code meanings:</p>
<ul>
<li><strong>Patio or verandah:</strong> an unenclosed structure with a roof that keeps water out. "Unenclosed" means closed in on no more than two sides.</li>
<li><strong>Pergola:</strong> an open frame covered in something that lets water through, or with an opening louvred roof.</li>
</ul>
<p>Close in a third side and it's no longer a patio. See <a href="/pergola-vs-patio">pergola vs patio</a>.</p>

<h2>Do you need a building permit?</h2>
<p>The Shire's building permit page lists patios among the structures that need a permit. Only a freestanding patio or gazebo of <strong>10 m&sup2; or less</strong> and under 2.4 m high is exempt. A pergola can be up to <strong>20 m&sup2;</strong> without one.</p>
<p>The Shire's page gives two different height and setback figures for permit-free pergolas, so check with Building Services before relying on either. Even when no permit is needed, the owner must make sure the frame is sound. See <a href="/roof-on-pergola-approval">putting a roof on a pergola</a>.</p>

<h2>Planning approval</h2>
<p>Planning approval may be needed even if a building permit isn't. If it is, get it first. The Shire suggests calling its Planning Team before you start. Common triggers are going outside the R-Code setbacks, a heritage area, or a bushfire or flood area.</p>

<h2>Applying</h2>
<ul>
<li>Use the Shire's uncertified Class 10a check sheet with a BA2 form, or go certified with a BA1 and BA3.</li>
<li>Uncertified applications take up to 25 business days, certified up to 10.</li>
<li>Patio work worth over $20,000 done by you needs owner-builder approval.</li>
<li>Lodge online through the Shire's Building Services Application form.</li>
</ul>
<p>Building Services: 08 9780 5255. Councils vary, so check your lot. See <a href="/patio-plans-for-council">patio plans for council</a>.</p>
"""

FAQS = [
    ("Do I need a permit for a patio in Margaret River?",
     "Yes, unless it is freestanding, 10 m2 or less and under 2.4 m high."),
    ("Do I need a permit for a pergola in Margaret River?",
     "Pergolas up to 20 m2 can be exempt, but the Shire's figures differ, so check with Building Services first."),
    ("What counts as unenclosed in Margaret River?",
     "Closed in on no more than two sides, as the R-Codes define it."),
    ("How long does a patio permit take in Margaret River?",
     "Up to 25 business days uncertified or 10 business days certified."),
]


def page(S):
    return {"path": "shire-of-augusta-margaret-river-patio-rules.html", "published": "2026-12-24", "type": "Council guide", "icon": "pin",
            "card": "Shire of Augusta Margaret River patio rules: definitions, permit-free sizes, planning and applying.",
            "title": "Augusta Margaret River Patio Rules (2026)",
            "desc": "Shire of Augusta Margaret River patio, verandah and pergola rules: what counts as unenclosed, permit-free sizes, planning approval and how to apply.",
            "eyebrow": "Council guide", "h1": "Shire of Augusta Margaret River patio rules", "crumb": "Margaret River patios",
            "answer": "<p>In the Shire of Augusta Margaret River, patios need a <strong>building permit</strong> unless they are freestanding, 10 m&sup2; or less and under 2.4 m high. A patio must stay open on all but two sides. Planning approval, if needed, comes first.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/roof-on-pergola-approval", "Roof on a pergola"), ("/patio-plans-for-council", "Patio plans for council")],
            "sources": [("Pergolas, Patios, Verandahs and Carports, Shire of Augusta Margaret River", "https://www.amrshire.wa.gov.au/planning-and-building/building-your-property/pergolas,-patios,-verandahs-and-carports"),
                        ("Building Permit Application, Shire of Augusta Margaret River", "https://www.amrshire.wa.gov.au/planning-and-building/building-your-property/building-permit-application")]}
