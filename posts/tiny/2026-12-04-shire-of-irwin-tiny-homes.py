BODY = """
<h2>Tiny homes on wheels are caravans</h2>
<p>The Shire of Irwin's local planning policy on caravans and tiny homes (adopted November 2024) treats a tiny home on wheels as a caravan under state law. Under the caravan regulations, the Shire can approve living in one on private land for up to <strong>24 months</strong> in a row. It's meant to be temporary, not permanent. Fixed tiny homes on foundations are treated as buildings instead. See <a href="/wheels-vs-fixed-tiny-home">wheels vs fixed tiny homes</a>.</p>

<h2>Where it's allowed</h2>
<table>
<tr><th>Zone</th><th>Caravan</th><th>Tiny home on wheels</th></tr>
<tr><td>Rural and Rural Smallholdings</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Rural Residential</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Residential R2.5 and lower</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Special Residential, R5 and higher (vacant lot)</td><td>No</td><td>Yes</td></tr>
<tr><td>Residential R5 and higher (with a house)</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Other zones</td><td colspan="2">Case by case</td></tr>
</table>
<p>The Shire prefers tiny homes on wheels over caravans for longer stays. Only <strong>one</strong> caravan or tiny home is approved per lot.</p>

<h2>Placement and services</h2>
<ul>
<li>Follow the scheme and R-Code setbacks.</li>
<li>If there's a house, park it behind the house and screen it from the street and neighbours.</li>
<li>Connect to scheme water and sewer if available, or an approved septic plus drinking water.</li>
<li>Provide a 240 litre bin if you're in the bin collection area.</li>
<li>Keep it out of bushfire-prone and flood-prone land where possible.</li>
<li>Keep the wheels on, registered and roadworthy, and able to move within 24 hours.</li>
<li>A tiny home must be self-contained with its own kitchen, bathroom, washing and toilet.</li>
</ul>

<h2>What counts as a tiny home on wheels</h2>
<p>Under the policy, it must be built on a towable trailer and be under 2.5 m wide, 4.3 m high and 12.5 m long, and no more than 4.5 tonnes. Converted buses, vans, sea containers, dongas and park homes don't count.</p>

<h2>How to apply</h2>
<p>Send a written application with a site plan, photos, the time you want approval for, details of water, power, waste and effluent, and the <strong>$147</strong> fee set in the policy. The Shire may advertise it to neighbours. Check your time limits with the <a href="/tiny-home-stay-calculator">tiny home stay calculator</a> or read <a href="/live-in-caravan-on-own-land-wa">living in a caravan on your own land</a>.</p>
"""

FAQS = [
    ("How long can I live in a tiny home on wheels in Irwin?",
     "Up to 24 months in a row with Shire approval. The policy doesn't allow permanent use."),
    ("Can I put a tiny home on a vacant block in Irwin?",
     "Yes in most residential, rural and special residential zones, but not a caravan on vacant R5 or higher or Special Residential land."),
    ("How many tiny homes can go on one lot in Irwin?",
     "Only one caravan or tiny home on wheels per lot."),
    ("What's the application fee for a tiny home in Irwin?",
     "The Shire's policy lists a $147 application fee."),
]


def page(S):
    return {"path": "shire-of-irwin-tiny-homes.html", "published": "2026-12-04", "type": "Council guide", "icon": "pin",
            "card": "Shire of Irwin tiny home rules: up to 24 months, which zones allow it, one per lot, services, size limits and the $147 application fee.",
            "title": "Shire of Irwin Tiny Home Rules (2026)",
            "desc": "Shire of Irwin tiny home on wheels policy: 24-month approvals, zone table, one per lot, screening and services, size definition (2.5 m wide, 4.5 t) and what to lodge.",
            "eyebrow": "Council guide", "h1": "Shire of Irwin tiny home rules", "crumb": "Irwin tiny homes",
            "answer": "<p>In the Shire of Irwin, a tiny home on wheels is treated as a caravan. The Shire can approve living in one for up to <strong>24 months</strong>, one per lot, in most residential and rural zones. It must stay on wheels, be self-contained and be connected to proper services.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/wheels-vs-fixed-tiny-home", "Wheels vs fixed tiny home"), ("/tiny-home-stay-calculator", "Tiny home stay calculator"), ("/live-in-caravan-on-own-land-wa", "Live in a caravan on your own land")],
            "sources": [("Caravans and Tiny Homes for Temporary Accommodation local planning policy, Shire of Irwin", "https://irwin.wa.gov.au/wp-content/uploads/2024/11/Caravans-Tiny-Homes-for-Temporary-Accommodation.pdf")]}
