"""WebFolio Security division generator. Called from build.py; writes /security/* pages."""
import os, json, html

BASE = "https://webfolio.page/"
EMAIL = "webfolio.page1@gmail.com"
PHONE = "+91-6200892887"
ACCESS_KEY = "a02e121f-3104-4855-96ea-cebf21f80855"  # existing public Web3Forms form key (same as contact page)
UPDATED = "2027-01-02"

NAV = [("/security/", "Overview"), ("/security/services/", "Security Services"),
       ("/security/secure-development/", "Secure Development"),
       ("/security/dedicated-engineers/", "Dedicated Engineers"),
       ("/security/#approach", "Our Approach"), ("/security/contact/", "Contact")]

SERVICES = {
 "application-security": dict(
   name="Application Security", title="Application Security Services in India | WebFolio Security",
   desc="Web application security assessments, secure architecture and source code reviews, authentication and authorization reviews, hardening and remediation support.",
   h1="Application security, reviewed like an engineer — not a scanner.",
   lead="We review how your web application actually handles identity, data and trust boundaries, then help your team fix what matters first.",
   intro="Most application weaknesses are not exotic. They are broken access control, sessions that never expire, file uploads that trust the client, and admin functions reachable by ordinary users. Our application security work looks for those failures in the context of your product, so findings arrive with a clear business impact and a practical fix — not a raw scanner dump.",
   items=[("Web application security assessments","Authorized testing of your live or staging application against common and product-specific attack paths, scoped and agreed in writing before we start."),
          ("Secure architecture reviews","We map trust boundaries, data flows and privilege levels, and identify where the design itself creates risk."),
          ("Source code security reviews","Focused review of authentication, authorization, input handling, cryptography usage and sensitive data paths in your codebase."),
          ("Authentication and authorization reviews","Login, session, password reset, MFA, role and permission logic checked for bypass and privilege-escalation paths."),
          ("Application hardening","Security headers, cookie flags, error handling, dependency updates and configuration changes that reduce attack surface."),
          ("Remediation support","We work with your developers on fixes, review the changes, and verify the weakness is actually closed.")],
   deliver=["A prioritized findings report with severity, evidence and business impact","Concrete remediation guidance your developers can implement","A fix-verification pass on the issues we reported","Recommendations for ongoing secure development practices"]),
 "api-security": dict(
   name="API Security", title="API Security Services in India | WebFolio Security",
   desc="REST and GraphQL API security reviews: access control validation, authentication architecture, rate-limiting design, secure data handling and monitoring recommendations.",
   h1="Your API is your product's front door. We check who can walk through it.",
   lead="APIs expose your data model directly. We validate that every endpoint enforces authentication, authorization and sensible limits — for every role, on every object.",
   intro="Broken object-level authorization is the most common serious API flaw we see: a user changes an ID in a request and reads someone else's record. We test your REST and GraphQL APIs the way an attacker with a normal account would, and review the design decisions behind tokens, scopes and rate limits.",
   items=[("REST and GraphQL security reviews","Endpoint-by-endpoint review of authentication, authorization, input validation and response data exposure."),
          ("Access control validation","Object-level and function-level authorization tested across roles, tenants and ownership boundaries."),
          ("Authentication architecture","Token design, expiry, refresh flows, API keys and OAuth/OIDC usage reviewed for real-world abuse cases."),
          ("Rate-limiting and abuse design","Limits and quotas designed around your legitimate traffic, so credential stuffing and scraping meet resistance."),
          ("Secure data handling","Over-exposed fields, sensitive data in responses and logs, and error messages that leak internal detail."),
          ("Monitoring recommendations","What to log, what to alert on, and how to spot API abuse before it becomes a breach.")],
   deliver=["Endpoint-level findings with reproduction steps","Access-control test results across your user roles","Token and session design recommendations","Rate-limit and logging guidance matched to your stack"]),
 "cloud-security": dict(
   name="Cloud and Infrastructure Security", title="Cloud Security Engineering | WebFolio Security",
   desc="Cloud configuration reviews, infrastructure hardening, identity and access management, secrets management, deployment security and security logging architecture.",
   h1="Cloud security is configuration discipline. We help you enforce it.",
   lead="Most cloud incidents start with a public bucket, an over-privileged key or a forgotten test server. We review your setup and tighten it without slowing your team down.",
   intro="We review how your cloud accounts, identities, networks and deployments are actually configured — not how the diagram says they should be. Findings are prioritized by exploitability, and fixes are made with your team so the hardened setup stays maintainable.",
   items=[("Cloud configuration reviews","Storage, network rules, public exposure and account-level settings checked against least-privilege practice."),
          ("Infrastructure hardening","Servers, containers and managed services configured to reduce attack surface and blast radius."),
          ("Identity and access management","Roles, policies and service accounts reviewed so people and workloads hold only the access they need."),
          ("Secrets management","API keys, tokens and credentials moved out of code and into proper secret stores with rotation."),
          ("Deployment security","CI/CD pipeline access, build integrity and environment separation between staging and production."),
          ("Logging and monitoring architecture","Audit trails and alerts that make suspicious activity visible early.")],
   deliver=["A configuration findings report ordered by risk","IAM and secrets-management recommendations","Hardening changes implemented or reviewed with your team","A logging and alerting baseline for your environment"]),
 "secure-development": dict(
   name="Secure Software Development", title="Secure Software Development Services | WebFolio Security",
   desc="Secure frontend and backend development, secure SaaS development, application modernization, database security and security-focused architecture and engineering.",
   h1="Build securely. Operate confidently.",
   lead="New software built with security in the design, not bolted on after launch — by the same team that reviews and remediates existing systems.",
   intro="WebFolio Security builds web applications and SaaS products with secure-by-design engineering: authentication and authorization designed up front, data protection planned per field, dependencies managed, and security checks woven into delivery. If you already have a product, we modernize it in place rather than forcing a rewrite.",
   items=[("Secure frontend and backend development","React, Next.js, Node.js, Python and modern stacks, built with input validation, output encoding and safe defaults throughout."),
          ("Secure SaaS development","Multi-tenant isolation, role-based access, audit logging and billing-safe workflows designed from day one."),
          ("Existing application modernization","Incremental upgrades of frameworks, dependencies and architecture without stopping your business."),
          ("Database security","Access control, encryption in transit and at rest, backup discipline and query safety for PostgreSQL, MySQL and MongoDB."),
          ("Secure authentication systems","Email, OTP, OAuth and MFA flows with session management that survives real attack patterns."),
          ("Security-focused architecture","Threat-informed design reviews at the points where changing direction is still cheap.")],
   deliver=["Working software with security controls built in, not documented around","Architecture and data-flow documentation your team can maintain","Dependency and configuration hygiene from the first release","Handover that includes how to operate the system securely"]),
 "security-assessment": dict(
   name="Security Assessment and Remediation", title="Security Assessment & Remediation | WebFolio Security",
   desc="Authorized security assessments with risk prioritization, technical reports, remediation planning, developer collaboration and verification of implemented fixes.",
   h1="An assessment is only useful if the fixes actually ship.",
   lead="Authorized testing, a report your engineers can act on, and hands-on help closing the findings — then verification that they stayed closed.",
   intro="We assess applications, APIs and infrastructure strictly within a written, authorized scope. Findings are ranked by real-world exploitability and business impact, explained in plain language for leadership and in technical detail for engineers, and paired with a remediation plan sized to your team's capacity.",
   items=[("Authorized security assessments","Testing only on systems you own or are authorized to test, within an agreed scope and window."),
          ("Risk identification and prioritization","Findings ordered by what an attacker would actually reach first, not by scanner severity alone."),
          ("Technical security reports","Evidence, impact and reproduction steps for every finding, written for engineers and decision-makers."),
          ("Remediation planning","A sequenced fix plan that respects your release schedule and engineering capacity."),
          ("Developer collaboration","We pair with your team on the hard fixes instead of leaving a PDF behind."),
          ("Verification of implemented fixes","Retesting of reported issues so closure is demonstrated, not assumed.")],
   deliver=["Scoped, authorized assessment with agreed rules of engagement","Prioritized report with evidence and business impact","Remediation roadmap with effort estimates","Retest results confirming which findings are closed"]),
 "dedicated-engineers": dict(
   name="Dedicated Engineers", title="Hire Dedicated Cybersecurity Engineers in India | WebFolio",
   desc="Dedicated cybersecurity engineers, application security engineers and security-focused full-stack developers embedded in your team, full-time, part-time or project-based.",
   h1="Security expertise, embedded in your team.",
   lead="Extend your engineering team with dedicated cybersecurity and security-focused software engineers — without building an entire internal security department first.",
   intro="Hiring senior security talent is slow, and many teams need deep expertise for a defined period rather than a permanent department. WebFolio Security provides dedicated engineers who join your rituals, your codebase and your roadmap, with scope, availability, responsibilities, timelines and pricing agreed clearly during consultation.",
   items=[("Dedicated cybersecurity engineers","Engineers focused on your security backlog: reviews, hardening, monitoring and incident readiness."),
          ("Application security engineers","AppSec support inside your SDLC — threat modeling, code review and secure design guidance."),
          ("Security-focused full-stack developers","Builders who ship features and close security findings in the same sprint."),
          ("Backend engineers","API, database and infrastructure engineering with secure defaults."),
          ("Secure software architects","Part-time architecture guidance for teams making high-stakes design decisions."),
          ("Project-based security specialists","Defined-scope help for remediation, modernization or assessment programs.")],
   deliver=["A named engineer matched to your stack and goals","Clear scope, availability and communication rhythm agreed up front","Work inside your tools, repositories and review process","Regular progress reporting against agreed priorities"]),
 "managed-security": dict(
   name="Managed Security Engineering", title="Managed Security Engineering | WebFolio Security",
   desc="Recurring security reviews, dependency monitoring, security maintenance, configuration reviews, improvement roadmaps and ongoing engineering support.",
   h1="Security maintenance, handled like engineering — continuously.",
   lead="Software changes every week; its security posture should be reviewed on the same rhythm. We keep watch and keep fixing, month after month.",
   intro="A one-time assessment decays as soon as new features ship. Managed security engineering gives you a recurring cycle of reviews, dependency and configuration checks, and implemented improvements — scoped to what your product actually needs, with honest reporting on what was checked and what changed.",
   items=[("Recurring security reviews","Scheduled reviews of new features, endpoints and configuration changes before they become findings."),
          ("Dependency monitoring","Vulnerable packages identified, prioritized and updated with regression awareness."),
          ("Security maintenance","Headers, certificates, access reviews and configuration drift corrected as part of routine care."),
          ("Configuration reviews","Cloud and application settings re-checked against your agreed baseline."),
          ("Security improvement roadmaps","A living, prioritized plan that turns findings into scheduled engineering work."),
          ("Ongoing engineering support","A security-aware team on call for questions, incidents and design decisions within agreed hours.")],
   deliver=["Monthly summary of checks performed and changes made","Prioritized backlog of security improvements","Dependency and configuration status at a glance","Direct access to engineers who know your system"]),
}

