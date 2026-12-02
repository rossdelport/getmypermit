BODY = """
<h2>What counts as a carport</h2>
<p>The Shire of Coolgardie says a carport is open on all sides, except where it meets the house or a boundary on one side. It can only have a door if the door is see-through. Add a solid door and it becomes a garage. See <a href="/carport-vs-garage">carport vs garage</a>.</p>

<h2>When you don't need planning approval</h2>
<p>For a single house or grouped dwelling, the Shire's carport fact sheet says no planning approval is needed if all of these are met:</p>
<ul>
<li>At least <strong>2 m</strong> from the front street boundary.</li>
<li>At least <strong>1.5 m</strong> from a secondary (side) street on a corner block.</li>
<li>Side setback of <strong>1 m</strong> for walls under 9 m long, or <strong>1.5 m</strong> for longer walls.</li>
<li>Carports take up less than <strong>50%</strong> of the lot frontage.</li>
<li>The view between the house and the street stays open.</li>
<li>If you add a new driveway, at least half the front setback stays landscaped.</li>
</ul>
<p>Work out your setback with the <a href="/front-setback-carport-calculator">front setback calculator</a>.</p>

<h2>When you do need planning approval</h2>
<p>If you can't meet one of the rules above, you need planning approval. Multiple dwellings, commercial sites and caravan parks always need it. The Shire usually asks neighbours for comment on a setback variation, and objections can send it to a Council meeting. Building on the boundary? Read <a href="/carport-on-boundary">carport on the boundary</a>.</p>
<p>To apply, lodge the form, fee, a certificate of title less than 6 months old, a site plan (1:200) and elevations (1:100).</p>

<h2>Building permit</h2>
<p>The Shire says every carport needs a building permit, even when planning approval isn't needed. Questions: 9080 2111 or planning@coolgardie.wa.gov.au.</p>
"""

FAQS = [
    ("Do I need a building permit for a carport in Coolgardie?",
     "Yes. The Shire says a building permit is always required for a carport."),
    ("How close to the street can a carport be in Coolgardie?",
     "At least 2 m from the front boundary without planning approval, or 1.5 m from a secondary street."),
    ("Can a carport have a door in Coolgardie?",
     "Only a see-through door. A solid door makes it a garage."),
    ("Will my neighbours be asked about my carport?",
     "Usually yes if you need planning approval or a setback variation. Objections can send it to Council."),
]


def page(S):
    return {"path": "shire-of-coolgardie-carport-rules.html", "published": "2026-12-03", "type": "Council guide", "icon": "pin",
            "card": "Shire of Coolgardie carport rules: 2 m front setback, 50% frontage cap, side setbacks, when planning approval is needed and why every carport needs a permit.",
            "title": "Shire of Coolgardie Carport Rules (2026)",
            "desc": "Shire of Coolgardie carport rules: planning exemption checklist, 2 m street setback, 1 m or 1.5 m side setbacks, 50% frontage limit, neighbour comments and building permits.",
            "eyebrow": "Council guide", "h1": "Shire of Coolgardie carport rules", "crumb": "Coolgardie carport rules",
            "answer": "<p>In the Shire of Coolgardie, every carport needs a <strong>building permit</strong>. You can skip planning approval if it's at least <strong>2 m</strong> from the street, meets side setbacks, covers less than <strong>50%</strong> of the frontage and keeps the view to the street open.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-vs-garage", "Carport vs garage"), ("/front-setback-carport-calculator", "Front setback carport calculator"), ("/carport-on-boundary", "Carport on the boundary")],
            "sources": [("Carports (residential) fact sheet, Shire of Coolgardie", "https://www.coolgardie.wa.gov.au/documents/12640/factsheet-carports-residential")]}
