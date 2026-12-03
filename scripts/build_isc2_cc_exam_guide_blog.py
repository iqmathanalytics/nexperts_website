# -*- coding: utf-8 -*-
"""Generate ISC2 CC Exam Guide blog and wire nav/hub/sitemap/course links."""
from __future__ import annotations

import html as html_lib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from site_nav import NAV_ASSET_TAGS, render_site_nav, render_whatsapp_float  # noqa: E402

SITE = "https://www.nexpertsacademy.com"
SLUG = "isc2-cc-exam-guide"
OG_IMAGE = f"{SITE}/image/nexperts-logo.png"
CC_COURSE = "/courses/cc-certified-in-cybersecurity"


def esc(s: str) -> str:
    return html_lib.escape(s, quote=False)


def table_html(headers: list[str], rows: list[list[str]]) -> str:
    th = "".join(f'<th scope="col">{esc(h)}</th>' for h in headers)
    body = []
    for row in rows:
        tds = "".join(f"<td>{c if c.startswith('<') else esc(c)}</td>" for c in row)
        body.append(f"<tr>{tds}</tr>")
    return (
        '<div class="blog-table-wrap"><table class="blog-table">'
        f"<thead><tr>{th}</tr></thead><tbody>{''.join(body)}</tbody></table></div>"
    )


HEAD_STYLE = """<link rel="stylesheet" href="/css/blog.css">
<style>
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{--bg:#f8fbff;--ink:#0f1b2d;--ink2:#2a3f5f;--ink3:#4b6284;--ink4:#7e97b8;--blue:#1d4ed8;--line:#d7e6fb;--line2:#bfd5f2}
html{scroll-behavior:smooth;background:var(--bg)}
body{font-family:'Plus Jakarta Sans',sans-serif;background:var(--bg);color:var(--ink);line-height:1.65;font-size:15px;padding-top:62px}
.hero{padding:48px 40px 48px;text-align:center;background:linear-gradient(180deg,#eef6ff,#f8fbff);border-bottom:1px solid var(--line)}
.hero h1{font-family:'Fraunces',serif;font-weight:300;font-size:clamp(2rem,4vw,2.8rem);margin-bottom:12px}
.hero h1 em{font-style:italic;color:var(--blue)}
.hero p{color:var(--ink2);max-width:720px;margin:0 auto}
.card-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin-top:32px}
.card{display:block;padding:20px;background:#fff;border:1px solid var(--line);border-radius:12px;text-decoration:none;color:inherit;transition:transform .2s,box-shadow .2s}
.card:hover{transform:translateY(-3px);box-shadow:0 12px 32px rgba(29,78,216,.12)}
.card h3{font-size:.95rem;margin-bottom:8px;color:var(--ink)}
.card p{font-size:.82rem;color:var(--ink3);margin:0}
.card-link{display:inline-block;margin-top:12px;font-size:.78rem;font-weight:700;color:var(--blue)}
.blog-faq{margin-top:1.5rem}
.faq-item{margin-bottom:1.25rem;padding-bottom:1.25rem;border-bottom:1px solid var(--line)}
.faq-q{margin-bottom:.5rem;color:var(--ink)}
.tip{margin:1rem 0;padding:14px 16px;background:#eef6ff;border-left:3px solid var(--blue);border-radius:8px;font-size:.9rem;color:var(--ink2)}
footer{background:#0d1117;color:rgba(255,255,255,.5);text-align:center;padding:32px 24px;font-size:.75rem}
footer a{color:rgba(255,255,255,.65);text-decoration:none}
</style>
<link rel="stylesheet" href="/css/whatsapp-float.css">"""


def page_shell(
    *,
    meta_title: str,
    meta_desc: str,
    meta_keywords: str,
    hero_title_html: str,
    hero_crumb: str,
    hero_meta: str,
    body_html: str,
    toc_items: list[tuple[str, str]],
    cards_html: str,
) -> str:
    toc = "".join(f'<li><a href="#{sid}">{esc(label)}</a></li>' for sid, label in toc_items)
    nav = render_site_nav(variant="inner", current_path=f"/blog/{SLUG}")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- nexperts-ga4:v1 -->
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-V7NE6K78L4"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());

  gtag('config', 'G-V7NE6K78L4');