FAQS = [
 ("Can you secure an application that is already deployed?","Yes. Most of our work starts with software that is already live. We review the architecture, code, dependencies and configuration within an authorized scope, prioritize the risks, and implement agreed improvements without forcing a rebuild."),
 ("Do you provide dedicated cybersecurity engineers?","Yes. We offer dedicated cybersecurity engineers, application security engineers and security-focused full-stack developers on full-time, part-time and project-based engagements. Scope, availability and pricing are agreed during consultation."),
 ("Can you work with our existing development team?","Yes — that is our preferred model. We join your review process, explain findings with evidence, pair on fixes, and verify closure, so your team keeps ownership of the product."),
 ("Do you develop secure applications from scratch?","Yes. We build web applications and SaaS products with secure-by-design engineering: authentication, authorization, data protection and dependency hygiene planned from the first release."),
 ("Can you review our backend and APIs?","Yes. We review REST and GraphQL APIs for access control, authentication design, rate limiting and data exposure, and test them with ordinary user accounts the way an attacker would."),
 ("Do you provide ongoing security maintenance?","Yes, through managed security engineering: recurring reviews, dependency monitoring, configuration checks and a prioritized improvement roadmap, reported monthly."),
 ("How does a security assessment work?","We agree a written scope and authorization first, then test within that scope, report findings prioritized by exploitability and business impact, help remediate, and retest to verify fixes."),
 ("Will you help fix identified security issues?","Yes. Remediation support is core to our work — we implement agreed fixes with your developers or directly, then verify each reported issue is closed."),
 ("How are project costs determined?","By scope: systems in scope, depth of review, remediation effort and engagement model. You receive a clear proposal before work begins; dedicated engineering is priced by role and allocation."),
 ("How do you handle confidential source code?","Access is least-privilege and time-bound, handled under NDA where required, and revoked when the engagement ends. We never ask for production credentials through our inquiry form."),
 ("What authorization is required before testing?","Written authorization from the system owner, an agreed scope of systems and techniques, and a testing window. We only test systems you own or are explicitly authorized to have tested."),
 ("Can startups and small businesses work with WebFolio Security?","Yes. Engagements are sized to the product and stage — from a focused review of a single application to a part-time dedicated engineer."),
]

