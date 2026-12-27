BODY = """
<h2>Do you need planning approval for a shed?</h2>
<p>The Shire of Esperance's Outbuildings policy says a residential shed needs <strong>no planning approval</strong> if:</p>
<ul>
<li>It's no bigger than <strong>10% of your lot or 100 m&sup2;</strong>, whichever is smaller.</li>
<li>Walls are no higher than <strong>3.0 m</strong> and the ridge no higher than <strong>4.2 m</strong>.</li>
<li>It meets the scheme setbacks and the total shed area limit.</li>
<li>Your lot isn't in a Special Control Area (some exceptions apply).</li>
</ul>
<p>Farm buildings in the Rural Smallholdings and Rural zones are also exempt if they're at least 20 m from side boundaries and 100 m from any highway. See the <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Limits with planning approval</h2>
<table>
<tr><th>Zone</th><th>Total shed area</th><th>Max wall</th><th>Max ridge</th></tr>
<tr><td>Residential, Rural Townsite, Urban Development</td><td>10% of lot (lots to 1,000 m&sup2;) or 100 m&sup2;</td><td>3.6 m</td><td>4.2 m</td></tr>
<tr><td>Rural Residential, and rural lots under 20 ha</td><td>200 m&sup2;</td><td>4.5 m</td><td>6.0 m</td></tr>
</table>
<p>The Shire can allow up to <strong>25% more area</strong> and <strong>10% more height</strong>. Bigger sheds are judged case by case: you'll need to show why you need it, keep it behind the front of the house, and use non-reflective cladding or screening. Rural and Rural Smallholdings lots of 20 ha or more have no set size limit, only setbacks. See <a href="/rural-shed-approval">rural shed approval</a>.</p>

<h2>Other rules</h2>
<ul>
<li>A shed can't be lived in, or used for business without home business approval.</li>
<li>In residential areas a shed won't be approved until the house is approved or built, and the house needs its building permit first.</li>
<li>Zincalume, shiny metal and white metal count as reflective materials.</li>
<li>If your shed doesn't meet the setbacks, your neighbours will be asked for comment.</li>
</ul>

<h2>Building permit</h2>
<p>Most sheds still need a building permit. The Shire's checklist asks for engineering sign-off for steel frames, a minimum N3 wind rating, footings at least 1.2 m from septic tanks and 1.8 m from leach drains, and corrosion-resistant fixings within 1 km of the ocean. Building Services: (08) 9071 0676. Councils vary, so check your zoning. See the <a href="/shed-permit-checklist">shed permit checklist</a>.</p>
"""

FAQS = [
    ("How big can a shed be in Esperance without planning approval?",
     "Up to 10% of your lot or 100 m2, whichever is smaller, with walls up to 3.0 m and a ridge up to 4.2 m."),
    ("How big can a shed be on a rural residential lot in Esperance?",
     "Up to 200 m2 in total, with walls up to 4.5 m and a ridge up to 6.0 m, with planning approval."),
    ("Can I build a shed before my house in Esperance?",
     "Not in residential areas. The house must be approved or built first."),
    ("Can I live in a shed in Esperance?",
     "No. The Shire's policy doesn't allow sheds to be used for living in."),
]


def page(S):
    return {"path": "shire-of-esperance-shed-rules.html", "published": "2026-12-28", "type": "Council guide", "icon": "pin",
            "card": "Shire of Esperance shed rules: planning-free sizes, zone limits, heights and permit checklist.",
            "title": "Shire of Esperance Shed Rules (2026)",
            "desc": "Shire of Esperance shed rules from its Outbuildings policy: no planning approval up to 10% of lot or 100 m2, residential and rural residential limits, heights, variations and permits.",
            "eyebrow": "Council guide", "h1": "Shire of Esperance shed rules", "crumb": "Esperance sheds",
            "answer": "<p>In the Shire of Esperance, a residential shed usually needs <strong>no planning approval</strong> if it's no bigger than <strong>10% of your lot or 100 m&sup2;</strong> (whichever is smaller), with walls up to 3.0 m. Rural residential lots can have up to 200 m&sup2; with approval. Most sheds still need a building permit.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/rural-shed-approval", "Rural shed approval"), ("/shed-permit-checklist", "Shed permit checklist")],
            "sources": [("Local Planning Policy: Outbuildings, Shire of Esperance", "https://www.esperance.wa.gov.au/documents/1477/outbuildings"),
                        ("Carports, Patios and Sheds Checklist, Shire of Esperance", "https://www.esperance.wa.gov.au/documents/1551/carports-patios-and-sheds-checklist")]}
