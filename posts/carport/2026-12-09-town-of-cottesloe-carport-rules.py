BODY = """
<h2>When a carport doesn't need a building permit</h2>
<p>The Town of Cottesloe's permit guide says a carport, garage or shed doesn't need a building permit only if it is:</p>
<ul>
<li>Freestanding, with a floor area of <strong>10 m² or less</strong>.</li>
<li>No more than <strong>2.4 m</strong> high if within 1 m of a boundary, or 3 m high if 1 m or more away.</li>
<li>Not built of masonry.</li>
<li>No closer to the street than the front of the house.</li>
</ul>
<p>A standard carport is bigger than 10 m², so almost all need a permit. See <a href="/carport-size-without-approval">carport size without approval</a>.</p>

<h2>Always needs a permit</h2>
<table>
<tr><th>If the carport is...</th><th>Permit?</th></tr>
<tr><td>Attached to the house</td><td>Yes</td></tr>
<tr><td>More than 10 m²</td><td>Yes</td></tr>
<tr><td>Built of masonry or containing asbestos</td><td>Yes</td></tr>
<tr><td>On vacant land</td><td>Yes</td></tr>
<tr><td>In front of the house's building line</td><td>Yes</td></tr>
</table>
<p>The Town reminds you to always check planning rules too. Carports forward of the house often need planning approval. Try our <a href="/front-setback-carport-calculator">front setback carport calculator</a>. For planning questions, call 9285 5000.</p>

<h2>Timeframes</h2>
<p>A certified BA1 is decided within 10 business days and an uncertified BA2 within 25. If the carport is over an easement, the service authority may need to consent.</p>

<h2>Lodging and the bond</h2>
<ul>
<li>Lodge by email to town@cottesloe.wa.gov.au, or in person at 109 Broome Street, Cottesloe. Our <a href="/carport-site-plan">carport site plan</a> guide helps with drawings.</li>
<li>Materials or a skip on the verge need an Application to Place Materials on Verge. Blocking a road or footpath needs a Work Zone Permit.</li>
<li>For the infrastructure bond refund, send a BA7 notice of completion and the refund form. The Town inspects the verge and footpath before paying.</li>
</ul>
"""

FAQS = [
    ("Do I need a permit for a carport in Cottesloe?",
     "Almost always. Only a freestanding, non-masonry carport of 10 m² or less, behind the house front, is exempt."),
    ("Can I build a carport in front of my house in Cottesloe?",
     "It needs a building permit, and usually planning approval too. Check with the Town on 9285 5000."),
    ("How do I lodge a carport permit in Cottesloe?",
     "By email to town@cottesloe.wa.gov.au or in person at 109 Broome Street."),
    ("How do I get my bond back in Cottesloe?",
     "Send a BA7 and the infrastructure bond refund form. The Town checks the verge before refunding."),
]


def page(S):
    return {"path": "town-of-cottesloe-carport-rules.html", "published": "2026-12-09", "type": "Council guide", "icon": "pin",
            "card": "Town of Cottesloe carport rules: the 10 m² exemption, when a permit is always needed, lodging and the bond refund.",
            "title": "Town of Cottesloe Carport Rules (2026)",
            "desc": "Town of Cottesloe carport rules: the 10 m² building permit exemption, height limits near boundaries, carports in front of the house, timeframes, lodging and the infrastructure bond.",
            "eyebrow": "Council guide", "h1": "Town of Cottesloe carport rules", "crumb": "Cottesloe carport rules",
            "answer": "<p>In the Town of Cottesloe, a carport needs a building permit unless it's freestanding, <strong>10 m² or less</strong>, not masonry and behind the front of the house. Attached carports and carports in front of the house always need one. BA1 takes up to 10 business days and BA2 up to 25.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/carport-size-without-approval", "Carport size without approval"), ("/front-setback-carport-calculator", "Front setback carport calculator"), ("/carport-site-plan", "Carport site plan")],
            "sources": [("Do I need a Building Permit? Town of Cottesloe", "https://www.cottesloe.wa.gov.au/Profiles/cottesloe/Assets/ClientData/Do-I-need-a-Building-Permit.pdf"),
                        ("Building Applications, Town of Cottesloe", "https://www.cottesloe.wa.gov.au/develop-build/building-and-construction/application-forms-and-permits.aspx"),
                        ("Building Permit, Town of Cottesloe (ABLIS)", "https://ablis.business.gov.au/service/wa/building-permit-town-of-cottesloe/23043")]}