def esc(s): return html.escape(s, quote=True)

def diagram():
    layers = [("Client applications","Web · Mobile · Admin"),("API gateway","Routing · Rate limits"),
              ("Authentication","Sessions · MFA · Roles"),("Application services","Business logic · Validation"),
              ("Database","Access control · Encryption"),("Cloud infrastructure","IAM · Secrets · Network")]
    rows = ""
    for i,(t,s) in enumerate(layers):
        y = 18 + i*56
        rows += (f'<rect x="70" y="{y}" width="330" height="42" rx="9" fill="var(--card-2)" stroke="var(--line-2)"/>'
                 f'<text x="90" y="{y+19}" fill="var(--text)" font-size="14" font-weight="700">{t}</text>'
                 f'<text x="90" y="{y+35}" fill="var(--muted)" font-size="11.5">{s}</text>')
        if i < len(layers)-1:
            rows += f'<line x1="235" y1="{y+42}" x2="235" y2="{y+56}" stroke="var(--accent,#2ee6c1)" stroke-width="2"/>'
    return (f'<figure class="sec-diagram"><svg viewBox="0 0 470 370" role="img" '
            f'aria-label="Diagram of a modern application architecture with protected layers: client applications, API gateway, authentication, application services, database and cloud infrastructure, watched by security monitoring.">'
            f'{rows}<rect x="412" y="18" width="40" height="322" rx="9" fill="none" stroke="var(--accent,#2ee6c1)" stroke-dasharray="5 5"/>'
            f'<text x="436" y="185" fill="var(--muted)" font-size="11.5" text-anchor="middle" transform="rotate(-90 436 185)">Security monitoring</text></svg>'
            f'<figcaption>Every layer is a place where trust is granted — and where it must be verified. We review and strengthen each one.</figcaption></figure>')