</script>
<!-- /nexperts-ga4:v1 -->

<!-- nexperts-gtm:v1 -->
<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
}})(window,document,'script','dataLayer','GTM-5PRVNR2');</script>
<!-- End Google Tag Manager -->
<!-- /nexperts-gtm:v1 -->



<title>{esc(meta_title)}</title>
<meta name="description" content="{html_lib.escape(meta_desc, quote=True)}">
<meta name="keywords" content="{html_lib.escape(meta_keywords, quote=True)}">
<link rel="canonical" href="{SITE}/blog/{SLUG}">
<meta property="og:title" content="{html_lib.escape(meta_title, quote=True)}">
<meta property="og:description" content="{html_lib.escape(meta_desc, quote=True)}">
<meta property="og:url" content="{SITE}/blog/{SLUG}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:site_name" content="Nexperts Academy">
<meta property="og:type" content="article">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html_lib.escape(meta_title, quote=True)}">
<meta name="twitter:description" content="{html_lib.escape(meta_desc, quote=True)}">
<meta name="twitter:image" content="{OG_IMAGE}">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700&family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,400;1,9..144,300;1,9..144,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/site-nav-mobile.css">
{NAV_ASSET_TAGS}
{HEAD_STYLE}
</head>
<body class="blog-page">
<!-- nexperts-gtm-noscript:v1 -->
<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-5PRVNR2"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
<!-- /nexperts-gtm-noscript:v1 -->



{nav}
<section class="hero">
  <p style="font-size:.72rem;color:var(--ink3);margin-bottom:14px"><a href="/" style="color:inherit;text-decoration:none">Home</a> / <a href="/blog" style="color:inherit;text-decoration:none">Blog</a> / {esc(hero_crumb)}</p>
  <h1>{hero_title_html}</h1>
  <p>{esc(hero_meta)}</p>
</section>
<section class="content legal-prose">
  <a class="blog-back" href="/blog">← Back to Blog</a>
<nav class="blog-toc" aria-label="Table of contents">
      <h2 class="blog-toc-title">Table of Contents</h2>
      <ol class="blog-toc-list">{toc}</ol>
    </nav>
{body_html}
    <div class="card-grid">
{cards_html}
    </div>
  <p style="margin-top:2rem"><a href="{CC_COURSE}" style="color:var(--blue);font-weight:700">Explore ISC2 CC Certification Training in Malaysia →</a></p>
  <p style="margin-top:.75rem"><a href="/contact-us#enquire" style="color:var(--blue);font-weight:700">Enquire about the next ISC2 CC training schedule →</a></p>
</section>
<footer>
  <p>© Nexperts Academy Sdn Bhd · <a href="/">Home</a> · <a href="/blog">Blog</a> · <a href="/privacy-policy">Privacy</a></p>
