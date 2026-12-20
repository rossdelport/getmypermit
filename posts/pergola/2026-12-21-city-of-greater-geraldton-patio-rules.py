BODY = """
<h2>Patio or pergola: which one is it?</h2>
<p>The City of Greater Geraldton uses two different meanings:</p>
<ul>
<li><strong>Patio or verandah:</strong> open sided, with a roof that keeps the rain out.</li>
<li><strong>Pergola:</strong> open framed with no solid roof. It may be covered in something that lets water through, like shade cloth.</li>
</ul>
<p>The rules are different for each. See <a href="/pergola-vs-patio">pergola vs patio</a>.</p>

<h2>When a patio needs a building permit</h2>
<p>A freestanding patio only skips the building permit if it is <strong>10 m&sup2; or less</strong> and no more than <strong>2.4 m</strong> high. Anything bigger, or attached to the house, needs a building permit before you build.</p>

<h2>When a pergola needs a building permit</h2>
<p>A pergola next to a house skips the building permit if it is no more than <strong>2.4 m</strong> high and covers <strong>20 m&sup2; or less</strong>. The City notes Geraldton isn't in the high wind regions that would change this. Put a solid roof on it and it becomes a patio. See <a href="/roof-on-pergola-approval">roof on a pergola</a>.</p>

<h2>Shade sails</h2>
<p>A shade sail over 20 m&sup2; or over 2.4 m high needs a building permit. The City says most shade sails need engineer details. See <a href="/shade-sail-approval-wa">shade sail approval in WA</a>.</p>

<h2>Planning rules still apply</h2>
<p>The R-Codes and local policies set setbacks, height and site cover. You may need planning approval even when no building permit is needed. Get it before you apply for the building permit.</p>

<h2>What to lodge</h2>
<ul>
<li>BA1 or BA2 form, and fees when you lodge.</li>
<li>Two sets of scaled plans: site plan (at least 1:200), layout plan, elevations and a cross-section.</li>
<li>Post, beam and rafter sizes, footing details and tie-downs.</li>
<li>Engineer's sign-off for any steel frame.</li>
<li>Neighbour consent (BA20 or BA20A) if the work affects next door.</li>
</ul>
<p>Councils vary, so check your lot before you build.</p>
"""

FAQS = [
    ("Do I need a permit for a patio in Geraldton?",
     "Usually yes. Only a freestanding patio of 10 m2 or less and up to 2.4 m high skips the building permit."),
    ("Do I need a permit for a pergola in Geraldton?",
     "Not if it is next to a house, no more than 2.4 m high and covers 20 m2 or less."),
    ("Do shade sails need approval in Geraldton?",
     "A shade sail over 20 m2 or over 2.4 m high needs a building permit, usually with engineer details."),
    ("Can a patio need planning approval in Geraldton?",
     "Yes. Planning approval may be needed even if no building permit is, so get it before you apply."),
]


def page(S):
    return {"path": "city-of-greater-geraldton-patio-rules.html", "published": "2026-12-21", "type": "Council guide", "icon": "pin",
            "card": "City of Greater Geraldton patio and pergola rules: permit-free sizes, shade sails and what to lodge.",
            "title": "City of Greater Geraldton Patio Rules (2026)",
            "desc": "City of Greater Geraldton patio, pergola and shade sail rules: when you need a building permit, permit-free sizes, planning approval and what to lodge.",
            "eyebrow": "Council guide", "h1": "City of Greater Geraldton patio rules", "crumb": "Geraldton patios",
            "answer": "<p>In the City of Greater Geraldton, most patios need a <strong>building permit</strong>. Only a freestanding patio of 10 m&sup2; or less and up to 2.4 m high is exempt. An open pergola up to <strong>20 m&sup2;</strong> and 2.4 m high usually needs no permit.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/roof-on-pergola-approval", "Roof on a pergola"), ("/shade-sail-approval-wa", "Shade sail approval in WA")],
            "sources": [("BS08 Patio and Carport Information and Checklist, City of Greater Geraldton", "https://www.cgg.wa.gov.au/documents/988/bs08-patio-carport-information-and-checklist"),
                        ("BS09 Pergola and Shade Sail Information and Checklist, City of Greater Geraldton", "https://www.cgg.wa.gov.au/documents/989/bs09-pergola-shade-sail-information-and-checklist")]}
