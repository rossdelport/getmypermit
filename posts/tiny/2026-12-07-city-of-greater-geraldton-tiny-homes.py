BODY = """
<h2>Tiny homes on wheels count as caravans</h2>
<p>The City of Greater Geraldton's May 2026 information sheet covers caravans used as temporary accommodation. A caravan is defined as something built to be towed by a vehicle and used for living in, which is how most tiny homes on wheels are treated in WA. A tiny home without wheels is a building and needs normal approvals. See <a href="/wheels-vs-fixed-tiny-home">wheels vs fixed tiny homes</a>.</p>

<h2>No planning approval needed</h2>
<p>The City says recent changes have removed the need for planning approval in these cases. Instead, the process runs through health and building requirements.</p>

<h2>Up to 24 months on any private property</h2>
<p>You can live in a caravan or tiny home on wheels on any private property for up to <strong>24 months</strong> if you have:</p>
<ul>
<li>written approval from the landowner, and</li>
<li>written approval from the City under Regulation 11A of the Caravan Parks and Camping Grounds Regulations.</li>
</ul>
<p>You can apply again to extend past 24 months. Approval is at the City's discretion, and it may ask the neighbours. Work out your timeline with the <a href="/tiny-home-stay-calculator">tiny home stay calculator</a>.</p>

<h2>Conditions</h2>
<ul>
<li>Meet health, safety and building requirements.</li>
<li>Keep the caravan and site tidy so it doesn't hurt local amenity.</li>
<li>Have proper toilet, shower and washing facilities connected to approved water and effluent disposal.</li>
</ul>
<p>The City gives examples of temporary use: while building a house, after an emergency, or for seasonal workers.</p>

<h2>What to apply with</h2>
<ul>
<li>Written consent from the landowner.</li>
<li>A site plan showing where the caravan will go.</li>
<li>Details of the caravan: size, facilities and how long you'll use it.</li>
<li>Proof of water and effluent connections.</li>
<li>A short statement of why you need it.</li>
</ul>
<p>Contact the City on (08) 9956 6600 or council@cgg.wa.gov.au. For the state-wide picture, read <a href="/live-in-caravan-on-own-land-wa">living in a caravan on your own land in WA</a>.</p>
"""

FAQS = [
    ("Can I live in a tiny home on wheels in Geraldton?",
     "Yes, for up to 24 months on private property with written approval from the landowner and the City."),
    ("Do I need planning approval for a tiny home on wheels in Geraldton?",
     "No. The City says planning approval is no longer needed. It's handled through health and building requirements."),
    ("Can I stay longer than 24 months in Geraldton?",
     "You can reapply for an extension. Approval is at the City's discretion."),
    ("What services does a tiny home need in Geraldton?",
     "Toilet, shower and washing facilities connected to an approved water supply and effluent disposal system."),
]


def page(S):
    return {"path": "city-of-greater-geraldton-tiny-homes.html", "published": "2026-12-07", "type": "Council guide", "icon": "pin",
            "card": "City of Greater Geraldton tiny home rules: up to 24 months on private land, no planning approval, and what to apply with.",
            "title": "City of Greater Geraldton Tiny Home Rules (2026)",
            "desc": "City of Greater Geraldton tiny homes on wheels and caravans: 24 months on private property, no planning approval, landowner and City approval, services and the application checklist.",
            "eyebrow": "Council guide", "h1": "City of Greater Geraldton tiny home rules", "crumb": "Geraldton tiny homes",
            "answer": "<p>In the City of Greater Geraldton, you can live in a caravan or tiny home on wheels on private property for up to <strong>24 months</strong> with written approval from the landowner and the City. Planning approval isn't needed, but water and effluent must be approved.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/wheels-vs-fixed-tiny-home", "Wheels vs fixed tiny homes"), ("/tiny-home-stay-calculator", "Tiny home stay calculator"), ("/live-in-caravan-on-own-land-wa", "Living in a caravan on your own land in WA")],
            "sources": [("Caravans for Temporary Accommodation Information Sheet, City of Greater Geraldton", "https://www.cgg.wa.gov.au/documents/1580/caravans-for-temporary-accommodation-information-sheet")]}
