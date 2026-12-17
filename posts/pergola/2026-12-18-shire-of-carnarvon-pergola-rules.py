BODY = """
<h2>What is a pergola in Carnarvon?</h2>
<p>The Shire of Carnarvon describes a pergola as an unroofed, open-framed structure for shade or screening. It can be covered in a material that lets water through, and may or may not be attached to the house.</p>

<h2>Do you need a building permit?</h2>
<p>Under the state rules, a pergola can be permit-free if it is no more than <strong>2.4 m</strong> high, covers no more than <strong>20 m²</strong>, and is not in wind region C or D.</p>
<p>The Shire notes that <strong>Carnarvon is in wind region D</strong>. So in practice, a pergola there usually needs a building permit before you build.</p>

<h2>Shade sails</h2>
<p>A shade sail over <strong>10 m²</strong> or over <strong>2.4 m</strong> high needs a building permit. Most need engineer details. More in <a href="/shade-sail-approval-wa">shade sail approval in WA</a>.</p>

<h2>Planning rules still apply</h2>
<p>Setbacks, height, size and site cover come from the R-Codes and local planning policy. You may need development approval even when no building permit is needed. Get it before you lodge the building application.</p>

<h2>What to lodge</h2>
<ul>
<li>BA2 (uncertified) or BA1 (certified) form, with a certificate of design compliance for BA1.</li>
<li>Proof of development approval or a planning assessment.</li>
<li>Water Corporation approval stamp.</li>
<li>Neighbour consent form (BA20) if work affects their land.</li>
<li>Site plan at 1:200 with boundaries, setbacks, posts and tie-down points.</li>
<li>Layout plan and elevations at 1:100, with member sizes, connections and footings.</li>
<li>Structural engineer certification for any steel structure.</li>
</ul>
<p>Need drawings? See <a href="/patio-plans-for-council">patio plans for council</a>.</p>

<h2>Council fees</h2>
<p>The Shire lists a minimum fee of <strong>$182.65</strong>: a $121 application fee plus a $61.65 Building Services Levy. More applies when work is valued over $20,000. Fees are paid when you lodge.</p>
"""

FAQS = [
    ("Do I need a permit for a pergola in Carnarvon?",
     "Usually yes. The 20 m² and 2.4 m exemption doesn't apply in wind region D, and the Shire says Carnarvon is in wind region D."),
    ("Do shade sails need a permit in Carnarvon?",
     "Yes, if they are over 10 m² or over 2.4 m high. Most need engineer details."),
    ("What is the Carnarvon council fee for a pergola permit?",
     "A minimum of $182.65, made up of a $121 application fee and a $61.65 Building Services Levy."),
    ("Do I need planning approval for a pergola in Carnarvon?",
     "You may. R-Codes and local policy apply, and development approval may be needed even if no building permit is."),
]


def page(S):
    return {"path": "shire-of-carnarvon-pergola-rules.html", "published": "2026-12-18", "type": "Council guide", "icon": "pin",
            "card": "Shire of Carnarvon pergola rules: why most pergolas need a permit, shade sails and what to lodge.",
            "title": "Shire of Carnarvon Pergola Rules (2026)",
            "desc": "Shire of Carnarvon pergola and shade sail rules: wind region D and the permit exemption, shade sail limits, planning approval, the plans to lodge and council fees.",
            "eyebrow": "Council guide", "h1": "Shire of Carnarvon pergola rules", "crumb": "Carnarvon pergola rules",
            "answer": "<p>In the Shire of Carnarvon, most pergolas need a building permit. The usual 20 m² and 2.4 m exemption doesn't apply in wind region D, and Carnarvon is in region D. Shade sails over <strong>10 m²</strong> or <strong>2.4 m</strong> high also need a permit.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shade-sail-approval-wa", "Shade sail approval in WA"), ("/pergola-vs-patio", "Pergola vs patio"), ("/patio-plans-for-council", "Patio plans for council")],
            "sources": [("B043 Pergola and Shade Sail Information and Checklist (1 July 2026), Shire of Carnarvon", "https://www.carnarvon.wa.gov.au/Profiles/carnarvon/Assets/ClientData/Building/B043___Pergola___Shade_Sail_Information___Checklist__Revised_1_July_2026_.pdf")]}
