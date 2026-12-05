# -*- coding: utf-8 -*-
"""Generate CEH vs CompTIA Security+ blog and wire nav/hub/sitemap/course links."""
from __future__ import annotations

import html as html_lib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from site_nav import NAV_ASSET_TAGS, render_site_nav, render_whatsapp_float  # noqa: E402

SITE = "https://www.nexpertsacademy.com"
SLUG = "ceh-vs-comptia-security-plus"
IMG = f"/image/blog/{SLUG}"
OG_IMAGE = f"{SITE}{IMG}/image1.jpg"
CEH_COURSE = "/ceh"
SECPLUS_COURSE = "/courses/comptia-security-plus"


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


def figure(src: str, alt: str) -> str:
    return (
        f'<figure class="blog-figure"><img src="{src}" alt="{html_lib.escape(alt, quote=True)}" '
        'loading="lazy" width="720" height="405"></figure>'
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
  <p style="margin-top:2rem"><a href="/contact-us#enquire" style="color:var(--blue);font-weight:700">Enquire about CEH or CompTIA Security+ training →</a></p>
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
    meta_title = "CEH vs CompTIA Security+: Which Certification Should You Choose?"
    meta_desc = (
        "Compare CEH vs CompTIA Security+ by skills, exam format, costs and career "
        "opportunities. Find the right cybersecurity certification for your goals."
    )
    meta_keywords = (
        "CEH vs CompTIA Security+, CEH vs Security+, CEH certification, "
        "CompTIA Security+ certification, Certified Ethical Hacker, CEH exam, "
        "CEH certification price, CEH course fees, CompTIA Security+ exam cost Malaysia, "
        "Ethical hacking certification, Cybersecurity certification Malaysia"
    )

    toc = [
        ("what-is-security-plus", "What Is CompTIA Security+?"),
        ("what-is-ceh", "What Is EC-Council CEH?"),
        ("key-differences", "CEH vs CompTIA Security+: Key Differences"),
        ("exam-structure", "Differences in Exam Structure"),
        ("what-you-learn", "What Will You Learn?"),
        ("beginners", "Which Is Better for Beginners?"),
        ("jobs", "Which Is Better for Different Jobs?"),
        ("costs", "Exam Cost and Course Fees in Malaysia"),
        ("both", "Can You Take Both?"),
        ("which-to-choose", "Which Certification Should You Choose?"),
        ("faq", "Frequently Asked Questions"),
        ("next-steps", "Start with Nexperts Academy"),
    ]

    parts: list[str] = []
    parts.append(
        "<p>Choosing the right cybersecurity certification can be difficult, especially when multiple "
        "certifications cover related security concepts but prepare you for different responsibilities.</p>"
    )
    parts.append(
        "<p>Two popular options are "
        f'<a href="{CEH_COURSE}">EC-Council Certified Ethical Hacker (CEH)</a> and '
        f'<a href="{SECPLUS_COURSE}">CompTIA Security+</a>. Both help professionals develop cybersecurity '
        "knowledge, but their focus, examination structure and intended career applications are different.</p>"
    )
    parts.append(
        "<p>CompTIA Security+ focuses on broad cybersecurity knowledge, including security operations, "
        "threats, vulnerabilities, security architecture and risk management. CEH focuses specifically on "
        "ethical hacking, attack techniques, vulnerability assessment and understanding how attackers "
        "identify and exploit weaknesses.</p>"
    )
    parts.append(
        "<p>So, which certification should you choose? The answer depends on your existing IT knowledge, "
        "career interests and the type of cybersecurity work you want to pursue.</p>"
    )
    parts.append(
        "<p>This guide compares <strong>CEH vs CompTIA Security+</strong> across syllabus, examination "
        "formats, prerequisites, practical skills, costs and career opportunities to help you make an "
        "informed decision.</p>"
    )
    parts.append(
        figure(
            f"{IMG}/image1.jpg",
            "CEH vs CompTIA Security+ comparison: defensive cybersecurity foundation versus ethical hacking specialisation",
        )
    )

    parts.append('<h2 id="what-is-security-plus">What Is CompTIA Security+?</h2>')
    parts.append(
        "<p>CompTIA Security+ is a cybersecurity certification that validates foundational security skills "
        "across different areas of information security. It helps candidates understand how organisations "
        "identify threats, protect infrastructure, manage security operations and respond to incidents.</p>"
    )
    parts.append("<p>The certification covers a broad range of cybersecurity topics, including:</p>")
    parts.append(
        "<ul>"
        "<li>General security concepts and controls</li>"
        "<li>Threats, vulnerabilities and attacks</li>"
        "<li>Security architecture</li>"
        "<li>Security operations</li>"
        "<li>Identity and access management</li>"
        "<li>Incident response</li>"
        "<li>Security programme management</li>"
        "<li>Governance, risk and compliance</li>"
        "</ul>"
    )
    parts.append(
        "<p>The current Security+ V8 examination is <strong>SY0-801</strong>. It includes updated coverage of "
        "security risks associated with artificial intelligence, along with modern cloud, hybrid and "
        "enterprise security environments.</p>"
    )
    parts.append(
        "<p>Security+ is particularly relevant to IT professionals who want to develop broad security "
        "knowledge before moving into dedicated cybersecurity responsibilities.</p>"
    )

    parts.append('<h2 id="what-is-ceh">What Is EC-Council Certified Ethical Hacker (CEH)?</h2>')
    parts.append(
        "<p>Certified Ethical Hacker (CEH) is a professional cybersecurity certification offered by "
        "EC-Council. It focuses on understanding how attackers identify weaknesses in systems and how "
        "security professionals can use ethical hacking methods to assess and improve security.</p>"
    )
    parts.append(
        "<p>The programme introduces the techniques, methodologies and tools used in authorised security "
        "assessments. Major learning areas include:</p>"
    )
    parts.append(
        "<ul>"
        "<li>Footprinting and reconnaissance</li>"
        "<li>Network scanning and enumeration</li>"
        "<li>Vulnerability analysis</li>"
        "<li>System hacking</li>"
        "<li>Malware threats</li>"
        "<li>Social engineering</li>"
        "<li>Network and wireless security</li>"
        "<li>Web server and web application security</li>"
        "<li>Cloud security</li>"
        "<li>Cryptography</li>"
        "</ul>"
    )
    parts.append(
        "<p>EC-Council’s current CEH programme also includes practical cyber-range learning and AI-related "
        "ethical hacking content. CEH is especially relevant to people interested in penetration testing, "
        "vulnerability assessment and offensive security.</p>"
    )

    parts.append('<h2 id="key-differences">CEH vs CompTIA Security+: Key Differences</h2>')
    parts.append(
        "<p>Although both certifications belong to the cybersecurity field, they focus on different "
        "professional skill areas.</p>"
    )
    parts.append(
        table_html(
            ["Comparison", "CompTIA Security+", "EC-Council CEH"],
            [
                ["Certification provider", "CompTIA", "EC-Council"],
                ["Main focus", "Broad cybersecurity knowledge", "Ethical hacking and offensive security"],
                [
                    "Learning approach",
                    "Security concepts, operations and defensive controls",
                    "Reconnaissance, attack techniques and vulnerability assessment",
                ],
                [
                    "Technical emphasis",
                    "Security administration and operational defence",
                    "Ethical hacking methodologies",
                ],
                [
                    "Examination",
                    "Multiple-choice and performance-based questions",
                    "Knowledge-based multiple-choice examination",
                ],
                ["Current exam", "SY0-801 V8", "CEH knowledge examination"],
                [
                    "Practical assessment",
                    "Performance-based questions within the exam",
                    "Optional separate CEH Practical examination",
                ],
                [
                    "Suitable audience",
                    "IT and security professionals building broad security skills",
                    "Professionals interested in ethical hacking",
                ],
                [
                    "Career direction",
                    "Security operations, administration and security analysis",
                    "Ethical hacking, penetration testing and vulnerability assessment",
                ],
            ],
        )
    )
    parts.append(
        "<p>The main distinction is that Security+ provides a broader foundation in cybersecurity, while "
        "CEH concentrates more deeply on ethical hacking methods. Neither certification automatically "
        "replaces the skills taught by the other.</p>"
    )

    parts.append('<h2 id="exam-structure">CEH vs Security+: Differences in Exam Structure</h2>')
    parts.append(
        "<p>Understanding the exam format is important when comparing CEH certification and CompTIA Security+.</p>"
    )
    parts.append("<h3>CompTIA Security+ Exam Format</h3>")
    parts.append(
        "<p>The current CompTIA Security+ SY0-801 V8 examination has the following structure:</p>"
    )
    parts.append(
        table_html(
            ["Exam detail", "Information"],
            [
                ["Exam code", "SY0-801"],
                ["Version", "V8"],
                ["Maximum questions", "90"],
                ["Exam duration", "90 minutes"],
                ["Question types", "Multiple-choice and performance-based"],
                ["Passing score", "750 out of 900"],
                [
                    "Recommended experience",
                    "Two years as a security administrator with hands-on experience",
                ],
            ],
        )
    )
    parts.append(
        "<p>Security+ includes performance-based questions that assess how candidates apply security "
        "knowledge to practical situations.</p>"
    )
    parts.append("<h3>CEH Certification Exam Format</h3>")
    parts.append(
        table_html(
            ["Exam detail", "Information"],
            [
                ["Certification", "Certified Ethical Hacker"],
                ["Exam format", "Multiple-choice"],
                ["Number of questions", "125"],
                ["Exam duration", "4 hours"],
                ["Examination provider", "EC-Council"],
                ["Exam delivery", "Check current EC-Council booking arrangements"],
            ],
        )
    )
    parts.append(
        "<p>Candidates who pass the knowledge examination earn the CEH certification. EC-Council also "
        "offers a separate optional CEH Practical examination with 20 practical challenges over six hours "
        "in a cyber-range environment. Candidates who pass both assessments can earn the CEH Master "
        "designation.</p>"
    )
    parts.append(
        '<div class="tip"><strong>Important:</strong> The standard CEH knowledge examination and the '
        "optional practical examination are separate assessments.</div>"
    )
    parts.append(
        figure(
            f"{IMG}/image2.jpg",
            "Cybersecurity certification exam preparation workspace with study materials and practice questions",
        )
    )

    parts.append('<h2 id="what-you-learn">CEH vs Security+: What Will You Learn?</h2>')
    parts.append("<h3>What Does CompTIA Security+ Cover?</h3>")
    parts.append("<p>CompTIA Security+ SY0-801 V8 covers five major domains.</p>")
    parts.append(
        table_html(
            ["Security+ domain", "Exam weighting"],
            [
                ["General Security Concepts", "16%"],
                ["Threats, Vulnerabilities, and Attacks", "24%"],
                ["Security Architecture", "19%"],
                ["Security Operations", "27%"],
                ["Security Program Management and Oversight", "14%"],
            ],
        )
    )
    parts.append(
        "<p>Candidates learn how to identify security risks, understand threats, assess security "
        "architecture and support organisational security operations. Key areas include security concepts "
        "and controls, threats and vulnerabilities, security architecture, security operations, and "
        "security programme management.</p>"
    )
    parts.append(
        "<p>The current V8 objectives also include AI-related threats, including prompt injection, model "
        "manipulation and poisoning, as well as AI-supported security automation.</p>"
    )
    parts.append("<h3>What Does CEH Cover?</h3>")
    parts.append(
        "<p>CEH focuses more directly on the techniques used during authorised ethical hacking activities:</p>"
    )
    parts.append(
        "<ul>"
        "<li><strong>Footprinting and reconnaissance</strong> — gather information during an authorised assessment</li>"
        "<li><strong>Scanning networks</strong> — identify systems, services and potential weaknesses</li>"
        "<li><strong>Enumeration and vulnerability analysis</strong> — evaluate exposed information and risks</li>"
        "<li><strong>System and web application security</strong> — explore weaknesses affecting OS, web servers and apps</li>"
        "<li><strong>Social engineering and malware threats</strong> — understand common attack methods and mitigations</li>"
        "<li><strong>Wireless, mobile and cloud security</strong> — assess emerging technology environments</li>"
        "</ul>"
    )
    parts.append(
        "<p>CEH has a stronger emphasis on ethical hacking methodologies and practical security assessment.</p>"
    )

    parts.append('<h2 id="beginners">CEH vs Security+: Which Certification Is Better for Beginners?</h2>')
    parts.append(
        "<p>This depends on what you mean by beginner. Someone completely new to IT may need networking, "
        "operating systems and basic security principles before attempting either certification.</p>"
    )
    parts.append("<h3>Security+ for Building Broad Cybersecurity Knowledge</h3>")
    parts.append(
        "<p>Security+ is a useful option for individuals who want to understand several areas of "
        "cybersecurity before choosing a specialisation. It is particularly relevant to:</p>"
    )
    parts.append(
        "<ul>"
        "<li>IT support professionals</li>"
        "<li>Network administrators</li>"
        "<li>System administrators</li>"
        "<li>Aspiring security analysts</li>"
        "<li>Professionals interested in security operations</li>"
        "<li>Individuals moving from general IT into cybersecurity</li>"
        "</ul>"
    )
    parts.append(
        "<p>CompTIA recommends two years of hands-on security administration experience for its current "
        "examination. This is recommended experience, not a mandatory previous-certification requirement.</p>"
    )
    parts.append("<h3>CEH for Learning Ethical Hacking</h3>")
    parts.append(
        "<p>CEH is more appropriate for candidates whose primary interest is understanding how systems "
        "can be assessed for security weaknesses. It is relevant to:</p>"
    )
    parts.append(
        "<ul>"
        "<li>Aspiring ethical hackers</li>"
        "<li>Penetration testing candidates</li>"
        "<li>Vulnerability assessment professionals</li>"
        "<li>Security analysts interested in offensive security</li>"
        "<li>IT professionals looking to specialise in ethical hacking</li>"
        "</ul>"
    )
    parts.append(
        "<p>EC-Council provides an official-training route that does not require previous cybersecurity "
        "experience. Candidates applying to take the examination without official training must meet "
        "EC-Council’s separate experience and eligibility requirements.</p>"
    )

    parts.append('<h2 id="jobs">CEH vs CompTIA Security+: Which Is Better for Different Cybersecurity Jobs?</h2>')
    parts.append(
        "<p>Your preferred career direction is one of the most useful ways to decide between these certifications.</p>"
    )
    parts.append(
        table_html(
            ["Career interest", "More relevant certification", "Why"],
            [
                ["Security operations", "Security+", "Covers security monitoring, operations and incident response"],
                ["Security administration", "Security+", "Develops broad security administration knowledge"],
                ["Junior security analyst", "Security+", "Builds foundational knowledge across security domains"],
                ["Ethical hacking", "CEH", "Focuses on ethical hacking methodologies"],
                ["Penetration testing", "CEH", "More directly aligned with authorised security assessments"],
                ["Vulnerability assessment", "CEH", "Covers vulnerability identification and assessment"],
                ["General IT security", "Security+", "Covers multiple areas of cybersecurity"],
                ["Offensive security specialisation", "CEH", "Focuses on attacker techniques and security testing"],
            ],
        )
    )
    parts.append(
        "<p>These are suggested learning alignments, not guaranteed employment outcomes. Employers may "
        "require additional experience, practical skills and other certifications.</p>"
    )
    parts.append(
        figure(
            f"{IMG}/image3.jpg",
            "Cybersecurity career pathway fork between security operations and ethical hacking specialisation",
        )
    )

    parts.append('<h2 id="costs">CEH vs Security+: Exam Cost and Course Fees in Malaysia</h2>')
    parts.append(
        "<p>Cost is another important consideration. The total amount you spend can include more than "
        "the examination voucher.</p>"
    )
    parts.append("<h3>CompTIA Security+ Costs</h3>")
    parts.append("<p>When planning for CompTIA Security+, consider:</p>")
    parts.append(
        "<ul>"
        "<li>Examination voucher</li>"
        "<li>Training course fee</li>"
        "<li>Study materials</li>"
        "<li>Practice examinations</li>"
        "<li>Optional retake packages</li>"
        "<li>Applicable taxes and regional charges</li>"
        "</ul>"
    )
    parts.append(
        "<p>The Security+ examination voucher price depends on the country and purchasing option. Check "
        "the current CompTIA store price before booking.</p>"
    )
    parts.append("<h3>CEH Certification Costs</h3>")
    parts.append("<p>For CEH, consider:</p>")
    parts.append(
        "<ul>"
        "<li>Official training fee, where applicable</li>"
        "<li>EC-Council examination voucher</li>"
        "<li>Practical examination fee, if pursuing CEH Master</li>"
        "<li>Training materials</li>"
        "<li>Cyber-range or lab access, depending on package</li>"
        "<li>Retake and other applicable costs</li>"
        "</ul>"
    )
    parts.append(
        "<p>The CEH practical examination is an additional assessment and should not automatically be "
        "assumed to be included in the standard knowledge-examination package.</p>"
    )
    parts.append("<h3>Comparing Course Fees in Malaysia</h3>")
    parts.append(
        "<p>When comparing CEH course fees and CompTIA Security+ exam costs in Malaysia, ask training "
        "providers for a complete quotation. Check whether the package includes instructor-led training, "
        "official courseware, practical lab access, examination voucher, mock examinations, post-training "
        "support and applicable taxes.</p>"
    )
    parts.append(
        "<p>Do not compare two course prices without checking what is included in each package. For the "
        "latest training options, explore "
        f'<a href="{CEH_COURSE}">CEH certification training</a> and '
        f'<a href="{SECPLUS_COURSE}">CompTIA Security+ training</a> at Nexperts Academy.</p>'
    )

    parts.append('<h2 id="both">Can You Take Both CEH and CompTIA Security+?</h2>')
    parts.append(
        "<p>Yes. CEH and CompTIA Security+ are complementary certifications. Security+ develops broader "
        "cybersecurity knowledge, while CEH provides a more focused understanding of ethical hacking.</p>"
    )
    parts.append("<p>A possible learning progression is:</p>")
    parts.append(
        "<ol>"
        "<li><strong>Build IT and networking foundations</strong> — operating systems, networking, IP addressing, protocols and basic system administration.</li>"
        "<li><strong>Develop broad cybersecurity knowledge</strong> — security concepts, threats, vulnerabilities, access control, architecture and incident response.</li>"
        "<li><strong>Choose a specialisation</strong> — defensive security and security operations, or vulnerability assessment and ethical hacking with CEH.</li>"
        "<li><strong>Develop practical experience</strong> — authorised labs, security exercises, defensive investigations or practical assessment scenarios.</li>"
        "</ol>"
    )
    parts.append(
        "<p>You do not have to earn both certifications. Choose the learning path that is relevant to "
        "your career goals.</p>"
    )

    parts.append('<h2 id="which-to-choose">Which Cybersecurity Certification Should You Choose?</h2>')
    parts.append(
        "<p>There is no universally better certification between CEH and CompTIA Security+. The "
        "appropriate choice depends on the knowledge and skills you want to develop.</p>"
    )
    parts.append("<h3>Choose CompTIA Security+ if:</h3>")
    parts.append(
        "<ul>"
        "<li>You want broad cybersecurity knowledge</li>"
        "<li>You are moving from IT support or system administration into security</li>"
        "<li>You are interested in security operations</li>"
        "<li>You want to understand security controls, architecture and risk management</li>"
        "<li>You want a foundation before choosing a specialised cybersecurity area</li>"
        "</ul>"
    )
    parts.append("<h3>Choose CEH if:</h3>")
    parts.append(
        "<ul>"
        "<li>You are interested in ethical hacking</li>"
        "<li>You want to understand how attackers identify and exploit weaknesses</li>"
        "<li>You are interested in penetration testing and vulnerability assessment</li>"
        "<li>You want to develop knowledge of offensive security methodologies</li>"
        "<li>You want to pursue a dedicated ethical hacking learning path</li>"
        "</ul>"
    )
    parts.append(
        "<p>Before registering, review the current examination objectives and confirm that your chosen "
        "training programme prepares you for the examination version you intend to take.</p>"
    )

    parts.append('<h2 id="faq">Frequently Asked Questions</h2>')
    parts.append(
        faq_block(
            [
                (
                    "Is CEH better than CompTIA Security+?",
                    "Neither certification is universally better. CEH focuses on ethical hacking and "
                    "vulnerability assessment, whereas CompTIA Security+ covers broader cybersecurity "
                    "concepts, architecture, operations and risk management. The right choice depends on "
                    "your career direction.",
                ),
                (
                    "Is CompTIA Security+ harder than CEH?",
                    "The difficulty depends on your background and preparation. Security+ includes broad "
                    "security topics and performance-based questions. CEH has a longer knowledge "
                    "examination focused on ethical hacking concepts and offers a separate practical "
                    "examination. Exam duration alone does not determine difficulty.",
                ),
                (
                    "Is CEH an entry-level cybersecurity certification?",
                    "CEH is a specialised ethical hacking certification rather than a general "
                    "introductory security credential. EC-Council’s official training route allows "
                    "candidates from different experience levels to attend, but ethical hacking concepts "
                    "and IT fundamentals can make preparation easier.",
                ),
                (
                    "Is CompTIA Security+ suitable for beginners?",
                    "It can be a suitable certification for people building cybersecurity knowledge, "
                    "particularly those with an IT or networking background. CompTIA recommends two years "
                    "of hands-on experience as a security administrator, although this is recommended "
                    "experience rather than a mandatory prior certification.",
                ),
                (
                    "What is the current CompTIA Security+ exam code?",
                    "The current Security+ V8 examination is SY0-801. Candidates should use study "
                    "materials aligned with the exam code they intend to take and check CompTIA’s "
                    "official exam objectives before registering.",
                ),
                (
                    "How many questions are in the CEH examination?",
                    "The EC-Council CEH knowledge examination contains 125 multiple-choice questions and "
                    "lasts four hours. The optional CEH Practical examination is separate and contains "
                    "20 challenges over six hours.",
                ),
                (
                    "Is the CEH Practical exam compulsory?",
                    "No. Candidates who pass the CEH knowledge examination receive the CEH certification. "
                    "Passing both the knowledge examination and CEH Practical examination is required for "
                    "the CEH Master designation.",
                ),
                (
                    "How much does CompTIA Security+ cost in Malaysia?",
                    "The total cost depends on the examination voucher, training package, study materials "
                    "and any additional services. Check the latest local voucher price and request a "
                    "detailed quotation from your training provider.",
                ),
                (
                    "How much does CEH certification training cost in Malaysia?",
                    "CEH course fees depend on the training provider and package inclusions. Ask whether "
                    "the fee includes official courseware, labs, examination vouchers, practical "
                    "assessments and applicable taxes. See also our "
                    '<a href="/blog/ceh-certification-cost-malaysia">CEH certification cost guide</a>.',
                ),
                (
                    "Can I take CEH after CompTIA Security+?",
                    "Yes. Security+ can help build a broader cybersecurity foundation before you "
                    "specialise in ethical hacking. However, CompTIA Security+ is not a formal "
                    "prerequisite for CEH.",
                ),
                (
                    "Which certification is more suitable for a SOC analyst?",
                    "Security+ is more directly aligned with broad security operations, incident response "
                    "and security administration knowledge. CEH may be useful as an additional "
                    "specialisation for analysts who want to understand attacker methods and vulnerability "
                    "assessment.",
                ),
            ]
        )
    )

    parts.append('<h2 id="next-steps">Start Your Cybersecurity Certification Journey with Nexperts Academy</h2>')
    parts.append(
        "<p>Choosing between CEH and CompTIA Security+ is an important step in planning your "
        "cybersecurity career.</p>"
    )
    parts.append(
        "<p>If you want to develop broad security knowledge, CompTIA Security+ provides coverage across "
        "security operations, architecture, threats and organisational risk. If you are more interested "
        "in ethical hacking, vulnerability assessment and penetration testing, CEH offers a more "
        "specialised learning path.</p>"
    )
    parts.append(
        "<p>Nexperts Academy provides cybersecurity certification training options for professionals "
        "with different learning goals. Explore the available programmes:</p>"
    )
    parts.append(
        "<ul>"
        f'<li><a href="{CEH_COURSE}">EC-Council Certified Ethical Hacker (CEH) Training</a></li>'
        f'<li><a href="{SECPLUS_COURSE}">CompTIA Security+ Certification Training</a></li>'
        "</ul>"
    )
    parts.append(
        "<p>Compare the course syllabus, training format, examination arrangements and fees before "
        "choosing the programme that matches your career objectives.</p>"
    )
    parts.append(
        "<p><strong>Ready to choose your cybersecurity certification?</strong> "
        '<a href="/contact-us#enquire">Contact Nexperts Academy</a> to enquire about the available CEH '
        "and CompTIA Security+ training schedules in Malaysia.</p>"
    )

    cards = f"""      <a class="card" href="{CEH_COURSE}">
        <h3>CEH Certification Training</h3>
        <p>Instructor-led Certified Ethical Hacker preparation with practical cyber-range learning.</p>
        <span class="card-link">Learn more →</span>
      </a>
      <a class="card" href="{SECPLUS_COURSE}">
        <h3>CompTIA Security+ Training</h3>
        <p>Build broad cybersecurity foundations across operations, architecture, threats and risk.</p>
        <span class="card-link">Learn more →</span>
      </a>
      <a class="card" href="/blog/ceh-certification-cost-malaysia">
        <h3>CEH Cost Guide Malaysia</h3>
        <p>Understand voucher, training package and budget planning for CEH in Malaysia.</p>
        <span class="card-link">Learn more →</span>
      </a>"""

    html = page_shell(
        meta_title=meta_title,
        meta_desc=meta_desc,
        meta_keywords=meta_keywords,
        hero_title_html="CEH vs CompTIA Security+:<br><em>Which Certification Should You Choose?</em>",
        hero_crumb="CEH vs Security+",
        hero_meta="March 2026 · Cybersecurity Certifications",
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
            '                "ISC2 CC Exam Guide 2026",\n'
            '                "/blog/isc2-cc-exam-guide",\n'
            "            ),\n"
        )
        addition = (
            marker
            + '            (\n'
            '                "CEH vs CompTIA Security+",\n'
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
        inj_marker = '    "blog/isc2-cc-exam-guide.html",\n'
        if inj_marker not in inj:
            raise SystemExit("inject marker not found")
        inject_path.write_text(inj.replace(inj_marker, inj_marker + inj_entry), encoding="utf-8")
        print("Updated inject_addons_nav.py")
    else:
        print("inject_addons_nav.py already wired")

    blog_hub = ROOT / "blog.html"
    hub = blog_hub.read_text(encoding="utf-8")
    if f"/blog/{SLUG}" not in hub:
        card_marker = '      <a class="card" href="/blog/isc2-cc-exam-guide">'
        new_card = (
            f'      <a class="card" href="/blog/{SLUG}">\n'
            "        <h3>CEH vs CompTIA Security+</h3>\n"
            "        <p>Compare skills, exam formats, costs and careers to choose the right cybersecurity cert.</p>\n"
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
        ROOT / "ceh.html",
        "Compare CEH vs CompTIA Security+ →",
    )
    _link_course(
        ROOT / "courses" / "comptia-security-plus.html",
        "Compare CEH vs CompTIA Security+ →",
    )


def main() -> None:
    for name in ("image1.jpg", "image2.jpg", "image3.jpg"):
        path = ROOT / "image" / "blog" / SLUG / name
        if not path.exists():
            raise SystemExit(f"Missing featured image: {path.relative_to(ROOT)}")
    wire_site()
    build_page()
    subprocess.check_call([sys.executable, str(ROOT / "scripts" / "inject_addons_nav.py")])


if __name__ == "__main__":
    main()
