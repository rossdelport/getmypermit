BODY = """
<h2>How Northam handles a tiny home on wheels</h2>
<p>The Shire of Northam approves longer stays in a caravan through its <strong>Application for Temporary Accommodation (up to 24 months)</strong>, under the state camping regulations. The Shire defines a caravan as a vehicle fitted or designed for people to live in. A tiny home on wheels that can be registered as a vehicle is usually treated the same way, but confirm with the Shire's Health Services team first. Compare with <a href="/tiny-home-vs-caravan">tiny home vs caravan</a>.</p>

<h2>Key points from the Shire's form</h2>
<table>
<tr><th>Item</th><th>Detail</th></tr>
<tr><td>Longest approval</td><td>Up to 24 months</td></tr>
<tr><td>Application fee</td><td>$182 (2025/26 form)</td></tr>
<tr><td>Processing time</td><td>Allow at least 14 working days</td></tr>
<tr><td>What's approved</td><td>Only fully self-contained caravans</td></tr>
<tr><td>Zones on the form</td><td>Residential, Rural, Rural Smallholdings</td></tr>
<tr><td>Power</td><td>Fossil fuel generators not permitted</td></tr>
</table>
<p>If you're not the owner, the landowner must sign their consent. Track your nights with our <a href="/tiny-home-stay-calculator">tiny home stay calculator</a>.</p>

<h2>What you'll need</h2>
<ul>
<li>A site plan showing where the home sits, its setbacks from streets, fences and boundaries, and the location of water, power, wastewater, hot water, clothesline and bins.</li>
<li>A floor plan showing sleeping areas, kitchen, bathroom, laundry and toilet.</li>
<li>Photos of the home and a copy of its current vehicle registration. See <a href="/tiny-home-registration-wa">tiny home registration in WA</a>.</li>
<li>Details of drinking water, gas bottles, and how wastewater and toilet waste are handled (sewer or onsite system).</li>
<li>A smoke alarm, fire blanket and dry powder extinguisher.</li>
</ul>

<h2>Bushfire areas</h2>
<p>If your block is bushfire prone, you need at least <strong>3 m</strong> of defendable space around the home. A Bushfire Management Plan is needed if the property is rated BAL-29 or higher. The form also asks whether you've told your local bushfire brigade.</p>

<p>Email the form to records@northam.wa.gov.au or post it to PO Box 613, Northam WA 6401. The Shire may inspect the site, and incomplete applications aren't accepted. Read the Shire's Temporary Accommodation Policy before applying.</p>
"""

FAQS = [
    ("Can I live in a tiny home in the Shire of Northam?",
     "You can apply for temporary accommodation approval for up to 24 months. The Shire only approves fully self-contained caravans, so check your tiny home qualifies."),
    ("How much does a Northam temporary accommodation application cost?",
     "The 2025/26 form lists a $182 fee. Allow at least 14 working days for processing."),
    ("Can I use a generator for a tiny home in Northam?",
     "No. The Shire's form says fossil fuel generators are not permitted."),
    ("What bushfire rules apply to a tiny home in Northam?",
     "In a bushfire prone area you need at least 3 m of defendable space, and a Bushfire Management Plan if the BAL is 29 or higher."),
]


def page(S):
    return {"path": "shire-of-northam-tiny-homes.html", "published": "2026-12-12", "type": "Council guide", "icon": "pin",
            "card": "Shire of Northam tiny home rules: 24-month temporary accommodation, $182 fee, self-contained only, bushfire rules.",
            "title": "Shire of Northam Tiny Home Rules (2026)",
            "desc": "Shire of Northam tiny home rules: temporary accommodation for up to 24 months, the $182 fee, self-contained requirement, no generators, bushfire rules and what to lodge.",
            "eyebrow": "Council guide", "h1": "Shire of Northam tiny home rules", "crumb": "Northam tiny home rules",
            "answer": "<p>In the Shire of Northam, you can apply to live in a caravan or tiny home on wheels for up to <strong>24 months</strong> as temporary accommodation. The fee is $182, only <strong>fully self-contained</strong> homes are approved, and generators aren't allowed.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/tiny-home-vs-caravan", "Tiny home vs caravan"), ("/tiny-home-stay-calculator", "Tiny home stay calculator"), ("/tiny-home-registration-wa", "Tiny home registration in WA")],
            "sources": [("Application for Temporary Accommodation (up to 24 months), Shire of Northam", "https://www.northam.wa.gov.au/documents/333/temporary-accommodation-information-and-application")]}