</footer>
<script src="/js/site-nav-mobile.js" defer></script>
{render_whatsapp_float()}
</body>
</html>
"""


def faq_block(items: list[tuple[str, str]]) -> str:
    parts = ['<div class="blog-faq">']
    for q, a in items:
        parts.append(
            f'<div class="faq-item"><h3 class="faq-q">{esc(q)}</h3>'
            f"<p>{a}</p></div>"
        )
    parts.append("</div>")
    return "\n".join(parts)


def build_page() -> None:
    meta_title = "ISC2 CC Exam Guide 2026: Domains, Eligibility & Study Plan"
    meta_desc = (
        "Prepare for the ISC2 CC exam with this guide to its five domains, exam format, "
        "eligibility and study plan. Learn how to prepare in Malaysia."
    )
    meta_keywords = (
        "ISC2 CC exam guide, ISC2 CC exam domains, ISC2 Certified in Cybersecurity, "
        "ISC2 CC exam syllabus, ISC2 CC prerequisites, ISC2 CC exam format, "
        "ISC2 CC study guide Malaysia, ISC2 CC certification preparation"
    )

    toc = [
        ("what-is-cc", "What Is ISC2 Certified in Cybersecurity?"),
        ("exam-overview", "ISC2 CC Exam Overview"),
        ("five-domains", "Five ISC2 CC Exam Domains"),
        ("domain-1", "Domain 1: Security Principles"),
        ("domain-2", "Domain 2: Security Governance"),
        ("domain-3", "Domain 3: IAM Concepts"),
        ("domain-4", "Domain 4: Networking and Cloud Security"),
        ("domain-5", "Domain 5: Security Operations"),
        ("prerequisites", "Exam Prerequisites"),
        ("study-plan", "Four-Week Study Plan"),
        ("prepare-effectively", "How to Prepare Effectively"),
        ("free-exam", "Is the ISC2 CC Exam Still Free?"),
        ("after-passing", "What Happens After Passing?"),
        ("faq", "Frequently Asked Questions"),
        ("training-malaysia", "CC Training in Malaysia"),
    ]

    parts: list[str] = []
    parts.append(
        "<p>Starting a career in cybersecurity can feel challenging when you are unfamiliar with "
        "security concepts, industry terminology and professional certifications. The "
        f'<a href="{CC_COURSE}">ISC2 Certified in Cybersecurity (CC)</a> certification provides an '
        "entry-level starting point for individuals who want to develop foundational cybersecurity knowledge.</p>"
    )
    parts.append(
        "<p>Before registering for the examination, it is important to understand the ISC2 CC exam domains, "
        "eligibility requirements, examination format and preparation process.</p>"
    )
    parts.append(
        "<p>This ISC2 CC exam guide explains what candidates need to know about the current 2026 examination "
        "outline, including the five domains, their weightings and a practical study plan. It also covers how "
        "beginners in Malaysia can prepare for the certification.</p>"
    )
    parts.append(
        "<p>Whether you are a student, graduate, career switcher or IT professional, understanding the "
        "examination structure can help you organise your preparation and identify areas that require "
        "additional attention.</p>"
    )

    parts.append('<h2 id="what-is-cc">What Is ISC2 Certified in Cybersecurity (CC)?</h2>')
    parts.append(
        "<p>ISC2 Certified in Cybersecurity (CC) is an entry-level cybersecurity certification offered by ISC2, "
        "an international organisation for cybersecurity professionals.</p>"
    )
    parts.append(
        "<p>The certification validates foundational knowledge of cybersecurity principles, governance, identity "
        "and access management, networking, cloud security and security operations.</p>"
    )
    parts.append(
        "<p>It is designed for individuals who want to enter the cybersecurity profession, including people who "
        "do not have previous cybersecurity work experience. Unlike advanced certifications that require "
        "professional experience, ISC2 CC is intended to provide a foundation for individuals beginning their "
        "cybersecurity journey.</p>"
    )

    parts.append('<h2 id="exam-overview">ISC2 CC Exam Overview</h2>')
    parts.append(
        "<p>Before starting your ISC2 CC certification preparation, understand the examination structure and "
        "requirements.</p>"
    )
    parts.append(
        table_html(
            ["Examination detail", "Information"],
            [
                ["Certification", "ISC2 Certified in Cybersecurity"],
                ["Exam name", "CC"],
                ["Certification level", "Entry-level"],
                ["Exam duration", "2 hours"],
                ["Number of examination items", "100–125"],
                ["Exam format", "Multiple-choice and advanced item types"],
                ["Examination method", "Computerized Adaptive Testing (CAT)"],
                ["Passing score", "700 out of 1,000 points"],
                ["Examination provider", "ISC2"],
                ["Test delivery", "Pearson VUE testing centre"],
                ["Available languages", "English, Chinese, Japanese, German and Spanish"],
            ],
        )
    )
    parts.append(
        "<p>The examination uses Computerized Adaptive Testing (CAT), which adjusts the assessment experience "
        "based on candidate responses. You may receive between 100 and 125 items within the two-hour examination "
        "period.</p>"
    )
    parts.append(
        "<p>The passing grade is 700 out of 1,000 points. This is a scaled score, so candidates should not treat "
        "it as a simple percentage of questions answered correctly. Always review the latest official ISC2 CC "
        "examination information before scheduling your exam.</p>"
    )

    parts.append('<h2 id="five-domains">What Are the Five ISC2 CC Exam Domains?</h2>')
    parts.append(
        "<p>The ISC2 CC examination is organised into five domains. The current examination outline became "
        "effective on 1 September 2026. Understanding the domain weightings helps candidates decide how to "
        "organise their study time.</p>"
    )
    parts.append(
        table_html(
            ["Domain", "Examination weighting"],
            [
                ["Domain 1: Security Principles", "24%"],
                ["Domain 2: Security Governance", "17.3%"],
                ["Domain 3: Identity and Access Management (IAM) Concepts", "20%"],
                ["Domain 4: Networking and Cloud Security Concepts", "21.3%"],
                ["Domain 5: Security Operations and Incident Response", "17.3%"],
                ["<strong>Total</strong>", "<strong>100%</strong>"],
            ],
        )
    )

    parts.append('<h2 id="domain-1">Domain 1: Security Principles – 24%</h2>')
    parts.append(
        "<p>Security Principles is the largest domain in the ISC2 CC exam syllabus. It introduces the fundamental "
        "concepts used to protect information and technology systems, including the CIA triad, authentication, "
        "authorization and accounting (AAA), risk management, cybersecurity governance and controls, and "
        "professional ethics.</p>"
    )
    parts.append(
        "<ul>"
        "<li><strong>Confidentiality, Integrity and Availability</strong> — how organisations protect information access, accuracy and uptime.</li>"
        "<li><strong>Authentication, Authorization and Accounting</strong> — verifying identity, granting permissions and recording activity.</li>"
        "<li><strong>Risk management</strong> — identifying, assessing and managing cybersecurity risks and selecting controls.</li>"
        "<li><strong>Governance and controls</strong> — policies, standards, procedures and technical, administrative and physical controls.</li>"
        "</ul>"
    )
    parts.append(
        '<p class="tip"><strong>Preparation tip:</strong> Focus on understanding how the CIA triad, AAA, risk '
        "management and security controls work in realistic organisational situations.</p>"
    )

    parts.append('<h2 id="domain-2">Domain 2: Security Governance – 17.3%</h2>')
    parts.append(
        "<p>Security Governance focuses on how organisations establish, maintain and evaluate their cybersecurity "
        "programmes. Topics include Governance, Risk and Compliance (GRC), Business Continuity (BC), Disaster "
        "Recovery (DR), security awareness, phishing and social engineering, and measuring cybersecurity "
        "effectiveness with KPIs, KRIs, dashboards and management reports.</p>"
    )
    parts.append(
        '<p class="tip"><strong>Preparation tip:</strong> Study how governance connects security policies, '
        "organisational responsibilities, business continuity and security awareness.</p>"
    )

    parts.append('<h2 id="domain-3">Domain 3: Identity and Access Management (IAM) Concepts – 20%</h2>')
    parts.append(
        "<p>Identity and Access Management focuses on how organisations manage identities and control access to "
        "systems, applications and information. Candidates should understand identity lifecycle management "
        "(provisioning, access reviews, deprovisioning), logical access controls, the Principle of Least Privilege "
        "(PoLP), Separation of Duties (SoD) and access-control models.</p>"
    )
    parts.append(
        '<p class="tip"><strong>Preparation tip:</strong> Practise identifying inappropriate permissions in '
        "workplace scenarios. Understand the difference between granting access, reviewing access and removing "
        "access.</p>"
    )

    parts.append('<h2 id="domain-4">Domain 4: Networking and Cloud Security Concepts – 21.3%</h2>')
    parts.append(
        "<p>Candidates need a foundational understanding of how devices communicate, how networks are protected "
        "and how cloud environments are secured. Topics include the OSI and TCP/IP models, IPv4 and IPv6, VPNs, "
        "firewalls, wireless and IoT security, network segmentation, Defence in Depth, Zero Trust, cloud service "
        "and deployment models, and the shared security model.</p>"
    )
    parts.append(
        '<p class="tip"><strong>Preparation tip:</strong> Review basic networking concepts and practise explaining '
        "how firewalls, VPNs, network segmentation and shared responsibility help protect information systems.</p>"
    )

    parts.append('<h2 id="domain-5">Domain 5: Security Operations and Incident Response – 17.3%</h2>')
    parts.append(
        "<p>This domain covers data security (classification, labelling, encryption and hashing), security "
        "operations (logging, monitoring and triage), threat actors and cyber threat intelligence, incident "
        "response planning, asset and configuration management, and security testing such as vulnerability "
        "scanning, SAST, DAST, threat modelling and red, blue and purple teaming.</p>"
    )
    parts.append(
        '<p class="tip"><strong>Preparation tip:</strong> Focus on how security teams identify suspicious activity, '
        "protect data, manage incidents and improve security readiness.</p>"
    )

    parts.append('<h2 id="prerequisites">ISC2 CC Exam Prerequisites: Who Is Eligible?</h2>')
    parts.append(
        "<p>One of the advantages of ISC2 Certified in Cybersecurity is that no previous cybersecurity work "
        "experience is required. The certification is designed for newcomers who want to develop foundational "
        "cybersecurity knowledge.</p>"
    )
    parts.append(
        "<ul>"
        "<li><strong>Students and graduates</strong> building cybersecurity fundamentals.</li>"
        "<li><strong>Career switchers</strong> moving into IT and cybersecurity.</li>"
        "<li><strong>IT support professionals</strong> wanting stronger security knowledge.</li>"
        "<li><strong>Network professionals</strong> adding foundational security concepts.</li>"
        "<li><strong>Compliance and risk professionals</strong> seeking clearer governance and control literacy.</li>"
        "</ul>"
    )
    parts.append(
        "<p>Although no work experience is required, basic computer literacy and familiarity with everyday "
        "technology can make preparation easier. Candidates should review the current ISC2 eligibility and "
        "registration information before booking the examination.</p>"
    )

    parts.append('<h2 id="study-plan">ISC2 CC Exam Preparation: A Practical Four-Week Study Plan</h2>')
    parts.append(
        "<p>A structured study plan helps candidates organise the ISC2 CC exam syllabus and prepare each domain "
        "systematically. Adjust the daily study time according to your existing knowledge and availability.</p>"
    )
    parts.append("<h3>Week 1: Security Principles and Governance</h3>")
    parts.append(
        "<p>Focus on the CIA triad, AAA, risk management, security policies and controls, GRC, business continuity, "
        "disaster recovery and security awareness. Learn fundamental definitions and practise scenario-based "
        "governance and risk questions.</p>"
    )
    parts.append("<h3>Week 2: Identity Management, Networking and Cloud Security</h3>")
    parts.append(
        "<p>Cover identity lifecycle management, access-control models, least privilege, Separation of Duties, "
        "OSI and TCP/IP, firewalls, VPNs, network segmentation and cloud shared responsibility.</p>"
    )
    parts.append("<h3>Week 3: Security Operations and Incident Response</h3>")
    parts.append(
        "<p>Review data classification and protection, encryption and hashing, logging and monitoring, event triage, "
        "threat actors, cyber threat intelligence, incident-response planning and security testing.</p>"
    )
    parts.append("<h3>Week 4: Revision and Practice Tests</h3>")
    parts.append(
        "<p>Review the official ISC2 CC examination outline, revisit difficult topics, attempt practice questions "
        "from legitimate study resources, practise scenario-based items and prepare identification documents and "
        "appointment details. Do not spend the entire final week memorising definitions — focus on understanding "
        "why a security control or response is appropriate in a given situation.</p>"
    )

    parts.append('<h2 id="prepare-effectively">How to Prepare for the ISC2 CC Exam Effectively</h2>')
    parts.append(
        "<ol>"
        "<li><strong>Start with the official ISC2 CC exam outline</strong> — avoid relying entirely on older materials because ISC2 updated the outline effective 1 September 2026.</li>"
        "<li><strong>Allocate study time according to domain weightings</strong> — Security Principles (24%), Networking and Cloud Security (21.3%) and IAM (20%) deserve priority, but do not neglect smaller domains.</li>"
        "<li><strong>Understand concepts instead of memorising answers</strong> — for example, why least privilege matters and what risk excessive permissions create.</li>"
        "<li><strong>Practise with realistic scenarios</strong> — unauthorised file access, phishing, service disruption, suspicious logins and access reviews.</li>"
        "<li><strong>Use reliable study resources</strong> — the official outline, ISC2 materials, suitable textbooks and instructor-led training aligned to the 2026 outline.</li>"
        "</ol>"
    )

    parts.append('<h2 id="free-exam">Is the ISC2 CC Exam Still Free?</h2>')
    parts.append(
        "<p>Many candidates search for whether the ISC2 Certified in Cybersecurity exam is free. ISC2 previously "
        "offered free CC training and examination access through its One Million Certified in Cybersecurity "
        "programme.</p>"
    )
    parts.append(
        "<p>However, ISC2 concluded the programme and closed new enrolments effective 20 May 2026. Candidates who "
        "had already received an eligible, unexpired free examination code may schedule and sit for the exam by "
        "31 December 2026, subject to ISC2's terms.</p>"
    )
    parts.append(
        "<p>New candidates should not assume they can still register for the discontinued free-exam programme. The "
        "CC examination and education remain available through ISC2's regular paid options. If you already have a "
        "free examination code, check its validity and expiry date through your ISC2 account before scheduling.</p>"
    )
    parts.append(
        '<p>Official information: <a href="https://www.isc2.org/landing/1mcc" rel="noopener noreferrer" '
        'target="_blank">https://www.isc2.org/landing/1mcc</a></p>'
    )

    parts.append('<h2 id="after-passing">What Happens After Passing the ISC2 CC Exam?</h2>')
    parts.append(
        "<p>Passing the ISC2 CC examination demonstrates foundational knowledge of cybersecurity concepts and "
        "security practices. Depending on your experience, skills and employer requirements, possible career "
        "directions may include IT support with security responsibilities, junior cybersecurity analyst, SOC "
        "trainee, junior security operations, access administration or GRC support.</p>"
    )
    parts.append(
        "<p>The certification does not guarantee employment or a particular job title. Candidates should continue "
        "developing practical skills, gaining professional experience and pursuing relevant learning opportunities.</p>"
    )

    parts.append('<h2 id="faq">ISC2 CC Exam Guide: Frequently Asked Questions</h2>')
    parts.append(
        faq_block(
            [
                (
                    "1. What is the ISC2 CC exam?",
                    "The ISC2 CC exam is the certification examination for Certified in Cybersecurity. It evaluates "
                    "foundational knowledge across five domains, including security principles, governance, access "
                    "management, networking and cloud security, and security operations.",
                ),
                (
                    "2. What are the five ISC2 CC exam domains?",
                    "The five domains are Security Principles, Security Governance, Identity and Access Management "
                    "Concepts, Networking and Cloud Security Concepts, and Security Operations and Incident Response.",
                ),
                (
                    "3. How long is the ISC2 CC exam?",
                    "The ISC2 CC examination lasts two hours and contains between 100 and 125 items. It uses "
                    "Computerized Adaptive Testing.",
                ),
                (
                    "4. What is the passing score for ISC2 CC?",
                    "The published passing grade is 700 out of 1,000 points.",
                ),
                (
                    "5. Does ISC2 CC require work experience?",
                    "No. ISC2 states that no work experience is required to pursue the Certified in Cybersecurity "
                    "certification.",
                ),
                (
                    "6. Is ISC2 CC suitable for beginners?",
                    "Yes. It is an entry-level certification designed for newcomers, students, graduates, career "
                    "switchers and IT professionals who want to develop foundational cybersecurity knowledge.",
                ),
                (
                    "7. How difficult is the ISC2 CC exam?",
                    "The difficulty depends on your existing knowledge and preparation. Candidates should understand "
                    "the five examination domains, practise applying concepts to scenarios and review the official "
                    "examination outline.",
                ),
                (
                    "8. How long should I study for ISC2 CC?",
                    "A four-week study plan can provide a useful structure for candidates who study regularly. Your "
                    "actual preparation time will depend on your familiarity with IT, cybersecurity concepts and the "
                    "time available each week.",
                ),
                (
                    "9. Is the ISC2 CC exam available online?",
                    "ISC2 lists Pearson VUE testing centres for the CC examination. Candidates should select an "
                    "available testing centre and appointment through the official registration process rather than "
                    "assuming remote at-home testing is available.",
                ),
                (
                    "10. Is the ISC2 CC exam still free in 2026?",
                    "The One Million Certified in Cybersecurity programme has closed new enrolments. Previously issued "
                    "eligible free exam codes can still be used by 31 December 2026, subject to ISC2 conditions. New "
                    "candidates should review ISC2's regular paid examination options.",
                ),
                (
                    "11. What should I study first for the ISC2 CC exam?",
                    "Start with Security Principles because it has the highest domain weighting at 24%. Then work "
                    "through Security Governance, IAM, Networking and Cloud Security, and Security Operations and "
                    "Incident Response.",
                ),
                (
                    "12. What can I do after ISC2 CC certification?",
                    "You can use the certification as a foundation for further cybersecurity learning and entry-level "
                    "IT or security career pathways. Your next step should depend on your interests, existing "
                    "experience and the technical skills required for your preferred role.",
                ),
            ]
        )
    )

    parts.append('<h2 id="training-malaysia">Prepare for ISC2 CC Certification Training in Malaysia</h2>')
    parts.append(
        "<p>Understanding the five ISC2 CC exam domains is an important first step towards preparing for the "
        "examination. If you prefer structured learning instead of studying independently, instructor-led training "
        "can help you understand cybersecurity concepts through explanations, practical scenarios and guided "
        "examination preparation.</p>"
    )
    parts.append(
        f"<p>Nexperts Academy offers an <a href=\"{CC_COURSE}\">ISC2 Certified in Cybersecurity preparation "
        "programme in Malaysia</a> for beginners, graduates, career switchers and IT professionals. Explore the "
        "course duration, training format, upcoming intake, fees and examination arrangements.</p>"
    )
    parts.append(
        "<p><strong>Ready to begin your cybersecurity learning journey?</strong> Enquire about the next ISC2 CC "
        'training schedule and available learning options at <a href="/contact-us#enquire">Nexperts Academy</a>.</p>'
    )

    cards = (
        f'      <a class="card" href="{CC_COURSE}">\n'
        "        <h3>ISC2 CC Training Malaysia</h3>\n"
        "        <p>3-day instructor-led preparation covering the five official CC exam domains.</p>\n"
        '        <span class="card-link">View course →</span>\n'
        "      </a>\n"
        '      <a class="card" href="/blog/cybersecurity-courses-malaysia-students">\n'
        "        <h3>Cybersecurity Courses for Students</h3>\n"
        "        <p>How Malaysian CS students can plan certifications and practical learning paths.</p>\n"
        '        <span class="card-link">Read more →</span>\n'
        "      </a>\n"
        '      <a class="card" href="/blog/how-to-become-ethical-hacker-malaysia">\n'
        "        <h3>Become an Ethical Hacker</h3>\n"
        "        <p>A Malaysia-focused path from foundations toward authorised ethical hacking skills.</p>\n"
        '        <span class="card-link">Read more →</span>\n'
        "      </a>\n"
    )

    html = page_shell(
        meta_title=meta_title,
        meta_desc=meta_desc,
        meta_keywords=meta_keywords,
        hero_title_html="ISC2 CC Exam Guide:<br><em>Five Domains, Eligibility and Preparation</em>",
        hero_crumb="ISC2 CC Exam Guide",
        hero_meta=(
            "A practical 2026 guide to the ISC2 Certified in Cybersecurity exam — domains, "
            "format, eligibility, study plan and Malaysia preparation options."
        ),
        body_html="\n        ".join(parts),
        toc_items=toc,
        cards_html=cards,
    )
    out = ROOT / "blog" / f"{SLUG}.html"
    out.write_text(html, encoding="utf-8", newline="\n")
    print("Wrote", out.relative_to(ROOT))


def wire_site() -> None:
    nav_path = ROOT / "scripts" / "site_nav.py"
    nav = nav_path.read_text(encoding="utf-8")
    if f"/blog/{SLUG}" not in nav:
        marker = (
            '            (\n'
            '                "Become a Data Analyst in Malaysia",\n'
            '                "/blog/how-to-become-a-data-analyst-in-malaysia",\n'
            "            ),\n"
        )
        addition = (
            marker
            + '            (\n'
            '                "ISC2 CC Exam Guide 2026",\n'
            f'                "/blog/{SLUG}",\n'
            "            ),\n"
        )
        if marker not in nav:
            raise SystemExit("site_nav marker not found")
        nav_path.write_text(nav.replace(marker, addition), encoding="utf-8")
        print("Updated site_nav.py")
    else:
        print("site_nav.py already wired")

    inject_path = ROOT / "scripts" / "inject_addons_nav.py"
    inj = inject_path.read_text(encoding="utf-8")
    inj_entry = f'    "blog/{SLUG}.html",\n'
    if inj_entry not in inj:
        inj_marker = '    "blog/how-to-become-a-data-analyst-in-malaysia.html",\n'
        if inj_marker not in inj:
            raise SystemExit("inject marker not found")
        inject_path.write_text(
            inj.replace(inj_marker, inj_marker + inj_entry), encoding="utf-8"
        )
        print("Updated inject_addons_nav.py")
    else:
        print("inject_addons_nav.py already wired")

    blog_hub = ROOT / "blog.html"
    hub = blog_hub.read_text(encoding="utf-8")
    if f"/blog/{SLUG}" not in hub:
        card_marker = '      <a class="card" href="/blog/cybersecurity-courses-malaysia-students">'
        new_card = (
            f'      <a class="card" href="/blog/{SLUG}">\n'
            "        <h3>ISC2 CC Exam Guide 2026</h3>\n"
            "        <p>Five domains, eligibility, exam format and a practical study plan for beginners in Malaysia.</p>\n"
            '        <span class="card-link">Learn more →</span>\n'
            "      </a>\n"
            + card_marker
        )
        if card_marker not in hub:
            raise SystemExit("blog hub card marker not found")
        blog_hub.write_text(hub.replace(card_marker, new_card, 1), encoding="utf-8")
        print("Updated blog.html cards")
    else:
        print("blog.html cards already present")

    sitemap = ROOT / "sitemap.xml"
    sm = sitemap.read_text(encoding="utf-8")
    if f"/blog/{SLUG}" not in sm:
        entry = (
            f"  <url><loc>{SITE}/blog/{SLUG}</loc>"
            "<changefreq>monthly</changefreq><priority>0.7</priority></url>\n"
        )
        compact = (
            "  <url><loc>https://www.nexpertsacademy.com/blog</loc>"
            "<changefreq>weekly</changefreq><priority>0.6</priority></url>\n"
        )
        pretty_start = "  <url>\n    <loc>https://www.nexpertsacademy.com/blog</loc>\n"
        if compact in sm:
            sitemap.write_text(sm.replace(compact, compact + entry, 1), encoding="utf-8")
            print("Updated sitemap.xml")
        elif pretty_start in sm:
            idx = sm.find(pretty_start)
            end = sm.find("</url>", idx)
            if end < 0:
                raise SystemExit("sitemap blog home end not found")
            end += len("</url>")
            if end < len(sm) and sm[end] == "\n":
                end += 1
            sitemap.write_text(sm[:end] + entry + sm[end:], encoding="utf-8")
            print("Updated sitemap.xml")
        else:
            raise SystemExit("sitemap blog marker not found")
    else:
        print("sitemap.xml already wired")

    # Link from CC course page
    cc = ROOT / "courses" / "cc-certified-in-cybersecurity.html"
    if cc.exists():
        chtml = cc.read_text(encoding="utf-8")
        if f"/blog/{SLUG}" not in chtml:
            insert = (
                f'  <p class="body-text" style="margin-top:16px">'
                f'<a href="/blog/{SLUG}" style="color:var(--blue);font-weight:600;text-decoration:none">'
                f"Read the ISC2 CC Exam Guide 2026 →</a></p>\n"
            )
            needle = 'id="sec-roadmap"'
            pos = chtml.find(needle)
            if pos > 0:
                # Insert near end of overview who/prereq area before curriculum is harder;
                # place before roadmap section open tag's preceding content: after passrate close.
                # Simpler: append inside FAQ section head area, or after overview_p3 via first FAQ.
                faq = chtml.find('id="sec-faq"')
                if faq > 0:
                    tag_end = chtml.find(">", faq) + 1
                    chtml = chtml[:tag_end] + "\n" + insert + chtml[tag_end:]
                    cc.write_text(chtml, encoding="utf-8")
                    print("Linked blog from courses/cc-certified-in-cybersecurity.html")
                else:
                    print("CC FAQ marker not found; skipped course link")
            else:
                print("CC roadmap marker not found; skipped course link")
        else:
            print("CC course already links blog")


def main() -> None:
    wire_site()
    build_page()
    # Sync Explore nav across public pages from site_nav.py
    subprocess.check_call([sys.executable, str(ROOT / "scripts" / "inject_addons_nav.py")])


if __name__ == "__main__":
    main()