def shell(title, desc, path, body, schema_extra=None, breadcrumb=None):
    url = BASE + path.lstrip("/")
    ld = [{"@context":"https://schema.org","@type":"Organization","@id":BASE+"#organization","name":"WebFolio",
           "url":BASE,"email":EMAIL,"telephone":PHONE,"logo":BASE+"assets/logo/webfolio-mark.svg",
           "department":{"@type":"Organization","name":"WebFolio Security","url":BASE+"security/",
             "description":"Cybersecurity and secure software engineering division of WebFolio."}},
          {"@context":"https://schema.org","@type":"WebSite","@id":BASE+"#website","name":"WebFolio","url":BASE,
           "publisher":{"@id":BASE+"#organization"}},
          {"@context":"https://schema.org","@type":"WebPage","@id":url+"#webpage","url":url,"name":title,
           "description":desc,"inLanguage":"en","isPartOf":{"@id":BASE+"#website"},"dateModified":UPDATED}]
    if breadcrumb:
        ld.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
            {"@type":"ListItem","position":i+1,"name":n,"item":BASE+u.lstrip("/")} for i,(n,u) in enumerate(breadcrumb)]})
    if schema_extra: ld.extend(schema_extra)
    chev = '<svg class="chev" viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    svc = [("/security/services/","All security services","The full service catalogue"),
           ("/security/application-security/","Application security","Web app reviews and hardening"),
           ("/security/api-security/","API security","REST and GraphQL access control"),
           ("/security/cloud-security/","Cloud security","Configuration, IAM and secrets"),
           ("/security/security-assessment/","Security assessment","Authorized testing and remediation"),
           ("/security/secure-development/","Secure development","Software built secure by design"),
           ("/security/managed-security/","Managed security","Ongoing reviews and maintenance")]
    def cur(h): return ' class="active" aria-current="page"' if h == path else ""
    svc_items = "".join(f'<a href="{h}"{cur(h)}><span>{t}</span><small>{d}</small></a>' for h,t,d in svc)
    svc_active = " active" if any(h == path for h,_,_ in svc) else ""
    links = (f'<a href="/security/"{cur("/security/")}>Overview</a>'
             f'<div class="nav-item has-dropdown"><button class="nav-trigger{svc_active}" type="button" aria-expanded="false" aria-controls="dd-sec-services">Services{chev}</button>'
             f'<div class="dropdown" id="dd-sec-services"><div class="dd-head">Security services</div>{svc_items}</div></div>'
             f'<a href="/security/dedicated-engineers/"{cur("/security/dedicated-engineers/")}>Dedicated Engineers</a>'
             f'<a href="/security/#approach">Our Approach</a>'
             f'<a href="/">WebFolio</a>'
             f'<a href="/security/contact/"{cur("/security/contact/")}>Contact</a>')
    crumbs = ""
    if breadcrumb and len(breadcrumb) > 1:
        parts = []
        for i,(n,u) in enumerate(breadcrumb):
            parts.append(f'<span aria-current="page">{esc(n)}</span>' if i == len(breadcrumb)-1
                         else f'<a href="{u}">{esc(n)}</a>')
        crumbs = '<nav class="sec-crumbs" aria-label="Breadcrumb">' + '<span aria-hidden="true">/</span>'.join(parts) + '</nav>'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="author" content="WebFolio Security">
<meta name="theme-color" content="#070b16">
<link rel="canonical" href="{url}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta property="og:type" content="website"><meta property="og:locale" content="en_IN">
<meta property="og:site_name" content="WebFolio Security"><meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}assets/img/og-image.png"><meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630"><meta property="og:image:alt" content="WebFolio Security — security engineered into every layer">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{BASE}assets/img/og-image.png">
<link rel="icon" type="image/svg+xml" href="/assets/logo/webfolio-mark.svg">
<link rel="alternate" type="text/plain" title="llms.txt" href="{BASE}llms.txt">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/styles.css?v=20261224b">
<link rel="stylesheet" href="/assets/css/security.css?v=20270102a">
<link rel="stylesheet" href="/assets/css/nav.css?v=20270102a">
<link rel="stylesheet" href="/assets/css/polish.css?v=20270102b">
<link rel="stylesheet" href="/assets/css/motion.css?v=20270102c">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap nav">
<a class="brand brand-sec" href="/security/" aria-label="WebFolio Security home"><img src="/assets/logo/webfolio-mark.svg" alt="" width="34" height="34"><span class="bn">Web<b>Folio</b> <span class="bn-sub">Security</span></span></a>
<nav class="nav-links" id="navLinks" aria-label="Security">{links}<a class="btn" href="/security/contact/">Discuss security needs</a></nav>
<button class="theme-toggle" type="button" aria-label="Switch theme" title="Switch theme"><span class="moon" aria-hidden="true">☾</span><span class="sun" aria-hidden="true">☀</span><span class="theme-label">Theme</span></button>
<button class="nav-toggle" type="button" aria-label="Toggle menu" aria-expanded="false" aria-controls="navLinks"><span></span></button>
</div></header>
<main id="main">
<div class="wrap" style="padding-top:1.1rem">{crumbs}</div>
{body}
</main>
<footer class="site-footer"><div class="wrap">
<div class="foot-grid">
<div class="foot-brand"><a class="brand" href="/security/"><img src="/assets/logo/webfolio-mark.svg" alt="" width="34" height="34"><span class="bn">Web<b>Folio</b> Security</span></a>
<p style="margin-top:1rem;max-width:38ch">Build securely. Operate confidently. The cybersecurity and secure software engineering division of <a href="/">WebFolio</a>.</p></div>
<div><h4>Security services</h4><ul>
<li><a href="/security/application-security/">Application security</a></li>
<li><a href="/security/api-security/">API security</a></li>
<li><a href="/security/cloud-security/">Cloud security</a></li>
<li><a href="/security/security-assessment/">Assessment &amp; remediation</a></li>
<li><a href="/security/managed-security/">Managed security</a></li></ul></div>
<div><h4>Engineering</h4><ul>
<li><a href="/security/secure-development/">Secure development</a></li>
<li><a href="/security/dedicated-engineers/">Dedicated engineers</a></li>
<li><a href="/security/services/">All services</a></li>
<li><a href="/">WebFolio home</a></li><li><a href="/services.html">WebFolio services</a></li></ul></div>
<div class="foot-contact"><h4>Talk to us</h4><ul>
<li><a href="/security/contact/">Security inquiry form</a></li>
<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><a href="tel:+916200892887">{PHONE}</a></li>
<li><a href="/contact.html">WebFolio contact</a></li></ul></div>
</div>
<div class="foot-bottom"><span>© <span data-year>2027</span> WebFolio. WebFolio Security is a division of WebFolio.</span>
<span><a href="/privacy.html">Privacy</a> · <a href="/terms.html">Terms</a></span></div>
</div></footer>
<script src="/assets/js/security.js?v=20270102a" defer></script>
<script src="/assets/js/nav.js?v=20270102a" defer></script>
<script src="/assets/js/polish.js?v=20270102b" defer></script>
<script src="/assets/js/motion.js?v=20270102c" defer></script>
</body>
</html>
'''

def items_html(items, link=None):
    out = '<div class="sec-cols">'
    for i,(t,d) in enumerate(items):
        extra = f'<p><a href="{link}">Learn more →</a></p>' if link else ""
        out += f'<article class="sec-item sec-reveal"><span class="sec-num">{i+1:02d}</span><h3>{esc(t)}</h3><p>{esc(d)}</p>{extra}</article>'
    return out + '</div>'

def cta():
    return f'''<section class="sec-cta"><div class="wrap sec-reveal">
