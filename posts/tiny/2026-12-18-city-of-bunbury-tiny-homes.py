BODY = """
<h2>How Bunbury treats tiny homes</h2>
<p>The City of Bunbury says tiny homes, modular pods and prefabricated dwellings are not their own category in the planning rules. They're assessed like any other home, under the R-Codes. Depending on use and setup, one may count as a:</p>
<ul>
<li>Single house,</li>
<li>Grouped dwelling,</li>
<li>Ancillary dwelling (granny flat), or</li>
<li>Residential building.</li>
</ul>
<p>That label decides which approvals you need. See <a href="/tiny-home-vs-transportable">tiny home vs transportable</a>.</p>

<h2>Planning approval</h2>
<p>If the tiny home meets the R-Codes, planning approval may not be needed. Where it is needed, the City has <strong>60 days</strong> to decide, or up to <strong>90 days</strong> if it has to be advertised.</p>

<h2>Building permit</h2>
<p>A building permit is still needed before a tiny home or pod is built or installed. The City has <strong>10 business days</strong> for a certified application and <strong>25</strong> for an uncertified one.</p>

<h2>Services and health</h2>
<p>Like any home, it must connect to power, water and wastewater, and meet health rules.</p>

<h2>Beware "permit-free" claims</h2>
<p>The City warns that some ads call tiny homes or pods "permit-free" or "no approvals". That can be misleading. Whether you need approval depends on use, location, size and value. In many cases, planning or building approval applies.</p>

<h2>Tiny home on wheels?</h2>
<p>A tiny home on a trailer is usually treated like a caravan, under different state rules. See <a href="/tiny-home-vs-caravan">tiny home vs caravan</a> and <a href="/live-in-caravan-on-own-land-wa">living in a caravan on your own land</a>.</p>
<p>The City suggests calling 9792 7000 before you buy. Councils vary, so check your lot.</p>
"""

FAQS = [
    ("Do I need approval for a tiny home in Bunbury?",
     "Usually a building permit, yes. Planning approval may not be needed if the home meets the R-Codes."),
    ("How does Bunbury classify a tiny home?",
     "Like any other home: as a single house, grouped dwelling, ancillary dwelling or residential building, depending on use."),
    ("How long does tiny home approval take in Bunbury?",
     "Planning approval 60 days, or 90 if advertised. Building permits 10 business days certified or 25 uncertified."),
    ("Are permit-free tiny homes allowed in Bunbury?",
     "The City says permit-free claims can be misleading. In many cases planning or building approval applies."),
]


def page(S):
    return {"path": "city-of-bunbury-tiny-homes.html", "published": "2026-12-18", "type": "Council guide", "icon": "pin",
            "card": "City of Bunbury tiny home rules: how pods are classed, approvals, timeframes and permit-free claims.",
            "title": "City of Bunbury Tiny Home Rules (2026)",
            "desc": "City of Bunbury tiny home and pod rules: how they're classed under the R-Codes, when planning approval and building permits apply, timeframes and permit-free claims.",
            "eyebrow": "Council guide", "h1": "City of Bunbury tiny home rules", "crumb": "Bunbury tiny homes",
            "answer": "<p>The City of Bunbury assesses tiny homes and pods like any other home, under the R-Codes. Planning approval may not be needed if it complies, but a <strong>building permit</strong> is still required. It must also connect to power, water and wastewater.</p>",
            "body": BODY, "faqs": FAQS,
            "related": [("/tiny-home-vs-caravan", "Tiny home vs caravan"), ("/tiny-home-vs-transportable", "Tiny home vs transportable"), ("/live-in-caravan-on-own-land-wa", "Living in a caravan on your own land")],
            "sources": [("Tiny homes and prefabricated pods: what you need to know before you buy, City of Bunbury", "https://www.bunbury.wa.gov.au/news/tiny-homes-pods-prefabricated-dwellings-approvals")]}
