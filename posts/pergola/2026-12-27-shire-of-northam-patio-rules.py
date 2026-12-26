BODY = """
<h2>Do you need a building permit?</h2>
<p>The Shire of Northam treats patios as Class 10 structures with a roof that keeps water out, like sheds and carports.</p>
<ul>
<li><strong>Patio:</strong> a building permit is needed if it's over <strong>10 m&sup2;</strong> or over <strong>2.4 m</strong> high.</li>
<li><strong>Pergola or shade sail</strong> (open sided, with an open or permeable roof such as shade cloth): a permit is needed if it's over <strong>20 m&sup2;</strong> or over 2.4 m high.</li>
</ul>
<p>See <a href="/pergola-vs-patio">pergola vs patio</a> and <a href="/shade-sail-approval-wa">shade sail approval</a>.</p>

<h2>Patios count as outbuildings for planning</h2>
<p>This is the part that catches people out. Northam's planning information sheet says outbuildings include <strong>patios, gazebos and pergolas</strong> as well as sheds, carports and lean-tos, when they're detached from the house. Small sheds under 10 m&sup2; don't count.</p>
<p>That means a detached patio is counted under the Shire's Local Planning Policy 23 (Residential and Mixed Use zones) or Policy 24 (Rural Residential, Rural Smallholdings and Rural zones). These set the <strong>combined</strong> maximum floor area and height of all outbuildings on your lot, so add up your sheds and carports too.</p>

<h2>When you need planning approval</h2>
<ul>
<li>Your lot is in a Special Control Area under Local Planning Scheme No. 6.</li>
<li>Your patio goes over the policy limits for your zone.</li>
<li>You want zincalume or unpainted steel roofing in the Residential, Rural Residential, Rural Smallholdings or Rural (under 40 ha) zones.</li>
</ul>
<p>In those same zones, outbuildings other than carports usually aren't supported between the house and the front boundary.</p>

<h2>Applying</h2>
<p>Use the Shire's building permit form and checklist. If you need planning approval, get it first. Ask Planning Services on 9622 6133 to check your lot's limits before you order a kit. Councils vary, so check your zoning. See <a href="/patio-plans-for-council">patio plans for council</a>.</p>
"""

FAQS = [
    ("Do I need a permit for a patio in Northam?",
     "Yes if it is over 10 m2 or over 2.4 m high."),
    ("Do I need a permit for a pergola or shade sail in Northam?",
     "Only if it is over 20 m2 or over 2.4 m high."),
    ("Does a patio count as an outbuilding in Northam?",
     "Yes, if it is detached. Its area is counted with your sheds and carports under Policy 23 or 24."),
    ("Can I use zincalume on a patio roof in Northam?",
     "In residential and rural zones under 40 ha, unpainted or zincalume roofing needs development approval."),
]


def page(S):
    return {"path": "shire-of-northam-patio-rules.html", "published": "2026-12-27", "type": "Council guide", "icon": "pin",
            "card": "Shire of Northam patio rules: permit sizes, patios as outbuildings, planning triggers and zincalume.",
            "title": "Shire of Northam Patio Rules (2026)",
            "desc": "Shire of Northam patio, pergola and shade sail rules: building permits over 10 m2 or 20 m2, detached patios counted as outbuildings, planning triggers and zincalume roofs.",
            "eyebrow": "Council guide", "h1": "Shire of Northam patio rules", "crumb": "Northam patios",
            "answer": "<p>In the Shire of Northam, a patio over <strong>10 m&sup2;</strong> or 2.4 m high needs a <strong>building permit</strong> (pergolas and shade sails over 20 m&sup2;). Detached patios count as outbuildings, so their area adds to your sheds under the Shire's outbuilding policies.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/shade-sail-approval-wa", "Shade sail approval"), ("/patio-plans-for-council", "Patio plans for council")],
            "sources": [("Sheds, Patios, Water Tanks and Similar Structures, Shire of Northam", "https://www.northam.wa.gov.au/building-planning/building/sheds-patios-pergolas-water-tanks.aspx"),
                        ("Domestic Outbuildings information sheet, Shire of Northam", "https://www.northam.wa.gov.au/documents/999/domestic-outbuildings")]}