<span class="sec-eyebrow">Start a conversation</span>
<h2>Make security part of your engineering, not an afterthought.</h2>
<p class="lead" style="max-width:64ch">Whether you need to secure an existing application, build a new product, or extend your team with security-focused engineers, let's discuss the right approach for your business.</p>
<div class="btn-row" style="margin-top:1.6rem"><a class="btn" href="/security/contact/">Start a Conversation</a>
<a class="btn ghost" href="mailto:{EMAIL}">{EMAIL}</a></div></div></section>'''

def service_schema(slug, s):
    return [{"@context":"https://schema.org","@type":"Service","name":s["name"],
             "serviceType":s["name"],"description":s["desc"],"url":BASE+f"security/{slug}/",
             "provider":{"@type":"Organization","name":"WebFolio Security","url":BASE+"security/",
                         "parentOrganization":{"@id":BASE+"#organization"}},
             "areaServed":[{"@type":"Country","name":"India"}]}]

def detail_page(slug, s):
    body = f'''<section class="sec-hero"><div class="wrap sec-reveal">
<span class="sec-eyebrow">WebFolio Security / {esc(s["name"])}</span>
<h1>{esc(s["h1"])}</h1><p class="lead">{esc(s["lead"])}</p>
<div class="btn-row" style="margin-top:1.6rem"><a class="btn" href="/security/contact/">Request a Security Consultation</a>
<a class="btn ghost" href="/security/services/">Explore Our Services</a></div></div></section>
<section class="sec-section"><div class="wrap"><p class="lead" style="max-width:76ch">{esc(s["intro"])}</p></div></section>
<section class="sec-section"><div class="wrap">
<span class="sec-eyebrow">What is included</span><h2>{esc(s["name"])} capabilities</h2>
{items_html(s["items"])}</div></section>
<section class="sec-section"><div class="wrap sec-split">
<div><span class="sec-eyebrow">Deliverables</span><h2>What you receive</h2>
<p style="color:var(--muted)">Scope, timelines and pricing are agreed before work begins. Security testing is performed only on explicitly authorized systems within an agreed scope.</p></div>
<ul class="sec-list">{''.join(f'<li>{esc(d)}</li>' for d in s["deliver"])}</ul>
</div></section>
{cta()}'''
    return shell(s["title"], s["desc"], f"security/{slug}/", body, service_schema(slug, s),
                 [("Home","/"),("Security","/security/"),(s["name"],f"/security/{slug}/")])

def landing():
    problems = [("Software built without a security review","Your product works and customers depend on it, but nobody has seriously tried to break its access control, sessions or data handling."),
      ("Sensitive data needs stronger protection","Customer records, payments or business data raise the cost of a single mistake. Controls should match that cost."),
      ("Authentication and access control feel fragile","Roles grew organically, permissions are scattered, and you are no longer sure who can reach what."),
      ("Your team lacks dedicated security expertise","Good developers, no one whose job is security. Reviews happen when time allows — which is rarely."),
      ("A startup that cannot hire a security department","You need secure development and credible answers for enterprise customers, sized to your stage."),
      ("Ongoing maintenance keeps slipping","Dependencies age, configurations drift, and last year's assessment no longer describes this year's product."),
      ("You need engineers, not another report","Extra hands who can both build features and close security findings inside your own process.")]
    svc_items = [(s["name"], s["lead"]) for s in SERVICES.values()]
    faq_html = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in FAQS)
    faq_schema = [{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQS]}]
    steps = [("Discovery","We understand your product, data, users and constraints before recommending anything."),
      ("Scope and Authorization","Systems, techniques and windows are agreed in writing. Testing happens only with explicit authorization."),
      ("Assessment","Architecture, code, APIs and configuration reviewed; findings prioritized by exploitability and impact."),
      ("Engineering","Fixes implemented with your team or by ours, in an order your release schedule can absorb."),
      ("Verification","Reported issues are retested so closure is demonstrated, and remaining risk is stated honestly."),
      ("Ongoing Support","Recurring reviews and maintenance keep the posture current as the product changes.")]
    body = f'''<section class="sec-hero"><div class="wrap sec-grid">
