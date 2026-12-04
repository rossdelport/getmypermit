BODY = """
<h2>Do you need planning approval?</h2>
<p>The Shire of Augusta Margaret River says that <strong>in most cases</strong> a granny flat doesn't need planning approval if it meets the R-Codes deemed-to-comply rules. The Shire lists these as:</p>
<ul>
<li>A maximum size of <strong>70 m²</strong> (plot ratio area).</li>
<li>One extra parking bay for the granny flat, on top of the main house's parking.</li>
<li>Meeting all other R-Code and scheme rules, such as height and setbacks.</li>
<li>Colours, roof pitch and materials that suit the main house.</li>
</ul>
<p>Anything outside these may need planning approval. Read <a href="/granny-flat-no-planning-approval">granny flats without planning approval</a> and check your size with the <a href="/granny-flat-size-calculator">granny flat size calculator</a>.</p>

<h2>Applying for planning approval</h2>
<p>If you do need it, fill in the Shire's Application for Development Approval form, which includes a checklist of what to attach. Parking is a common sticking point, so see <a href="/granny-flat-parking">granny flat parking</a>.</p>

<h2>Building permit and health approval</h2>
<p>You'll also need a building permit, and you may need approval from the Shire's Environmental Health team (for example, for septic systems). For the building permit, lodge:</p>
<ul>
<li>the completed application form,</li>
<li>owner-builder approval from the Building Services Board, if you're the builder,</li>
<li>registered builder details, if using one,</li>
<li>the fee, and any extra information the Shire asks for.</li>
</ul>
<p>The Shire recommends calling first for advice on which approvals you'll need: 08 9780 5255.</p>
"""

FAQS = [
    ("Do I need planning approval for a granny flat in Margaret River?",
     "Usually not, if it's 70 m² or less, has an extra parking bay, suits the main house and meets the other R-Code rules."),
    ("How big can a granny flat be in Augusta Margaret River?",
     "Up to 70 m² (plot ratio area) without planning approval. Bigger may need approval."),
    ("Does a granny flat need its own parking in Margaret River?",
     "Yes. The Shire says one dedicated bay is needed on top of the main house's parking."),
    ("Does a granny flat need to match the house in Margaret River?",
     "Yes. Its colour, roof pitch and materials should be compatible with the main house."),
]


def page(S):
    return {"path": "shire-of-augusta-margaret-river-granny-flat-rules.html", "published": "2026-12-05", "type": "Council guide", "icon": "pin",
            "card": "Shire of Augusta Margaret River granny flat rules: 70 m² limit, extra parking bay, matching design, and when you need planning and building approval.",
            "title": "Augusta Margaret River Granny Flat Rules (2026)",
            "desc": "Shire of Augusta Margaret River granny flat rules: planning exemption up to 70 m², one extra parking bay, matching colour and roof pitch, building permit and health approvals.",
            "eyebrow": "Council guide", "h1": "Shire of Augusta Margaret River granny flat rules", "crumb": "Margaret River granny flats",
            "answer": "<p>In the Shire of Augusta Margaret River, a granny flat usually doesn't need planning approval if it's <strong>70 m²</strong> or less, has <strong>one extra parking bay</strong>, suits the main house and meets the other R-Code rules. You still need a building permit.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flat without planning approval"), ("/granny-flat-size-calculator", "Granny flat size calculator"), ("/granny-flat-parking", "Granny flat parking")],
            "sources": [("Ancillary dwelling (granny flats), Shire of Augusta Margaret River", "https://www.amrshire.wa.gov.au/planning-and-building/building-your-property/ancillary-dwelling-(granny-flats)")]}
