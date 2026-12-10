# -*- coding: utf-8 -*-
"""Generate SOC Analyst Malaysia career blog and wire nav/hub/sitemap/course links."""
from __future__ import annotations

import html as html_lib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from site_nav import NAV_ASSET_TAGS, render_site_nav, render_whatsapp_float  # noqa: E402

SITE = "https://www.nexpertsacademy.com"
SLUG = "how-to-become-soc-analyst-malaysia"
OG_IMAGE = f"{SITE}/image/nexperts-logo.png"

SECPLUS = "/courses/comptia-security-plus"
CSA = "/courses/certified-soc-analyst-csa"
CYSA = "/courses/comptia-cysa-plus"
ISC2_CC = "/courses/cc-certified-in-cybersecurity"
CTIA = "/courses/ctia"
CHFI = "/courses/chfi-v11"
SC200 = "/courses/sc-200"
ETHICAL = "/blog/how-to-become-ethical-hacker-malaysia"


def esc(s: str) -> str:
    return html_lib.escape(s, quote=False)


def table_html(headers: list[str], rows: list[list[str]]) -> str:
    th = "".join(f'<th scope="col">{esc(h)}</th>' for h in headers)
    body = []
    for row in rows:
        tds = "".join(f"<td>{c if c.startswith('<') else esc(c)}</td>" for c in row)
        body.append(f"<tr>{tds}</tr>")
    return (
        '<div class="blog-table-wrap"><table class="blog-table blog-table--compare">'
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
  <p style="margin-top:2rem"><a href="/contact-us#enquire" style="color:var(--blue);font-weight:700">Enquire about SOC Analyst training →</a></p>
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
    meta_title = "How to Become a SOC Analyst in Malaysia (2026)"
    meta_desc = (
        "Learn how to become a SOC Analyst in Malaysia, including essential skills, "
        "certifications, SIEM tools, hands-on labs and career pathways."
    )
    meta_keywords = (
        "SOC Analyst Malaysia, how to become a SOC Analyst, Security Operations Centre, "
        "SIEM training, Certified SOC Analyst, CompTIA Security+, CompTIA CySA+, "
        "cybersecurity career Malaysia, SOC roadmap"
    )

    toc = [
        ("what-does-a-soc-analyst-do", "What Does a SOC Analyst Do?"),
        ("skills", "What Skills Do You Need?"),
        ("roadmap", "SOC Analyst Career Roadmap"),
        ("soc-vs-ethical-hacker", "SOC Analyst vs Ethical Hacker"),
        ("employers", "What Malaysian Employers Look For"),
        ("timeline", "How Long Does It Take?"),
        ("nexperts", "How Nexperts Academy Can Help"),
        ("faq", "Frequently Asked Questions"),
        ("conclusion", "Conclusion"),
    ]

    parts: list[str] = []
    parts.append(
        "<p>Cybersecurity threats are becoming more complex, and organisations need professionals "
        "who can identify suspicious activities, investigate security incidents and protect their "
        "IT infrastructure. One of the career paths within cybersecurity is becoming a Security "
        "Operations Centre (SOC) Analyst.</p>"
    )
    parts.append(
        "<p>For students, IT graduates, network engineers and professionals looking to move into "
        "cybersecurity, a SOC Analyst role can provide an opportunity to develop practical security "
        "operations skills.</p>"
    )
    parts.append(
        "<p>But how do you become a SOC Analyst in Malaysia? Which certifications should you pursue? "
        "What technical skills do employers expect? And how can you gain practical experience before "
        "applying for your first job?</p>"
    )
    parts.append(
        "<p>This guide explains the SOC Analyst career path, essential skills, certification options "
        "and practical steps to prepare for cybersecurity roles in Malaysia.</p>"
    )

    parts.append('<h2 id="what-does-a-soc-analyst-do">1. What Does a SOC Analyst Do?</h2>')
    parts.append(
        "<p>A Security Operations Centre (SOC) Analyst monitors an organisation's IT infrastructure "
        "to identify, investigate and respond to potential cybersecurity threats.</p>"
    )
    parts.append(
        "<p>SOC Analysts work with security monitoring tools, network logs, endpoint data and threat "
        "intelligence to detect suspicious activities. Their primary responsibility is to identify "
        "security incidents early, assess their severity and help the organisation respond appropriately.</p>"
    )
    parts.append("<p>Some of their common responsibilities include:</p>")
    parts.append(
        "<ul>"
        "<li><strong>Security monitoring:</strong> Monitor security events, alerts and logs using "
        "Security Information and Event Management (SIEM) platforms.</li>"
        "<li><strong>Alert investigation:</strong> Analyse suspicious activities and determine whether "
        "an alert represents a genuine threat or a false positive.</li>"
        "<li><strong>Incident response:</strong> Support the investigation, containment and recovery "
        "of cybersecurity incidents.</li>"
        "<li><strong>Threat intelligence:</strong> Research Indicators of Compromise (IoCs), attacker "
        "behaviour and emerging security threats.</li>"
        "<li><strong>Log analysis:</strong> Examine network, endpoint and system logs to identify "
        "unusual patterns.</li>"
        "<li><strong>Incident reporting:</strong> Document investigation findings, escalate incidents "
        "and communicate recommendations to relevant teams.</li>"
        "</ul>"
    )
    parts.append(
        "<p>SOC Analysts commonly work with technologies such as Splunk, Microsoft Sentinel, Elastic "
        "Security, endpoint detection and response (EDR) platforms, firewalls and intrusion detection "
        "systems.</p>"
    )
    parts.append(
        "<p>The exact responsibilities depend on the organisation, SOC maturity and analyst experience.</p>"
    )

    parts.append('<h2 id="skills">2. What Skills Do You Need to Become a SOC Analyst?</h2>')
    parts.append(
        "<p>Before applying for SOC Analyst positions, you should develop a combination of networking, "
        "operating system, security and analytical skills.</p>"
    )

    parts.append("<h3>A. Networking Fundamentals</h3>")
    parts.append(
        "<p>Understanding computer networking is essential because many security investigations involve "
        "analysing network communications.</p>"
    )
    parts.append("<p>Start by learning:</p>")
    parts.append(
        "<ul>"
        "<li>TCP/IP and the OSI model.</li>"
        "<li>IP addressing and subnetting.</li>"
        "<li>DNS and DHCP.</li>"
        "<li>Common network ports and protocols.</li>"
        "<li>HTTP and HTTPS.</li>"
        "<li>Firewalls and network segmentation.</li>"
        "<li>VPNs and remote access.</li>"
        "</ul>"
    )
    parts.append(
        "<p>For example, when a security monitoring system identifies repeated connections from an "
        "unfamiliar IP address, a SOC Analyst must understand the network traffic to investigate whether "
        "the activity is suspicious.</p>"
    )

    parts.append("<h3>B. Operating System Knowledge</h3>")
    parts.append(
        "<p>SOC Analysts investigate activities occurring across different operating systems.</p>"
    )
    parts.append("<p>Focus on:</p>")
    parts.append("<h4>Windows</h4>")
    parts.append(
        "<ul>"
        "<li>Windows Event Logs.</li>"
        "<li>User authentication events.</li>"
        "<li>Active Directory fundamentals.</li>"
        "<li>Processes and services.</li>"
        "<li>PowerShell activity.</li>"
        "<li>Windows security controls.</li>"
        "</ul>"
    )
    parts.append("<h4>Linux</h4>")
    parts.append(
        "<ul>"
        "<li>File permissions.</li>"
        "<li>User and group management.</li>"
        "<li>System processes.</li>"
        "<li>Authentication logs.</li>"
        "<li>Shell commands.</li>"
        "<li>System monitoring.</li>"
        "</ul>"
    )
    parts.append(
        "<p>Understanding these fundamentals helps analysts investigate unusual authentication behaviour, "
        "suspicious processes and system-level activities.</p>"
    )

    parts.append("<h3>C. SIEM Tools and Log Analysis</h3>")
    parts.append(
        "<p>SIEM platforms are among the most important technologies used in SOC environments.</p>"
    )
    parts.append(
        "<p>A SIEM platform collects and correlates security-related information from different systems, "
        "helping analysts identify suspicious activities.</p>"
    )
    parts.append("<p>Some commonly used platforms include:</p>")
    parts.append(
        table_html(
            ["SIEM platform", "Main purpose"],
            [
                [
                    "Splunk Enterprise Security",
                    "Security event monitoring, investigation and correlation",
                ],
                [
                    "Microsoft Sentinel",
                    "Cloud-based security information and event management",
                ],
                [
                    "Elastic Security",
                    "Security analytics, detection and investigation",
                ],
            ],
        )
    )
    parts.append(
        "<p>Learn how to search logs, identify suspicious patterns, investigate alerts and develop "
        "basic detection queries.</p>"
    )
    parts.append(
        "<p>Understanding why an alert was generated is more important than simply knowing how to "
        "operate a tool.</p>"
    )

    parts.append("<h3>D. Incident Response and Threat Intelligence</h3>")
    parts.append(
        "<p>SOC Analysts should understand how to investigate and respond to cybersecurity incidents.</p>"
    )
    parts.append("<p>Important concepts include:</p>")
    parts.append(
        "<ul>"
        "<li>Indicators of Compromise (IoCs).</li>"
        "<li>Tactics, Techniques and Procedures (TTPs).</li>"
        "<li>MITRE ATT&amp;CK framework.</li>"
        "<li>Phishing investigations.</li>"
        "<li>Malware detection fundamentals.</li>"
        "<li>Incident classification and prioritisation.</li>"
        "<li>Threat intelligence analysis.</li>"
        "<li>Incident documentation and escalation.</li>"
        "</ul>"
    )
    parts.append(
        "<p>These skills help analysts understand how suspicious activities relate to potential threats "
        "and determine the appropriate response.</p>"
    )

    parts.append("<h3>E. Analytical and Communication Skills</h3>")
    parts.append("<p>Technical knowledge alone is not sufficient.</p>")
    parts.append(
        "<p>SOC Analysts must explain their findings clearly, maintain accurate incident records and "
        "communicate with other security and IT teams.</p>"
    )
    parts.append("<p>Develop these skills:</p>")
    parts.append(
        "<ul>"
        "<li>Critical thinking and problem-solving.</li>"
        "<li>Attention to detail.</li>"
        "<li>Technical documentation.</li>"
        "<li>Incident reporting.</li>"
        "<li>Written and verbal communication.</li>"
        "<li>Team collaboration.</li>"
        "</ul>"
    )

    parts.append('<h2 id="roadmap">3. SOC Analyst Career Roadmap in Malaysia</h2>')
    parts.append(
        "<p>You do not need to learn every cybersecurity technology before starting your career. "
        "A structured learning approach helps you develop the required knowledge progressively.</p>"
    )
    parts.append("<p>Here is a suggested learning pathway.</p>")

    parts.append("<h3>Stage 1: Build IT and Cybersecurity Fundamentals</h3>")
    parts.append("<p><strong>Level:</strong> Beginner</p>")
    parts.append(
        "<p>Start with the fundamentals of IT, networking, operating systems and information security.</p>"
    )
    parts.append("<p>Recommended learning areas:</p>")
    parts.append(
        "<ul>"
        "<li>Computer networking.</li>"
        "<li>Windows and Linux fundamentals.</li>"
        "<li>Basic cybersecurity concepts.</li>"
        "<li>Authentication and access control.</li>"
        "<li>Security threats and vulnerabilities.</li>"
        "<li>Basic incident response concepts.</li>"
        "</ul>"
    )
    parts.append(
        f"<p>At this stage, you can explore entry-level certification options such as "
        f'<a href="{ISC2_CC}">ISC2 Certified in Cybersecurity (CC)</a> or '
        f'<a href="{SECPLUS}">CompTIA Security+</a>.</p>'
    )
    parts.append(
        "<p>ISC2 CC is designed for individuals entering cybersecurity and does not require previous "
        "work experience.</p>"
    )
    parts.append(
        "<p>CompTIA Security+ provides broader foundational knowledge covering security concepts, "
        "threats, architecture, security operations and governance.</p>"
    )
    parts.append(
        "<p>The right starting point depends on your existing IT knowledge and career objectives.</p>"
    )

    parts.append("<h3>Stage 2: Learn SOC Operations and Security Monitoring</h3>")
    parts.append("<p><strong>Level:</strong> Beginner to Intermediate</p>")
    parts.append(
        "<p>Once you understand the fundamentals, start learning how a Security Operations Centre "
        "operates.</p>"
    )
    parts.append("<p>Focus on:</p>")
    parts.append(
        "<ul>"
        "<li>SOC architecture and workflows.</li>"
        "<li>Security event monitoring.</li>"
        "<li>Log collection and analysis.</li>"
        "<li>SIEM dashboards and queries.</li>"
        "<li>Alert triage and prioritisation.</li>"
        "<li>False-positive identification.</li>"
        "<li>Incident escalation procedures.</li>"
        "</ul>"
    )
    parts.append(
        "<p>Practise working with SIEM platforms such as Splunk, Elastic Security and Microsoft Sentinel.</p>"
    )
    parts.append(
        "<p>You should understand the complete investigation process: receiving an alert, analysing the "
        "available evidence, determining its severity and documenting your findings.</p>"
    )
    parts.append(
        f'<p><a href="{CSA}">EC-Council Certified SOC Analyst (CSA)</a> is one certification option '
        "specifically focused on SOC operations. Its curriculum covers security monitoring, SIEM, alert "
        "investigation, threat intelligence and incident response.</p>"
    )

    parts.append("<h3>Stage 3: Develop Hands-On SOC Experience</h3>")
    parts.append("<p><strong>Level:</strong> Intermediate</p>")
    parts.append(
        "<p>This is one of the most important stages of your preparation.</p>"
    )
    parts.append(
        "<p>Reading cybersecurity concepts and completing certification exams will not automatically "
        "make you comfortable investigating real security alerts.</p>"
    )
    parts.append(
        "<p>You should practise through controlled labs and simulated scenarios.</p>"
    )
    parts.append("<p>Some useful exercises include:</p>")
    parts.append(
        table_html(
            ["Practical exercise", "Skills developed"],
            [
                ["Investigate suspicious login activities", "Authentication and log analysis"],
                ["Analyse simulated phishing alerts", "Email security and IoC investigation"],
                ["Identify unusual network traffic", "Network monitoring"],
                ["Investigate suspicious endpoint events", "Endpoint security"],
                ["Analyse SIEM alerts", "Alert triage and correlation"],
                ["Prepare an incident report", "Documentation and communication"],
            ],
        )
    )
    parts.append("<p>For every exercise, record:</p>")
    parts.append(
        "<ul>"
        "<li>What triggered the alert?</li>"
        "<li>What evidence did you investigate?</li>"
        "<li>Was the activity suspicious or legitimate?</li>"
        "<li>What was the potential impact?</li>"
        "<li>What action or escalation would you recommend?</li>"
        "</ul>"
    )
    parts.append(
        "<p>Create a small portfolio containing your lab exercises, investigation reports and "
        "screenshots of your work. Use authorised lab environments and sanitised sample data.</p>"
    )
    parts.append(
        "<p>This gives prospective employers a clearer understanding of your practical skills.</p>"
    )

    parts.append("<h3>Stage 4: Pursue Specialised SOC Certifications</h3>")
    parts.append("<p><strong>Level:</strong> Intermediate to Advanced</p>")
    parts.append(
        "<p>After developing the fundamentals and gaining practical exposure, you can consider more "
        "specialised cybersecurity certifications.</p>"
    )
    parts.append(
        table_html(
            ["Certification", "Focus area"],
            [
                [
                    f'<a href="{CSA}">EC-Council Certified SOC Analyst (CSA)</a>',
                    "SOC operations, SIEM and alert investigation",
                ],
                [
                    f'<a href="{CYSA}">CompTIA CySA+</a>',
                    "Security analytics, threat detection and incident response",
                ],
                [
                    f'<a href="{CTIA}">EC-Council Certified Threat Intelligence Analyst (CTIA)</a>',
                    "Threat intelligence and threat analysis",
                ],
                [
                    f'<a href="{CHFI}">EC-Council Computer Hacking Forensic Investigator (CHFI)</a>',
                    "Digital forensics and investigation",
                ],
                [
                    f'<a href="{SC200}">Microsoft SC-200</a>',
                    "Security operations using Microsoft security technologies",
                ],
            ],
        )
    )
    parts.append("<p>You do not need to obtain every certification.</p>")
    parts.append(
        "<p>Choose based on the type of work you want to pursue. For example, someone interested in "
        "security monitoring may prioritise SOC-focused training, while someone interested in advanced "
        "incident investigation may later consider threat intelligence or digital forensics.</p>"
    )
    parts.append(
        "<p>Always check the latest certification exam requirements and versions before enrolling.</p>"
    )

    parts.append("<h3>Stage 5: Apply for Entry-Level Cybersecurity Roles</h3>")
    parts.append("<p><strong>Level:</strong> Entry to Junior Professional</p>")
    parts.append(
        "<p>Once you have developed the fundamentals, completed relevant training and practised "
        "practical investigations, start applying for suitable positions.</p>"
    )
    parts.append("<p>Some job titles to explore include:</p>")
    parts.append(
        "<ul>"
        "<li>Junior SOC Analyst.</li>"
        "<li>SOC Analyst – Level 1.</li>"
        "<li>Security Operations Analyst.</li>"
        "<li>Junior Cybersecurity Analyst.</li>"
        "<li>Security Monitoring Analyst.</li>"
        "<li>Junior Incident Response Analyst.</li>"
        "</ul>"
    )
    parts.append(
        "<p>Depending on the organisation, entry-level SOC Analysts may monitor alerts, investigate "
        "suspicious activities, document incidents and escalate complex cases to senior analysts.</p>"
    )
    parts.append(
        "<p>Some SOC environments operate around the clock, so shift-based work may be part of the role.</p>"
    )
    parts.append(
        "<p>Your resume should demonstrate your technical knowledge, certifications, practical lab "
        "experience and ability to investigate security events.</p>"
    )

    parts.append(
        "<h3>Stage 6: Progress Towards SOC Analyst Level 2 and Specialised Roles</h3>"
    )
    parts.append("<p><strong>Level:</strong> Experienced Professional</p>")
    parts.append(
        "<p>After gaining professional experience, you can progress towards more advanced responsibilities.</p>"
    )
    parts.append("<p>An experienced SOC Analyst may handle:</p>")
    parts.append(
        "<ul>"
        "<li>Complex security incident investigations.</li>"
        "<li>Advanced log and network traffic analysis.</li>"
        "<li>Threat hunting.</li>"
        "<li>Detection rule development.</li>"
        "<li>Incident response coordination.</li>"
        "<li>Vulnerability prioritisation.</li>"
        "<li>Security reporting and improvement.</li>"
        "</ul>"
    )
    parts.append("<p>Possible career directions include:</p>")
    parts.append(
        "<ul>"
        "<li>Senior SOC Analyst.</li>"
        "<li>Threat Hunter.</li>"
        "<li>Incident Response Analyst.</li>"
        "<li>Digital Forensics Analyst.</li>"
        "<li>Detection Engineer.</li>"
        "<li>SOC Team Lead.</li>"
        "<li>Security Operations Manager.</li>"
        "</ul>"
    )
    parts.append(
        "<p>Career progression depends on practical experience, technical proficiency, organisational "
        "requirements and continuous professional development.</p>"
    )

    parts.append(
        '<h2 id="soc-vs-ethical-hacker">4. What Is the Difference Between SOC Analysts and Ethical Hackers?</h2>'
    )
    parts.append(
        "<p>SOC Analysts and ethical hackers both work in cybersecurity, but their responsibilities "
        "are different.</p>"
    )
    parts.append(
        table_html(
            ["SOC Analyst", "Ethical Hacker"],
            [
                [
                    "Focuses on security monitoring and defence",
                    "Focuses on identifying security weaknesses",
                ],
                [
                    "Investigates suspicious activities",
                    "Performs authorised security assessments",
                ],
                [
                    "Analyses logs and security alerts",
                    "Tests systems, applications and networks",
                ],
                [
                    "Supports incident response",
                    "Reports vulnerabilities and exploitation risks",
                ],
                [
                    "Primarily associated with blue-team operations",
                    "Primarily associated with offensive security",
                ],
            ],
        )
    )
    parts.append(
        "<p>For example, an ethical hacker may conduct an authorised penetration test to identify "
        "vulnerabilities in an application.</p>"
    )
    parts.append(
        "<p>A SOC Analyst may investigate alerts generated when someone attempts to exploit that "
        "application.</p>"
    )
    parts.append(
        "<p>Both roles contribute to an organisation's cybersecurity strategy.</p>"
    )
    parts.append(
        f'<p>Read our related guide: <a href="{ETHICAL}">How to Become an Ethical Hacker in Malaysia</a>.</p>'
    )

    parts.append(
        '<h2 id="employers">5. What Do Malaysian Employers Look for in a SOC Analyst?</h2>'
    )
    parts.append(
        "<p>SOC Analyst requirements vary depending on the organisation, seniority and responsibilities.</p>"
    )
    parts.append(
        "<p>A recent Deloitte Level 2 SOC Analyst vacancy in Kuala Lumpur, published in October 2026, "
        "highlights several practical expectations:</p>"
    )
    parts.append(
        "<ul>"
        "<li>SIEM and security monitoring experience.</li>"
        "<li>Security event investigation.</li>"
        "<li>Threat intelligence analysis.</li>"
        "<li>Understanding of MITRE ATT&amp;CK.</li>"
        "<li>Incident response and escalation.</li>"
        "<li>Technical documentation and reporting.</li>"
        "<li>Communication and teamwork.</li>"
        "</ul>"
    )
    parts.append(
        "<p>The vacancy also requested two to four years of SOC experience, illustrating why it is "
        "important to distinguish entry-level preparation from requirements for experienced positions.</p>"
    )
    parts.append(
        "<p>When preparing for the Malaysian job market, focus on building skills that demonstrate your "
        "ability to investigate security events, communicate findings and work with security monitoring "
        "technologies.</p>"
    )
    parts.append(
        "<p>Do not depend exclusively on certification names. Employers may also assess practical "
        "experience, technical understanding and problem-solving ability.</p>"
    )

    parts.append('<h2 id="timeline">6. How Long Does It Take to Become a SOC Analyst?</h2>')
    parts.append("<p>There is no fixed timeline for becoming a SOC Analyst.</p>")
    parts.append(
        "<p>Your learning duration depends on your current technical knowledge, study schedule, "
        "practical experience and certification preparation.</p>"
    )
    parts.append(
        "<p>A person with networking and IT support experience may need a different learning plan from "
        "someone starting without an IT background.</p>"
    )
    parts.append("<p>A practical sequence is:</p>")
    parts.append(
        table_html(
            ["Learning stage", "Main objective"],
            [
                ["IT fundamentals", "Learn networking, operating systems and security basics"],
                [
                    "Security foundations",
                    "Understand security controls, threats and vulnerabilities",
                ],
                [
                    "SOC preparation",
                    "Learn SIEM, alert investigation and incident response",
                ],
                [
                    "Practical experience",
                    "Complete simulated investigations and build a portfolio",
                ],
                [
                    "Job preparation",
                    "Prepare your resume and apply for relevant positions",
                ],
            ],
        )
    )
    parts.append(
        "<p>Rather than rushing through multiple certifications, concentrate on demonstrating that you "
        "can investigate and explain a security event.</p>"
    )

    parts.append(
        '<h2 id="nexperts">7. How Can Nexperts Academy Help You Prepare for a SOC Analyst Career?</h2>'
    )
    parts.append(
        "<p>Building a cybersecurity career requires both foundational knowledge and practical training.</p>"
    )
    parts.append(
        "<p>Nexperts Academy offers cybersecurity certification programmes designed to develop security "
        "knowledge and practical skills.</p>"
    )
    parts.append(
        "<p>Depending on your current experience and learning objectives, you can explore:</p>"
    )
    parts.append("<h3>CompTIA Security+</h3>")
    parts.append(
        "<p>Develop foundational cybersecurity knowledge covering security concepts, threats, "
        "vulnerabilities and security operations.</p>"
    )
    parts.append(
        f'<p><a href="{SECPLUS}">Explore CompTIA Security+ Training</a>.</p>'
    )
    parts.append("<h3>EC-Council Certified SOC Analyst (CSA)</h3>")
    parts.append(
        "<p>Explore SOC-focused training covering security monitoring, SIEM operations, alert "
        "investigation, threat hunting and incident response.</p>"
    )
    parts.append(
        f'<p><a href="{CSA}">Explore Certified SOC Analyst Training</a>.</p>'
    )
    parts.append("<h3>CompTIA CySA+</h3>")
    parts.append(
        "<p>Develop more specialised knowledge in security analytics, vulnerability management, "
        "threat detection and incident response.</p>"
    )
    parts.append(
        f'<p><a href="{CYSA}">Explore CompTIA CySA+ Training</a>.</p>'
    )
    parts.append(
        "<p>The best course depends on your existing technical foundation. Beginners should establish "
        "networking and cybersecurity fundamentals before progressing to more specialised training.</p>"
    )
    parts.append(
        "<p>Nexperts Academy provides instructor-led training with classroom, virtual and hybrid "
        "delivery options. Contact the academy to understand the current syllabus, training schedule, "
        "prerequisites and available hands-on lab activities.</p>"
    )

    parts.append('<h2 id="faq">8. Frequently Asked Questions</h2>')
    parts.append(
        faq_block(
            [
                (
                    "Can I become a SOC Analyst without experience?",
                    "Yes, it is possible to work towards an entry-level SOC role without previous "
                    "cybersecurity employment. However, you should develop networking, operating system "
                    "and security fundamentals, practise log analysis and gain familiarity with SIEM tools. "
                    "Entry-level certifications and practical lab experience can help demonstrate your "
                    "preparation.",
                ),
                (
                    "Which certification is best for a beginner SOC Analyst?",
                    f'<a href="{ISC2_CC}">ISC2 CC</a> and <a href="{SECPLUS}">CompTIA Security+</a> are '
                    f'options for building cybersecurity foundations. <a href="{CSA}">EC-Council CSA</a> is '
                    "a more SOC-focused option for learning security monitoring, alert investigation and "
                    "incident response. The right certification depends on your current knowledge and career "
                    "objectives.",
                ),
                (
                    "Is CompTIA Security+ enough to become a SOC Analyst?",
                    "Security+ provides foundational cybersecurity knowledge, but it does not replace "
                    "practical SOC experience. You should also develop SIEM skills, log analysis, alert "
                    "triage and incident investigation capabilities.",
                ),
                (
                    "Do SOC Analysts need to know programming?",
                    "Programming is not always a mandatory requirement for entry-level SOC roles. However, "
                    "basic scripting in Python or PowerShell can help automate repetitive tasks, analyse "
                    "data and improve investigation workflows.",
                ),
                (
                    "What tools should a beginner SOC Analyst learn?",
                    "Start by understanding SIEM concepts and basic log analysis. You can then explore "
                    "platforms such as Splunk, Microsoft Sentinel and Elastic Security, along with endpoint "
                    "security and network monitoring technologies.",
                ),
                (
                    "Is SOC Analyst a good career path in Malaysia?",
                    "SOC Analyst work can be a suitable career path for people interested in cybersecurity "
                    "monitoring, incident investigation and threat detection. Opportunities and requirements "
                    "differ across banks, telecommunications companies, managed security service providers "
                    "and other organisations. Research current job descriptions to understand the skills "
                    "and experience required for the roles you want to pursue.",
                ),
            ]
        )
    )

    parts.append('<h2 id="conclusion">Conclusion</h2>')
    parts.append(
        "<p>Becoming a SOC Analyst in Malaysia requires more than completing a cybersecurity "
        "certification. You need a combination of networking knowledge, operating system fundamentals, "
        "security awareness, SIEM experience and practical investigation skills.</p>"
    )
    parts.append(
        "<p>Start with the fundamentals, develop your SOC knowledge, practise through controlled lab "
        "environments and pursue certifications that match your career objectives.</p>"
    )
    parts.append(
        "<p>Most importantly, learn how to investigate a security event, explain the evidence and "
        "recommend an appropriate response. These practical abilities will help you prepare for "
        "entry-level cybersecurity opportunities and develop towards more advanced SOC responsibilities.</p>"
    )

    cards = f"""      <a class="card" href="{CSA}">
        <h3>Certified SOC Analyst (CSA)</h3>
        <p>SOC-focused training covering SIEM, alert investigation, threat hunting and incident response.</p>
        <span class="card-link">Learn more →</span>
      </a>
      <a class="card" href="{SECPLUS}">
        <h3>CompTIA Security+</h3>
        <p>Build foundational cybersecurity knowledge across threats, architecture and security operations.</p>
        <span class="card-link">Learn more →</span>
      </a>
      <a class="card" href="{ETHICAL}">
        <h3>Become an Ethical Hacker</h3>
        <p>Compare the blue-team SOC path with Malaysia’s ethical hacking career roadmap.</p>
        <span class="card-link">Learn more →</span>
      </a>"""

    html = page_shell(
        meta_title=meta_title,
        meta_desc=meta_desc,
        meta_keywords=meta_keywords,
        hero_title_html=(
            "How to Become a SOC Analyst in Malaysia:<br>"
            "<em>Skills, Certifications and Career Roadmap</em>"
        ),
        hero_crumb="SOC Analyst Malaysia",
        hero_meta="December 2026 · Cybersecurity Careers",
        body_html="\n        ".join(parts),
        toc_items=toc,
        cards_html=cards,
    )
    out = ROOT / "blog" / f"{SLUG}.html"
    out.write_text(html, encoding="utf-8", newline="\n")
    print("Wrote", out.relative_to(ROOT))


def _link_course(path: Path, label: str) -> None:
    if not path.exists():
        print(f"{path.name} missing; skipped course link")
        return
    html = path.read_text(encoding="utf-8")
    if f"/blog/{SLUG}" in html:
        print(f"{path.name} already links blog")
        return
    insert = (
        f'  <p class="body-text" style="margin-top:16px">'
        f'<a href="/blog/{SLUG}" style="color:var(--blue);font-weight:600;text-decoration:none">'
        f"{label}</a></p>\n"
    )
    faq = html.find('id="sec-faq"')
    if faq > 0:
        tag_end = html.find(">", faq) + 1
        path.write_text(html[:tag_end] + "\n" + insert + html[tag_end:], encoding="utf-8")
        print(f"Linked blog from {path.relative_to(ROOT)}")
        return
    print(f"{path.name} FAQ marker not found; skipped course link")


def wire_site() -> None:
    nav_path = ROOT / "scripts" / "site_nav.py"
    nav = nav_path.read_text(encoding="utf-8")
    if f"/blog/{SLUG}" not in nav:
        marker = (
            '            (\n'
            '                "CEH vs CompTIA Security+",\n'
            '                "/blog/ceh-vs-comptia-security-plus",\n'
            "            ),\n"
        )
        addition = (
            marker
            + '            (\n'
            '                "Become a SOC Analyst in Malaysia",\n'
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
        inj_marker = '    "blog/ceh-vs-comptia-security-plus.html",\n'
        if inj_marker not in inj:
            raise SystemExit("inject marker not found")
        inject_path.write_text(inj.replace(inj_marker, inj_marker + inj_entry), encoding="utf-8")
        print("Updated inject_addons_nav.py")
    else:
        print("inject_addons_nav.py already wired")

    blog_hub = ROOT / "blog.html"
    hub = blog_hub.read_text(encoding="utf-8")
    if f"/blog/{SLUG}" not in hub:
        card_marker = '      <a class="card" href="/blog/ceh-vs-comptia-security-plus">'
        new_card = (
            f'      <a class="card" href="/blog/{SLUG}">\n'
            "        <h3>Become a SOC Analyst in Malaysia</h3>\n"
            "        <p>Skills, certifications, SIEM tools and a practical SOC career roadmap for Malaysia.</p>\n"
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

    _link_course(
        ROOT / "courses" / "certified-soc-analyst-csa.html",
        "How to Become a SOC Analyst in Malaysia →",
    )
    _link_course(
        ROOT / "courses" / "comptia-security-plus.html",
        "How to Become a SOC Analyst in Malaysia →",
    )
    _link_course(
        ROOT / "courses" / "comptia-cysa-plus.html",
        "How to Become a SOC Analyst in Malaysia →",
    )


def main() -> None:
    wire_site()
    build_page()
    subprocess.check_call([sys.executable, str(ROOT / "scripts" / "inject_addons_nav.py")])


if __name__ == "__main__":
    main()