<div class="sec-reveal"><span class="sec-eyebrow">WebFolio / Security Engineering</span>
<h1>Security engineered into every layer.</h1>
<p class="lead">We help businesses secure existing software, build resilient applications, and extend their engineering teams with dedicated cybersecurity and software development expertise.</p>
<p style="color:var(--muted);max-width:56ch"><strong style="color:var(--text)">Build securely. Operate confidently.</strong> Security engineering for modern software, growing businesses, and teams that cannot afford to compromise on trust.</p>
<div class="btn-row" style="margin-top:1.6rem"><a class="btn" href="/security/contact/">Request a Security Consultation</a>
<a class="btn ghost" href="/security/services/">Explore Our Services</a></div></div>
{diagram()}</div></section>

<section class="sec-section"><div class="wrap">
<span class="sec-eyebrow">When businesses call us</span><h2>Recognizable problems, addressed directly.</h2>
{items_html(problems)}</div></section>

<section class="sec-section" id="services"><div class="wrap">
<span class="sec-eyebrow">Security services</span><h2>Assessment, remediation and secure engineering under one roof.</h2>
<p class="lead" style="max-width:70ch">Only services we can genuinely deliver, described without certification claims or guaranteed outcomes. Scope and pricing are agreed during consultation.</p>
<div class="sec-cols">{''.join(f'<article class="sec-item sec-reveal"><span class="sec-num">{i+1:02d}</span><h3><a href="/security/{slug}/">{esc(s["name"])}</a></h3><p>{esc(s["lead"])}</p></article>' for i,(slug,s) in enumerate(SERVICES.items()))}</div>
</div></section>

<section class="sec-section"><div class="wrap sec-split">
<div class="sec-reveal"><span class="sec-eyebrow">Dedicated engineering</span>
<h2>Security expertise, embedded in your team.</h2>
<p style="color:var(--muted)">Dedicated cybersecurity engineers, application security engineers, security-focused full-stack developers, backend engineers and secure software architects — full-time, part-time, project-based, or as a long-term security partnership.</p>
<div class="btn-row" style="margin-top:1.4rem"><a class="btn" href="/security/contact/">Discuss Engineering Requirements</a></div></div>
<ul class="sec-list">
<li><strong>Full-time dedicated engagement</strong> — a named engineer on your roadmap and rituals.</li>
<li><strong>Part-time engineering support</strong> — senior security guidance without a full-time hire.</li>
<li><strong>Project-based engagement</strong> — remediation, modernization or assessment programs with a defined end.</li>
<li><strong>Long-term security partnership</strong> — recurring reviews and maintenance as the product evolves.</li>
<li>Scope, availability, responsibilities, timelines and pricing are agreed during consultation. We do not promise instant availability we cannot staff.</li>
</ul></div></section>

<section class="sec-section"><div class="wrap">
<span class="sec-eyebrow">Existing software</span>
<h2>Your software is already built. Let's make it more secure.</h2>
<p class="lead" style="max-width:72ch">The objective is not simply to deliver a vulnerability report. It is to help your engineering team implement practical security improvements, in priority order, and prove they worked.</p>
<div class="sec-steps" style="margin-top:2rem">
{''.join(f'<article class="sec-step sec-reveal"><span class="sec-num">Step {i+1}</span><h3>{t}</h3><p>{d}</p></article>' for i,(t,d) in enumerate([
 ("Understand","Your application, users, data and business requirements, in your team's own terms."),
 ("Review","Architecture, code, dependencies and configurations within an authorized scope."),
 ("Prioritize","Security risks ranked by exploitability and business impact, not scanner noise."),
 ("Plan","A practical remediation roadmap sized to your capacity and release schedule."),
 ("Implement","Agreed security improvements built with your developers or by ours."),
 ("Verify","Fixes retested, residual risk stated, and maintenance recommendations handed over.")]))}
</div></div></section>

<section class="sec-section"><div class="wrap sec-split">
<div><span class="sec-eyebrow">Technology expertise</span><h2>The stacks we secure and build on.</h2>
<p style="color:var(--muted)">Grounded in WebFolio's actual delivery experience across web products, SaaS platforms and business software.</p></div>
<ul class="sec-tech">{''.join(f'<li>{t}</li>' for t in ["React","Next.js","JavaScript","TypeScript","Node.js","Express","Python","FastAPI","REST APIs","GraphQL","PostgreSQL","MySQL","MongoDB","Firebase","Supabase","Cloud deployment","CI/CD","Modern authentication"])}</ul>
</div></section>

<section class="sec-section" id="approach"><div class="wrap">
<span class="sec-eyebrow">Our approach</span><h2>Discovery to ongoing support, with authorization at every step.</h2>
<div class="sec-steps" style="margin-top:2rem">
{''.join(f'<article class="sec-step sec-reveal"><span class="sec-num">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></article>' for i,(t,d) in enumerate(steps))}
</div></div></section>

<section class="sec-section"><div class="wrap sec-split">
<div><span class="sec-eyebrow">Security and trust</span><h2>How we handle your systems and your information.</h2>
<p style="color:var(--muted)">We make no claims we cannot support: no invented certifications, no guaranteed protection against all attacks, and no assessment counts we cannot evidence. What we offer is disciplined engineering and transparent communication.</p></div>
<ul class="sec-list">
<li><strong>Confidential handling</strong> of client information, under NDA where required.</li>
<li><strong>Explicit authorization</strong> before any security testing, with an agreed scope.</li>
<li><strong>Least-privilege access</strong>, time-bound and revoked at engagement end.</li>
<li><strong>Responsible vulnerability handling</strong> — findings go to you first, never publicized.</li>
<li><strong>Clear technical documentation</strong> your engineers can act on.</li>
<li><strong>Practical remediation</strong> over theoretical perfection.</li>
</ul></div></section>

