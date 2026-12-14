BODY = """
<h2>Does a carport need a permit in Northam?</h2>
<p>Yes, in most cases. The Shire of Northam treats a detached carport as an <strong>outbuilding</strong>, the same as a shed or lean-to. Its information sheet says a building permit is needed for all shed structures, including <strong>carports and lean-tos over 10 m²</strong>. A single car space is bigger than that. See <a href="/carport-size-without-approval">carport size without approval</a>.</p>

<h2>Does it need planning approval?</h2>
<p>Development approval is needed if your lot is in a Special Control Area under Local Planning Scheme No. 6, or in another area that requires it. Local Planning Policies 23 and 24 (depending on zoning) say when approval isn't needed, as long as you meet their development guidelines.</p>
<ul>
<li><strong>Policy 23:</strong> Residential and Mixed Use zones.</li>
<li><strong>Policy 24:</strong> Rural Residential, Rural Smallholdings and Rural zones.</li>
</ul>
<p>These policies set the combined maximum floor area and height of all outbuildings on your lot, so count your existing sheds too.</p>

<h2>Carports can go in front of the house</h2>
<p>In Residential, Rural Residential, Rural Smallholdings and Rural (under 40 ha) zones, outbuildings are generally not supported between the house and the front boundary, <strong>except carports</strong>. You still need to meet front setback rules. Try our <a href="/front-setback-carport-calculator">front setback carport calculator</a>.</p>

<h2>Other rules to watch</h2>
<ul>
<li><strong>Zincalume or unpainted steel</strong> roof or wall cladding needs development approval in those zones, and is only allowed if glare won't bother neighbours or traffic.</li>
<li>On vacant Residential land, you can't build an outbuilding until a house permit is granted.</li>
<li>On vacant rural-type lots, you need proof of a house build contract and deposit, or a house application approved at the same time.</li>
</ul>
<p>A carport with a solid door is a garage. Read <a href="/carport-vs-garage">carport vs garage</a>. Planning Services: 9622 6133 or records@northam.wa.gov.au.</p>
"""

FAQS = [
    ("Do I need a permit for a carport in Northam?",
     "Yes if it's over 10 m², which almost every carport is. The Shire treats carports as outbuildings."),
    ("Can I put a carport in my front yard in Northam?",
     "Carports are the exception. Other outbuildings generally aren't supported between the house and the front boundary, but carports can be, subject to setbacks."),
    ("Can my Northam carport have a zincalume roof?",
     "Only with development approval in Residential and rural-type zones, and only if glare won't affect neighbours or traffic."),
    ("Can I build a carport before my house in Northam?",
     "Not on Residential land without a house building permit first. Rural-type lots need proof of a house contract or a house application."),
]


def page(S):
    return {"path": "shire-of-northam-carport-rules.html", "published": "2026-12-15", "type": "Council guide", "icon": "pin",
            "card": "Shire of Northam carport rules: the 10 m² permit trigger, Policies 23 and 24, front yards and zincalume.",
            "title": "Shire of Northam Carport Rules (2026)",
            "desc": "Shire of Northam carport rules: when a carport needs a building permit, planning approval under Policies 23 and 24, front yard placement, zincalume cladding and vacant lots.",
            "eyebrow": "Council guide", "h1": "Shire of Northam carport rules", "crumb": "Northam carport rules",
            "answer": "<p>In the Shire of Northam, a carport over <strong>10 m²</strong> needs a building permit, as it's treated as an outbuilding. Planning approval depends on your zone and Policies 23 and 24. Unlike sheds, carports can usually go in front of the house, but zincalume cladding needs approval.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-size-without-approval", "Carport size without approval"), ("/front-setback-carport-calculator", "Front setback carport calculator"), ("/carport-vs-garage", "Carport vs garage")],
            "sources": [("Domestic Outbuildings Information Sheet, Shire of Northam", "https://www.northam.wa.gov.au/documents/999/domestic-outbuildings")]}
