BODY = """
<h2>Does my shed need a permit?</h2>
<p>The Shire of Serpentine Jarrahdale says most standalone sheds, garages and workshops need building approval before they're placed or built. The only exemption it lists is:</p>
<ul>
<li>A shed <strong>under 10 m²</strong> and <strong>no higher than 2.4 m</strong>, which is about a 3 m by 3 m garden shed.</li>
</ul>
<p>Anything bigger needs a permit. Check yours with our <a href="/shed-size-checker">shed size checker</a>.</p>

<h2>Where it can go</h2>
<p>Effluent systems (septic tanks and leach drains) and easements can limit where a shed goes, so your plans must show the distance to each. Many SJ blocks are on septic, so check this early.</p>

<h2>What to lodge</h2>
<ul>
<li>A BA1 (certified) or BA2 (uncertified) form, with all owners listed and the builder section signed.</li>
<li>The application fees from the Shire's fee schedule.</li>
<li>A certificate of design compliance, only for a BA1.</li>
<li>A site plan at 1:200 or larger showing setbacks to boundaries and other buildings, shed size, soak wells or rainwater tanks, easements, and distance to septic tanks and leach drains.</li>
<li>A floor plan at 1:100 with walls, windows and doors.</li>
<li>Elevations at 1:100 with wall heights, materials, windows and doors.</li>
<li>Engineering signed by a structural engineer: footings, slab, construction and tie-down details.</li>
</ul>
<p>A <strong>second-hand shed</strong> needs a recent engineer's endorsement for your site. See our <a href="/shed-permit-checklist">shed permit checklist</a>.</p>

<h2>Bushfire areas</h2>
<p>If the shed is within <strong>6 m of a house</strong> on a bushfire prone block, you may need a BAL assessment. You can reuse the BAL report from your house only if it's less than 2 years old and has no expiry date. The result can add building requirements.</p>

<h2>Check planning and health first</h2>
<p>The Shire says many applications are held up because planning and health rules weren't considered. Talk to both teams before you lodge. A shed is a Class 10a building. Read <a href="/what-is-a-class-10a-building">what a Class 10a building is</a>. Call 9526 1111 or email info@sjshire.wa.gov.au.</p>
"""

FAQS = [
    ("What size shed can I build without a permit in Serpentine Jarrahdale?",
     "A shed under 10 m² and no higher than 2.4 m, roughly a 3 m by 3 m garden shed."),
    ("Do I need engineering for a shed in SJ?",
     "Yes. The Shire asks for engineering signed by a structural engineer showing footings, slab and tie-down details."),
    ("Can I use a second-hand shed in Serpentine Jarrahdale?",
     "Yes, but it needs a recent structural engineer's endorsement for your site."),
    ("Does my shed need a BAL assessment?",
     "It may, if it's within 6 m of a house on a bushfire prone block. A house BAL report under 2 years old can usually be reused."),
]


def page(S):
    return {"path": "shire-of-serpentine-jarrahdale-shed-rules.html", "published": "2026-12-14", "type": "Council guide", "icon": "pin",
            "card": "Shire of Serpentine Jarrahdale shed rules: the 10 m² exemption, septic distances, engineering and BAL.",
            "title": "Shire of Serpentine Jarrahdale Shed Rules (2026)",
            "desc": "Shire of Serpentine Jarrahdale shed rules: the 10 m² and 2.4 m exemption, septic and easement distances, what to lodge, second-hand sheds and BAL assessments.",
            "eyebrow": "Council guide", "h1": "Shire of Serpentine Jarrahdale shed rules", "crumb": "Serpentine Jarrahdale shed rules",
            "answer": "<p>In the Shire of Serpentine Jarrahdale, most sheds, garages and workshops need building approval. Only sheds <strong>under 10 m²</strong> and <strong>no higher than 2.4 m</strong> are exempt. You need signed engineering, and a BAL assessment may apply within 6 m of a house.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/shed-size-checker", "Shed size checker"), ("/shed-permit-checklist", "Shed permit checklist"), ("/what-is-a-class-10a-building", "What is a Class 10a building?")],
            "sources": [("Sheds, Garages and Workshops, Shire of Serpentine Jarrahdale", "https://www.sjshire.wa.gov.au/planning-building-and-roads/building/building-advice/sheds-garages-and-workshops.aspx")]}