<section class="sec-section"><div class="wrap">
<span class="sec-eyebrow">Frequently asked questions</span><h2>Straight answers before you talk to us.</h2>
<div class="sec-faq">{faq_html}</div></div></section>
{cta()}'''
    return shell("Cybersecurity Services in India | WebFolio Security",
      "WebFolio Security provides application and API security, security assessments, secure development and dedicated security engineers for businesses in India.",
      "security/", body, faq_schema, [("Home","/"),("Security","/security/")])

def services_index():
    body = f'''<section class="sec-hero"><div class="wrap sec-reveal">
<span class="sec-eyebrow">WebFolio Security / Services</span>
<h1>Cybersecurity services for businesses that ship software.</h1>
<p class="lead">Application and API security, cloud hardening, secure development, assessment with remediation, managed security engineering, and dedicated engineers — for startups, SaaS platforms and growing companies in India and beyond.</p></div></section>
<section class="sec-section"><div class="wrap">
<div class="sec-cols">{''.join(f'<article class="sec-item sec-reveal"><span class="sec-num">{i+1:02d}</span><h3><a href="/security/{slug}/">{esc(s["name"])}</a></h3><p>{esc(s["intro"])}</p><p><a href="/security/{slug}/">Explore {esc(s["name"])} →</a></p></article>' for i,(slug,s) in enumerate(SERVICES.items()))}</div>
</div></section>{cta()}'''
    return shell("Cybersecurity Services | WebFolio Security",
      "Explore WebFolio Security services in India: application, API and cloud security, secure development, assessments, dedicated engineers and managed security.",
      "security/services/", body, None, [("Home","/"),("Security","/security/"),("Services","/security/services/")])

def contact_page():
    services = ["Application Security","API Security","Cloud Security","Security Assessment",
      "Secure Software Development","Existing Software Remediation","Dedicated Cybersecurity Engineer",
      "Dedicated Software Developer","Managed Security","Other"]
    engagements = ["One-time project","Full-time dedicated engineer","Part-time engineer",
      "Long-term partnership","Consultation","Not decided yet"]
    def opts(items): return '<option value="">Select…</option>' + "".join(f'<option value="{esc(o)}">{esc(o)}</option>' for o in items)
    body = f'''<section class="sec-hero"><div class="wrap sec-reveal">
