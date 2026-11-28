
BODY = """
<h2>Do you need planning approval?</h2>
<p>The City of Belmont says you <strong>don't</strong> need development (planning) approval for a granny flat (ancillary dwelling) if it meets the deemed-to-comply rules of the R-Codes and the property isn't heritage listed. If it doesn't, you'll need development approval first. See <a href="/granny-flat-no-planning-approval">granny flats without planning approval</a>.</p>

<h2>You always need a building permit</h2>
<p>Even when no planning approval is needed, a granny flat in Belmont needs a building permit. Read <a href="/granny-flat-building-permit">granny flat building permits</a>.</p>

<h2>Size: up to 100 m² is possible</h2>
<p>The R-Codes usually cap a granny flat at 70 m². Belmont's checklist says the City will <strong>generally consider</strong> up to <strong>100 m²</strong> if you give it a dedicated parking bay and everything else complies. A bigger flat like this goes through development approval. Check your numbers with the <a href="/granny-flat-size-calculator">granny flat size calculator</a>.</p>

<h2>Who can live there</h2>
<p>Anyone can live in the granny flat. It doesn't have to be family. But it can't be subdivided or sold separately from the main house.</p>

<h2>What to include if you need development approval</h2>
<ul>
<li>A certificate of title no older than <strong>6 months</strong>.</li>
<li>A site plan at <strong>1:200</strong>.</li>
<li>Floor plans and elevations at <strong>1:100</strong>.</li>
<li>Details about any trees, because the City's tree rules (Local Planning Policy 21) may apply.</li>
</ul>

<h2>Other things to know</h2>
<ul>
<li>Adding a granny flat usually raises your property's <strong>Gross Rental Value</strong>, so your rates may go up.</li>
<li>You may need separate meters or sub-meters for water and power.</li>
</ul>
"""

FAQS = [
    ("Do I need planning approval for a granny flat in Belmont?",
     "Not if it meets the R-Codes deemed-to-comply rules and the property isn't heritage listed. You still need a building permit."),
    ("How big can a granny flat be in Belmont?",
     "The City will generally consider up to 100 m² if there's a dedicated parking bay and everything else complies."),
    ("Who can live in a Belmont granny flat?",
     "Anyone. It doesn't have to be a family member, but it can't be subdivided from the main house."),
    ("Will a granny flat raise my rates in Belmont?",
     "Usually yes. The City says it increases the property's Gross Rental Value, which rates are based on."),
]


def page(S):
    return {"path": "city-of-belmont-granny-flat-rules.html", "published": "2026-11-29", "type": "Council guide", "icon": "pin",
            "card": "City of Belmont granny flat rules: when you skip planning approval, the 100 m² option with a parking bay, and rates.",
            "title": "City of Belmont Granny Flat Rules (2026)",
            "desc": "City of Belmont granny flat rules: when no development approval is needed, building permits, up to 100 m² with a dedicated parking bay, who can live there, what to lodge and rates.",
            "eyebrow": "Council guide", "h1": "City of Belmont granny flat rules", "crumb": "Belmont granny flat rules",
            "answer": "<p>In the City of Belmont, a granny flat that meets the R-Codes and isn't heritage listed needs <strong>no planning approval</strong>, but it always needs a <strong>building permit</strong>. The City will generally consider up to <strong>100 m²</strong> if you add a dedicated parking bay. Anyone can live in it.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/granny-flat-no-planning-approval", "Granny flats without planning approval"), ("/granny-flat-building-permit", "Granny flat building permits"), ("/granny-flat-size-calculator", "Granny flat size calculator")],
            "sources": [("Ancillary dwelling (granny flat) checklist (31 Aug 2026), City of Belmont", "https://www.belmont.wa.gov.au/docs/ecm/ancillary-dwelling-(granny-flat)-checklist")]}
