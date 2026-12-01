BODY = """
<h2>What counts as a granny flat</h2>
<p>The Town of East Fremantle calls it an <strong>ancillary dwelling</strong>: a self-contained home that can be attached to, built into, or separate from a single house on the same lot.</p>

<h2>You always need a building permit</h2>
<p>The Town says a <strong>building permit is always required</strong> for a granny flat, whether or not it needs planning approval.</p>

<h2>Heritage properties need planning approval</h2>
<p>East Fremantle has many heritage-listed homes, and this matters a lot here:</p>
<ul>
<li><strong>Category A or Category B heritage:</strong> development approval is required.</li>
<li><strong>Category C heritage:</strong> development approval is likely required. The Town suggests calling a planner on (08) 9339 9339 first.</li>
</ul>

<h2>When you usually skip planning approval</h2>
<p>On residential land that isn't heritage-affected, development approval is usually <strong>not</strong> needed if the granny flat:</p>
<ul>
<li>Has an internal floor area of <strong>70 m² or less</strong>.</li>
<li>Has parking that meets the R-Codes. See <a href="/granny-flat-parking">granny flat parking</a>.</li>
<li>Sits <strong>behind the street setback line</strong>.</li>
<li>Still lets the main house meet its open space and outdoor living area rules.</li>
<li>Meets all other R-Code rules (like boundary setbacks) and the Town's Residential Design Guidelines (like roof pitch).</li>
</ul>
<p>The Town notes three R-Code rules don't apply to the granny flat itself: site area, street surveillance and outdoor living area. Read more in <a href="/granny-flat-no-planning-approval">granny flats without planning approval</a> and <a href="/granny-flat-setbacks-wa">granny flat setbacks</a>.</p>

<h2>Contact</h2>
<p>Town of East Fremantle, 135 Canning Highway, East Fremantle. Phone (08) 9339 9339, admin@eastfremantle.wa.gov.au.</p>
"""

FAQS = [
    ("Do I need a building permit for a granny flat in East Fremantle?",
     "Yes. The Town says a building permit is always required for an ancillary dwelling."),
    ("Do I need planning approval for a granny flat in East Fremantle?",
     "Yes if your property is Category A or B heritage, and likely if it's Category C. Otherwise usually not, if it's 70 m² or less, behind the street setback and meets the R-Codes and the Town's design guidelines."),
    ("How big can a granny flat be in East Fremantle?",
     "Up to 70 m² internal floor area without planning approval on a residential lot."),
    ("Can my granny flat go in front of the house in East Fremantle?",
     "To skip planning approval it must sit behind the street setback line."),
]


def page(S):
    return {"path": "town-of-east-fremantle-granny-flat-rules.html", "published": "2026-12-02", "type": "Council guide", "icon": "pin",
            "card": "Town of East Fremantle granny flat rules: building permit always needed, heritage categories, and when you skip planning approval.",
            "title": "Town of East Fremantle Granny Flat Rules (2026)",
            "desc": "Town of East Fremantle granny flat (ancillary dwelling) rules: building permit always required, planning approval for heritage Category A and B, 70 m² limit, street setback, parking and design guidelines.",
            "eyebrow": "Council guide", "h1": "Town of East Fremantle granny flat rules", "crumb": "East Fremantle granny flats",
            "answer": "<p>In the Town of East Fremantle, a granny flat <strong>always needs a building permit</strong>. It needs planning approval if your home is <strong>Category A or B heritage</strong>. Otherwise you usually skip planning approval if it's <strong>70 m² or less</strong>, sits behind the street setback and meets the R-Codes.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flats without planning approval"), ("/granny-flat-parking", "Granny flat parking"), ("/granny-flat-setbacks-wa", "Granny flat setbacks")],
            "sources": [("Ancillary dwelling (granny flat), Town of East Fremantle", "https://www.eastfremantle.wa.gov.au/development/building/ancillary-dwelling-granny-flat.aspx")]}
