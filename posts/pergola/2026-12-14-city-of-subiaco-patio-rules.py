BODY = """
<h2>Does a patio need a permit in Subiaco?</h2>
<p>The City of Subiaco says a building permit is needed for any work that involves building a structure, alterations, extensions or changing ground levels. Its list names <strong>patios, verandahs, gazebos and pergolas</strong>. A few small freestanding structures are exempt under the state rules, but most patios aren't. Compare <a href="/pergola-vs-patio">pergolas and patios</a>, or check whether a <a href="/roof-on-pergola-approval">roof on a pergola</a> changes things.</p>

<h2>Check planning first</h2>
<p>The City advises checking with its planning team before you lodge, and getting any planning approval <strong>before</strong> you apply for the building permit. This speeds things up.</p>

<h2>What to lodge (uncertified BA2)</h2>
<p>Most homeowners lodge an uncertified application, where the City checks the plans. The City's checklist (updated June 2026) asks for:</p>
<ul>
<li>A BA2 form signed by all landowners, the applicant and the builder.</li>
<li>The fees from the City's building fee schedule.</li>
<li>A site plan: block shape, north point, easements, existing structures, where the patio goes, setbacks and site levels.</li>
<li>Building plans: floor plan, all elevations, a typical section, stormwater and soak well details, and engineering.</li>
<li>Footing and slab details.</li>
<li>A survey plan of the lot, or the strata plan for strata properties.</li>
</ul>
<p>Plans are uploaded as PDFs through the City's My Account. Our <a href="/patio-plans-for-council">patio plans for council guide</a> shows what to draw. If a builder has a private surveyor certify the plans, you lodge a BA1 instead.</p>

<h2>Bond and inspection fee</h2>
<p>When you lodge a building application in Subiaco you pay a <strong>standard bond and an inspection fee</strong>. The bond protects City property like verges and footpaths, and you can claim it back with the City's bond refund form. The City may also charge an infrastructure bond for work likely to damage City assets.</p>

<h2>Other things to know</h2>
<ul>
<li>Home indemnity insurance isn't needed for a patio or pergola built on its own.</li>
<li>A construction management plan is recommended, and the City has a small-project template.</li>
<li>Questions: call the City on 9237 9222.</li>
</ul>
"""

FAQS = [
    ("Do I need a permit for a patio in Subiaco?",
     "Usually yes. The City lists patios, verandahs, gazebos and pergolas as needing a building permit, apart from a few small exempt structures."),
    ("Is there a bond for a patio in Subiaco?",
     "Yes. A standard bond and an inspection fee are paid when you lodge a building application. The bond can be refunded."),
    ("Do I need planning approval for a patio in Subiaco?",
     "Sometimes. The City advises checking with planning first and getting any planning approval before lodging the building permit."),
    ("How do I lodge a patio permit in Subiaco?",
     "Upload a BA2 form and PDF plans through the City's My Account, or a BA1 if your plans are certified by a private surveyor."),
]


def page(S):
    return {"path": "city-of-subiaco-patio-rules.html", "published": "2026-12-14", "type": "Council guide", "icon": "pin",
            "card": "City of Subiaco patio rules: when you need a permit, the bond and inspection fee, and the BA2 checklist.",
            "title": "City of Subiaco Patio Rules (2026)",
            "desc": "City of Subiaco patio and pergola rules: when a building permit is needed, planning first, the BA2 checklist, the standard bond and inspection fee, and how to lodge.",
            "eyebrow": "Council guide", "h1": "City of Subiaco patio rules", "crumb": "Subiaco patio rules",
            "answer": "<p>In the City of Subiaco, patios, verandahs, gazebos and pergolas usually need a building permit. Check planning first, then lodge a BA2 with plans through My Account. Every building application also pays a <strong>standard bond and an inspection fee</strong>.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/pergola-vs-patio", "Pergola vs patio"), ("/roof-on-pergola-approval", "Roof on a pergola"), ("/patio-plans-for-council", "Patio plans for council")],
            "sources": [("Building applications and forms, City of Subiaco", "https://www.subiaco.wa.gov.au/plan-build/build-renovate/forms-permits/building-applications-and-forms/"),
                        ("Uncertified Building Permit Application Checklist, City of Subiaco", "https://www.subiaco.wa.gov.au/media/vxsfve1u/updated-checklist.pdf")]}
