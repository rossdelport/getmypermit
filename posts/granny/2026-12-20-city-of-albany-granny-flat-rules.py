BODY = """
<h2>The key rules</h2>
<p>The City of Albany calls a granny flat an "ancillary dwelling". It's a small, self-contained home on the same lot as an existing approved house. It can be attached, built in, or separate.</p>
<ul>
<li>Only <strong>1</strong> per lot.</li>
<li>Must go with the main house.</li>
<li>Internal floor area up to <strong>70 m²</strong>.</li>
<li>Verandahs, carports and outside storage don't count toward the 70 m².</li>
<li>Can house family members or other people.</li>
</ul>

<h2>Do you need planning approval?</h2>
<p>Not always. The City says planning approval may not be needed when the use is allowed in your zone, the property isn't on the Heritage List, and it meets all development rules. See <a href="/granny-flat-no-planning-approval">granny flat with no planning approval</a>.</p>
<p>Things that can affect it: zoning under Local Planning Scheme 2, the R-Codes, heritage, bushfire, setbacks, parking, services and on-site wastewater where there's no sewer. See <a href="/granny-flat-setbacks-wa">granny flat setbacks</a> and <a href="/granny-flat-parking">granny flat parking</a>.</p>

<h2>Building permit</h2>
<p>A building permit is <strong>always</strong> required. If you need planning approval, get it first. Plans may need structural engineering, energy-efficiency details, termite management and bushfire construction details.</p>

<h2>Converting a garage?</h2>
<p>The City warns a garage isn't automatically suitable. You may need to look at the slab and damp-proofing, ceiling height, light and ventilation, insulation, fire separation, parking and services. Sometimes a new purpose-built granny flat is more practical.</p>
"""

FAQS = [
    ("How big can a granny flat be in Albany?",
     "Up to 70 m² internal floor area. Verandahs, carports and outside storage aren't counted."),
    ("Do I need planning approval for a granny flat in Albany?",
     "Not always. It may not be needed if the use is allowed in your zone, the lot isn't heritage-listed and it meets all development rules."),
    ("Do I need a building permit for a granny flat in Albany?",
     "Yes, always. Get any planning approval first."),
    ("Can I convert my garage into a granny flat in Albany?",
     "Possibly, but the City says garages often need major upgrades to meet home building standards."),
]


def page(S):
    return {"path": "city-of-albany-granny-flat-rules.html", "published": "2026-12-20", "type": "Council guide", "icon": "pin",
            "card": "City of Albany granny flat rules: 70 m² limit, one per lot, approvals and garage conversions.",
            "title": "City of Albany Granny Flat Rules (2026)",
            "desc": "City of Albany granny flat rules: 70 m² internal floor area, one per lot, when planning approval isn't needed, building permits and converting a garage.",
            "eyebrow": "Council guide", "h1": "City of Albany granny flat rules", "crumb": "Albany granny flat rules",
            "answer": "<p>In the City of Albany, you can have one granny flat per lot, up to <strong>70 m²</strong> internal floor area. Planning approval may not be needed if it meets all the rules and isn't heritage-listed, but a <strong>building permit</strong> is always required.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flat with no planning approval"), ("/granny-flat-setbacks-wa", "Granny flat setbacks in WA"), ("/granny-flat-parking", "Granny flat parking")],
            "sources": [("Ancillary Dwellings & Garage Conversions, City of Albany", "https://www.albany.wa.gov.au/develop-build-do-business/building-structures/houses-dwellings/ancillary-dwellings.aspx")]}