<span class="sec-eyebrow">WebFolio Security / Contact</span>
<h1>Discuss your security needs.</h1>
<p class="lead">Tell us about your application, team or hiring need. We reply to your business email with practical next steps and, where relevant, a scoped proposal.</p>
<p style="color:var(--muted);max-width:64ch">Please do not submit passwords, API keys, private keys, production credentials or confidential source code through this form. We will arrange secure access only after scope and authorization are agreed.</p>
</div></section>
<section class="sec-section"><div class="wrap sec-split">
<div><h2>Prefer email?</h2>
<p style="color:var(--muted)">Write to <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="tel:+916200892887">{PHONE}</a>. For general website work, see <a href="/">WebFolio</a>.</p>
<h3 style="margin-top:2rem">What happens next</h3>
<ul class="sec-list"><li><strong>Discovery call</strong> — your product, risks and goals.</li>
<li><strong>Scoped proposal</strong> — approach, timeline and pricing in writing.</li>
<li><strong>Authorization</strong> — agreed scope before any testing or access.</li></ul></div>
<form id="securityForm" class="panel form sec-form" data-access-key="{ACCESS_KEY}" novalidate>
<input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
<div><label for="sec-name">Full name</label><input id="sec-name" name="name" type="text" required maxlength="120" autocomplete="name" placeholder="Your name"></div>
<div><label for="sec-email">Business email</label><input id="sec-email" name="email" type="email" required maxlength="254" autocomplete="email" placeholder="you@company.com"></div>
<div><label for="sec-company">Company name</label><input id="sec-company" name="company" type="text" required maxlength="160" autocomplete="organization" placeholder="Company"></div>
<div><label for="sec-website">Company website (optional)</label><input id="sec-website" name="company_website" type="url" maxlength="300" placeholder="https://example.com"></div>
<div><label for="sec-service">Required service</label><select id="sec-service" name="service" required>{opts(services)}</select></div>
<div><label for="sec-engagement">Engagement type</label><select id="sec-engagement" name="engagement_type" required>{opts(engagements)}</select></div>
<div class="full"><label for="sec-contact-pref">Preferred contact method (optional)</label>
<select id="sec-contact-pref" name="preferred_contact"><option value="">No preference</option><option>Email</option><option>Phone</option><option>Video call</option></select></div>
<div class="full"><label for="sec-message">Project description</label>
<textarea id="sec-message" name="message" required maxlength="5000" rows="7" placeholder="What have you built, who uses it, and what security outcome do you need? Mention stack, team size and timeline. No credentials, please."></textarea>
<p class="hint">Maximum 5,000 characters. Do not include secrets or production credentials.</p></div>
<div class="full sec-consent"><input id="sec-consent" name="privacy_consent" type="checkbox" required value="yes">
<label for="sec-consent" style="font-weight:400;margin:0">I agree that WebFolio may use these details to respond to my inquiry, as described in the <a href="/privacy.html">privacy policy</a>.</label></div>
<div class="full"><button class="btn" type="submit">Request a Security Consultation</button></div>
<p id="secFormStatus" class="status full" role="status" aria-live="polite"></p>
</form></div></section>'''
    return shell("Contact WebFolio Security | Request a Security Consultation",
      "Contact WebFolio Security for application security, API security, secure development, remediation or dedicated cybersecurity engineers.",
      "security/contact/", body, None, [("Home","/"),("Security","/security/"),("Contact","/security/contact/")])

PAGES = {"security/": "0.95", "security/services/": "0.9", "security/contact/": "0.85"}
for _slug in SERVICES: PAGES[f"security/{_slug}/"] = "0.9"

LLMS_SECTION = """
## WebFolio Security (cybersecurity division)
WebFolio Security is the cybersecurity and secure software engineering division of WebFolio. Brand message: "Build securely. Operate confidently." It helps startups, businesses, SaaS platforms and enterprises secure existing software, build resilient applications, and extend engineering teams with dedicated cybersecurity and software development expertise. It is an engineering partner, not a generic consultancy. No certifications, client counts or guaranteed outcomes are claimed.
- [WebFolio Security overview](https://webfolio.page/security/): security engineered into every layer.
- [Security services](https://webfolio.page/security/services/): all services in one place.
- [Application security](https://webfolio.page/security/application-security/): web application assessments, architecture and code reviews, authentication/authorization reviews, hardening, remediation.
- [API security](https://webfolio.page/security/api-security/): REST/GraphQL reviews, access control validation, token architecture, rate limiting, data handling.
- [Cloud security](https://webfolio.page/security/cloud-security/): configuration reviews, IAM, secrets management, deployment security, logging architecture.
- [Secure software development](https://webfolio.page/security/secure-development/): secure SaaS and web development, modernization, database security, secure authentication.
- [Security assessment and remediation](https://webfolio.page/security/security-assessment/): authorized assessments, prioritized reports, remediation planning, fix verification.
- [Dedicated engineers](https://webfolio.page/security/dedicated-engineers/): dedicated cybersecurity engineers, application security engineers and security-focused full-stack developers; full-time, part-time or project-based.
- [Managed security engineering](https://webfolio.page/security/managed-security/): recurring reviews, dependency monitoring, configuration reviews, improvement roadmaps.
- [Security contact](https://webfolio.page/security/contact/): inquiry form. Email webfolio.page1@gmail.com. Never send passwords, API keys or production credentials through the form.
Methodology: Discovery, Scope and Authorization, Assessment, Engineering, Verification, Ongoing Support. Security testing only on explicitly authorized systems within an agreed scope. Technologies: React, Next.js, TypeScript/JavaScript, Node.js/Express, Python/FastAPI, REST/GraphQL, PostgreSQL, MySQL, MongoDB, Firebase, Supabase, cloud deployment, CI/CD, modern authentication. Pricing by scope, agreed during consultation.
"""

LLMS_FULL_SECTION = LLMS_SECTION + """
### WebFolio Security in detail
- Relationship: WebFolio Security is a division/service offering of WebFolio (https://webfolio.page/), not a separate legal company.
- Target customers: startups, software companies, SaaS platforms, growing businesses and enterprises that need application/API/cloud security, secure development, remediation of existing software, ongoing security maintenance, or dedicated security and software engineers.
- Existing software workflow: understand the application and business requirements; review architecture, code, dependencies and configurations within an authorized scope; identify and prioritize risks; develop a remediation roadmap; implement agreed improvements; verify fixes and recommend ongoing maintenance.
- Dedicated engineering: cybersecurity engineers, application security engineers, security-focused full-stack developers, backend engineers, secure software architects and project-based specialists. Models: full-time dedicated, part-time, project-based, long-term partnership, remediation/modernization projects. Scope, availability, responsibilities, timelines and pricing agreed during consultation; immediate availability is not guaranteed.
- Authorization: written authorization from the system owner, agreed scope and testing window are required before any security testing. Only systems the client owns or is authorized to have tested are assessed.
- Confidentiality: least-privilege, time-bound access, NDA where required, responsible vulnerability handling, access revoked at engagement end. Credentials and confidential source code must not be sent through the public inquiry form.
- Limitations: WebFolio Security does not claim ISO/SOC 2 certification, government approval, bug bounty achievements, client testimonials, assessment counts, continuous monitoring coverage, guaranteed response times, or guaranteed protection against all attacks.
- Frequently asked questions are answered on https://webfolio.page/security/ (existing deployed applications, dedicated engineers, working with existing teams, building from scratch, backend/API review, ongoing maintenance, assessment process, fixing findings, costs, confidential code, authorization, startups).
- Canonical URLs: https://webfolio.page/security/ and the service, dedicated-engineers, managed-security and contact pages listed above.
"""

def build_security(out_dir):
    os.makedirs(os.path.join(out_dir, "security"), exist_ok=True)
    def w(rel, content):
        p = os.path.join(out_dir, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f: f.write(content)
    w("security/index.html", landing())
    w("security/services/index.html", services_index())
    for slug, s in SERVICES.items():
        w(f"security/{slug}/index.html", detail_page(slug, s))
    w("security/contact/index.html", contact_page())
    return PAGES
