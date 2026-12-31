# -*- coding: utf-8 -*-
"""Generate How to Choose a Power BI Course in Malaysia blog and wire sitewide."""
from __future__ import annotations

import html as html_lib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from site_nav import NAV_ASSET_TAGS, render_site_nav, render_whatsapp_float  # noqa: E402

SITE = "https://www.nexpertsacademy.com"
SLUG = "how-to-choose-power-bi-course-malaysia"
IMG = f"/image/blog/{SLUG}"
OG_IMAGE = f"{SITE}{IMG}/image1.jpg"
C_PL300 = "/courses/pl-300"
C_EXCEL = "/courses/excel-basic"
C_SQL = "/courses/sql-for-data-professionals"
C_ANALYST = "/blog/how-to-become-a-data-analyst-in-malaysia"


def esc(s: str) -> str:
    return html_lib.escape(s, quote=False)


def table_html(headers: list[str], rows: list[list[str]]) -> str:
    th = "".join(f'<th scope="col">{esc(h)}</th>' for h in headers)
    body = []
    for row in rows:
        tds = "".join(f"<td>{esc(c)}</td>" for c in row)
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


def ul(items: list[str]) -> str:
    return "<ul>" + "".join(f"<li>{esc(i)}</li>" for i in items) + "</ul>"


def p(text: str) -> str:
    return f"<p>{esc(text)}</p>"


def p_html(text: str) -> str:
    return f"<p>{text}</p>"


def a(href: str, label: str) -> str:
    return f'<a href="{href}" style="color:var(--blue);font-weight:600">{esc(label)}</a>'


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
  <p style="margin-top:2rem"><a href="/contact#enquire" style="color:var(--blue);font-weight:700">Enquire about Power BI training →</a></p>
</section>
<footer>
  <p>© Nexperts Academy Sdn Bhd · <a href="/">Home</a> · <a href="/blog">Blog</a> · <a href="/privacy-policy">Privacy</a></p>
</footer>
<script src="/js/site-nav-mobile.js" defer></script>
{render_whatsapp_float()}
</body>
</html>
"""


def build_page() -> None:
    meta_title = "How to Choose a Power BI Course in Malaysia | Fees, PL-300 and HRDC"
    meta_desc = (
        "Compare Power BI course options in Malaysia, including fees, PL-300 preparation, "
        "online and classroom delivery, HRDC requirements, beginner pathways, and certificates."
    )
    toc = [
        ("takeaways", "Key takeaways"),
        ("course-types", "Which type of Power BI course is right for you?"),
        ("syllabus", "What should a practical Power BI course teach?"),
        ("formats", "How to compare the learning formats"),
        ("pl300", "What is PL-300 certification?"),
        ("cost", "How much does a Power BI course cost in Malaysia?"),
        ("hrdc", "Is the Power BI course HRDC claimable?"),
        ("delivery", "Online or classroom Power BI training?"),
        ("beginners", "What should beginners learn before PL-300?"),
        ("providers", "How to compare Power BI training providers in Malaysia"),
        ("who", "Who should take Power BI training?"),
        ("checklist", "Final checklist before enrolling"),
        ("faq", "Frequently asked questions"),
    ]
    parts: list[str] = []
    parts.append(
        p(
            "Choosing a Power BI course in Malaysia depends on your goal. You may want to create better "
            "dashboards at work, replace manual Excel reporting, prepare for the Microsoft PL-300 examination, "
            "or train an entire corporate team."
        )
    )
    parts.append(
        p(
            "These goals require different course formats. A short Power BI Desktop class is not the same as a "
            "certification programme. An online beginner course is not the same as an onsite corporate workshop. "
            "This guide explains how to compare the options before you register."
        )
    )
    parts.append(
        figure(
            f"{IMG}/image1.jpg",
            "Laptop showing a business intelligence dashboard with charts, used when comparing Power BI course options",
        )
    )
    parts.append('<h2 id="takeaways">Key takeaways</h2>')
    parts.append(
        ul(
            [
                "Choose a course based on your outcome: workplace reporting, beginner learning, or PL-300 exam preparation.",
                "Compare the complete fee, including SST, materials, practical work, support, and the Microsoft exam fee.",
                "Check whether the course teaches Power Query, data modelling, DAX, visualisation, Power BI Service, and security.",
                "HRDC-related eligibility depends on the exact provider, programme, employer, participant, and intake.",
                "A provider’s course-completion certificate is different from Microsoft’s Power BI Data Analyst Associate certification.",
            ]
        )
    )
    parts.append('<h2 id="course-types">Which type of Power BI course is right for you?</h2>')
    parts.append(p("The best course depends on your current skill level and the result you want after training."))
    parts.append(
        table_html(
            ["Course type", "Suitable for", "Main focus"],
            [
                [
                    "Power BI beginner course",
                    "New learners and Excel users",
                    "Desktop, data connections, simple reports, and dashboards",
                ],
                [
                    "Workplace Power BI course",
                    "Professionals who prepare reports",
                    "Power Query, modelling, visualisation, and business reporting",
                ],
                [
                    "PL-300 preparation course",
                    "Learners targeting Microsoft certification",
                    "Exam skills, DAX, modelling, Power BI Service, security, and practice",
                ],
                [
                    "Advanced Power BI course",
                    "Existing Power BI users",
                    "Advanced DAX, performance, governance, deployment, and enterprise reporting",
                ],
                [
                    "Corporate Power BI workshop",
                    "Teams and employers",
                    "Internal datasets, reporting processes, dashboards, and business use cases",
                ],
            ],
        )
    )
    parts.append(
        p(
            "Do not choose a long certification programme if you only need to build a few dashboards for work. "
            "Do not choose a short introduction if you need structured PL-300 preparation."
        )
    )
    parts.append('<h2 id="syllabus">What should a practical Power BI course teach?</h2>')
    parts.append(p("A useful course should cover the complete path from raw data to a usable report."))
    parts.append("<h3>Power BI Desktop and data connections</h3>")
    parts.append(
        p(
            "The course should show how to connect Power BI to common sources such as Excel, CSV files, "
            "SQL databases, SharePoint, and other business systems."
        )
    )
    parts.append("<h3>Power Query and data preparation</h3>")
    parts.append(
        p(
            "Power Query is used to clean and transform data before analysis. Look for exercises covering "
            "data types, missing values, duplicates, merge, append, filters, parameters, and refreshable transformations."
        )
    )
    parts.append("<h3>Data modelling</h3>")
    parts.append(
        p(
            "A good course should explain tables, relationships, cardinality, filter direction, date tables, "
            "and star-schema thinking. A dashboard can look attractive while still producing unreliable results "
            "if the underlying model is poorly designed."
        )
    )
    parts.append("<h3>DAX and calculations</h3>")
    parts.append(
        p(
            "DAX training should include measures, calculated columns, filter context, row context, CALCULATE, "
            "time intelligence, and common calculation patterns. Ask whether the course uses business examples "
            "rather than only isolated formulas."
        )
    )
    parts.append("<h3>Visualisation and dashboard design</h3>")
    parts.append(
        p(
            "Learners should practise choosing visuals, creating filters and slicers, using drill-through, "
            "applying themes, designing report navigation, and presenting insights to a specific audience."
        )
    )
    parts.append("<h3>Power BI Service and security</h3>")
    parts.append(
        p(
            "For professional use, the course should introduce publishing, workspaces, semantic models, refresh, "
            "sharing, permissions, and row-level security. These topics also matter for PL-300 preparation."
        )
    )
    parts.append(
        figure(
            f"{IMG}/image2.jpg",
            "Adult learners in a classroom following a trainer during a hands-on computer course",
        )
    )
    parts.append('<h2 id="formats">Power BI course Malaysia: how to compare the learning formats</h2>')
    parts.append("<h3>Short practical training</h3>")
    parts.append(
        p(
            "A short course can be suitable when your immediate goal is workplace reporting. It may cover "
            "Power BI Desktop, Power Query, basic modelling, dashboards, and introductory DAX in one or several days."
        )
    )
    parts.append("<p>Choose this format if you want to:</p>")
    parts.append(
        ul(
            [
                "Replace repetitive Excel reporting.",
                "Build dashboards for finance, HR, sales, or operations.",
                "Learn with an instructor instead of studying alone.",
                "Improve an existing reporting process.",
                "Decide whether to continue towards certification.",
            ]
        )
    )
    parts.append("<h3>PL-300 certification preparation</h3>")
    parts.append(
        p(
            "A PL-300 course is designed for learners who want structured preparation for the Microsoft Certified: "
            "Power BI Data Analyst Associate examination."
        )
    )
    parts.append("<p>A good preparation course should connect its lessons to the exam areas:</p>")
    parts.append(
        ul(
            [
                "Prepare the data.",
                "Model the data.",
                "Visualise and analyse the data.",
                "Manage and secure Power BI assets.",
            ]
        )
    )
    parts.append(
        p(
            "Look for scenario-based exercises, timed practice questions, mock exams, and review sessions. "
            "A course that only teaches dashboard design may not provide enough exam preparation."
        )
    )
    parts.append("<h3>Multi-level Power BI pathway</h3>")
    parts.append(
        p(
            "Some providers separate Power BI into beginner, intermediate, advanced, DAX, Power Query, visualisation, "
            "and certification courses. This can work well when you want a gradual learning path or need a longer "
            "programme for a team."
        )
    )
    parts.append(
        p(
            "Ask for the complete cost and time commitment. A pathway may be more expensive than a focused course, "
            "but it may include more practice, projects, and specialist modules."
        )
    )
    parts.append("<h3>Corporate Power BI training</h3>")
    parts.append(
        p(
            "Corporate training can be customised for finance, sales, HR, operations, supply chain, and management "
            "reporting. The best programmes use business-relevant examples and define the team’s reporting outcomes "
            "before training begins."
        )
    )
    parts.append(
        p(
            "For a corporate quotation, request the participant limit, delivery mode, duration, trainer profile, "
            "learning objectives, practical work, documentation, and post-course support."
        )
    )
    parts.append('<h2 id="pl300">What is PL-300 certification?</h2>')
    parts.append(
        p(
            "PL-300 is the Microsoft examination associated with the Microsoft Certified: Power BI Data Analyst "
            "Associate certification."
        )
    )
    parts.append(
        p(
            "The exam assesses whether a candidate can prepare data, model data, visualise and analyse information, "
            "and manage and secure Power BI environments."
        )
    )
    parts.append("<p>The main skill areas are:</p>")
    parts.append(
        ul(
            [
                "Prepare the data: Connect to sources, profile data, clean data, and transform it with Power Query.",
                "Model the data: Build relationships, configure a model, create calculations, and optimise performance.",
                "Visualise and analyse the data: Create reports, select suitable visuals, configure filters, and communicate insights.",
                "Manage and secure Power BI: Manage workspaces, semantic models, refresh, sharing, and security.",
            ]
        )
    )
    parts.append(
        p(
            "A training provider can prepare you for the exam and issue a course-completion certificate. "
            "The Microsoft certification is awarded by Microsoft after the candidate meets the requirements and passes PL-300."
        )
    )
    parts.append('<h2 id="cost">How much does a Power BI course cost in Malaysia?</h2>')
    parts.append(
        p(
            "Power BI course fees vary according to the duration, level, delivery format, trainer, practical work, "
            "and certification preparation."
        )
    )
    parts.append("<p>When comparing prices, check whether the fee includes:</p>")
    parts.append(
        ul(
            [
                "Instructor-led training.",
                "Course materials or courseware.",
                "Practical datasets.",
                "Power BI Desktop and Power BI Service exercises.",
                "Mock exams or practice questions.",
                "Post-course instructor support.",
                "A training-completion certificate.",
                "Corporate documentation.",
                "SST and other charges.",
            ]
        )
    )
    parts.append(
        p(
            "The Microsoft PL-300 examination fee is normally separate from the training fee. A provider’s completion "
            "certificate is also different from Microsoft’s professional certification."
        )
    )
    parts.append(
        p(
            "Ask each provider for the complete price in Malaysian ringgit. Confirm the training fee, SST, examination "
            "fee, materials, practical labs, mock exams, and support before comparing quotations."
        )
    )
    parts.append('<h2 id="hrdc">Is the Power BI course HRDC claimable?</h2>')
    parts.append(
        p(
            "Some Power BI courses may support HRDC-related employer claims. Eligibility depends on the exact provider, "
            "programme, employer, participant, documentation, and intake."
        )
    )
    parts.append("<p>Before registering, ask the provider to confirm:</p>")
    parts.append(
        ul(
            [
                "Whether the exact programme is eligible.",
                "Whether the claim is submitted by the employer or training provider.",
                "Which documents the employer must prepare.",
                "Whether the quoted fee includes SST.",
                "Whether attendance and schedule conditions apply.",
                "Whether the status applies to public, online, classroom, or onsite training.",
            ]
        )
    )
    parts.append(
        p(
            "Do not assume that every Power BI course or every intake has the same status. Request written confirmation "
            "for the exact course and date."
        )
    )
    parts.append('<h2 id="delivery">Online or classroom Power BI training?</h2>')
    parts.append("<h3>Online training</h3>")
    parts.append(
        p(
            "Live online training can work well when the instructor demonstrates the software and learners complete "
            "practical exercises during the session."
        )
    )
    parts.append("<p>Check whether the programme includes:</p>")
    parts.append(
        ul(
            [
                "Live instructor interaction.",
                "Class timings and time zone.",
                "Software installation guidance.",
                "Datasets or sandbox access.",
                "Screen demonstrations.",
                "Practical exercises.",
                "Mock exams.",
                "Post-course support.",
            ]
        )
    )
    parts.append(
        p(
            "Ask whether the course is live or recorded. A collection of recordings is different from instructor-led online training."
        )
    )
    parts.append("<h3>Classroom training</h3>")
    parts.append(
        p(
            "Classroom training can suit learners who prefer direct guidance and structured practice. It may also help "
            "corporate teams work through reporting examples with a trainer."
        )
    )
    parts.append(
        p(
            "Confirm the delivery location, class size, schedule, equipment, course materials, and whether the provider "
            "offers training in Kuala Lumpur or onsite at the company."
        )
    )
    parts.append("<h3>Hybrid training</h3>")
    parts.append(
        p(
            "Hybrid delivery may combine classroom sessions, virtual sessions, and post-course support. Ask how the "
            "practical work is completed and how learners receive feedback."
        )
    )
    parts.append('<h2 id="beginners">What should beginners learn before PL-300?</h2>')
    parts.append(
        p(
            "You do not need to be a software developer to learn Power BI. Basic Excel and reporting knowledge is useful "
            "because Power BI involves tables, formulas, filters, and business questions."
        )
    )
    parts.append("<p>A practical learning path is:</p>")
    parts.append(
        ul(
            [
                "Learn Excel tables, pivots, and basic formulas.",
                "Understand how business data is organised.",
                "Learn Power BI Desktop and data connections.",
                "Clean and transform data with Power Query.",
                "Build relationships and a simple data model.",
                "Create DAX measures and understand filter context.",
                "Design dashboards for a specific audience.",
                "Publish and manage reports in Power BI Service.",
                "Complete scenario-based exercises.",
                "Review PL-300 objectives and practise timed questions.",
            ]
        )
    )
    parts.append(
        p_html(
            "Learners without any data or reporting background may benefit from a beginner course before taking an "
            f"intensive certification programme. Useful starting points include {a(C_EXCEL, 'Excel basics')} and "
            f"{a(C_SQL, 'SQL for data professionals')}."
        )
    )
    parts.append(
        figure(
            f"{IMG}/image3.jpg",
            "Analytics dashboard graphic with charts over a Malaysia city skyline",
        )
    )
    parts.append('<h2 id="providers">How to compare Power BI training providers in Malaysia</h2>')
    parts.append("<p>Use this checklist before choosing a provider:</p>")
    parts.append(
        table_html(
            ["Comparison point", "Questions to ask"],
            [
                ["Course objective", "Is it for workplace reporting, beginners, or PL-300 preparation?"],
                ["Duration", "How many training hours and practice hours are included?"],
                ["Syllabus", "Does it cover Power Query, modelling, DAX, visualisation, Service, and security?"],
                ["Practical work", "Will I build dashboards using real datasets?"],
                ["Certification", "Is the certificate from the provider or Microsoft?"],
                ["Exam preparation", "Are mock exams and review sessions included?"],
                ["Delivery", "Is it live online, classroom, hybrid, or onsite?"],
                ["Price", "Are SST, materials, exam fees, and support included?"],
                ["Schedule", "Is the intake confirmed and are the class timings suitable?"],
                ["Trainer", "Does the instructor have relevant Power BI experience?"],
                ["HRDC", "Does the exact programme have confirmed claim documentation?"],
                ["Support", "Is post-course support or revision access available?"],
            ],
        )
    )
    parts.append(
        p(
            "Competitor training pages in Malaysia commonly highlight practical assignments, capstone projects, "
            "instructor-led delivery, visible prices, upcoming schedules, course pathways, reviews, corporate training, "
            "and explicit PL-300 objectives. These details make it easier for a buyer to compare programmes."
        )
    )
    parts.append('<h2 id="who">Who should take Power BI training?</h2>')
    parts.append("<p>Power BI training can be useful for:</p>")
    parts.append(
        ul(
            [
                "Business analysts.",
                "Data analysts.",
                "Finance and accounting professionals.",
                "HR and people-analytics teams.",
                "Sales and marketing teams.",
                "Operations managers.",
                "Reporting specialists.",
                "Excel power users.",
                "IT professionals moving into business intelligence.",
                "Corporate teams replacing manual reports.",
            ]
        )
    )
    parts.append(
        p(
            "The right format depends on your starting point. An Excel power user may be ready for an intensive PL-300 "
            "programme. A complete beginner may need more time with Power BI Desktop and data preparation. A corporate "
            "team may need custom dashboards based on internal data."
        )
    )
    parts.append('<h2 id="checklist">Final checklist before enrolling</h2>')
    parts.append("<p>Before paying for a Power BI course in Malaysia, confirm:</p>")
    parts.append(
        ul(
            [
                "The exact course objective.",
                "The full fee in Malaysian ringgit.",
                "Whether SST is included.",
                "Whether the PL-300 exam fee is separate.",
                "The course duration and total training hours.",
                "Online, classroom, or onsite delivery.",
                "The complete syllabus.",
                "Practical datasets and lab access.",
                "Mock exams and practice questions.",
                "Provider certificate versus Microsoft certification.",
                "Trainer details and learner support.",
                "HRDC documentation, if relevant.",
                "The next confirmed intake.",
            ]
        )
    )
    parts.append(
        p_html(
            "If you have decided that a focused PL-300 pathway is right for you, review the Nexperts Academy "
            f"{a(C_PL300, 'PL-300 Power BI training course')} for the current syllabus, delivery format, schedule, "
            "fee, and enrolment details."
        )
    )
    parts.append('<h2 id="faq">Frequently asked questions</h2>')
    parts.append('<div class="blog-faq">')
    faqs = [
        (
            "How much does Power BI training cost in Malaysia?",
            "The price depends on the course length, level, delivery format, practical work, instructor support, "
            "and certification preparation. Request a complete quotation that separates training fees, SST, materials, "
            "and the Microsoft examination fee.",
        ),
        (
            "Is PL-300 the same as a Power BI course?",
            "PL-300 is the Microsoft examination associated with the Microsoft Certified: Power BI Data Analyst Associate "
            "certification. A Power BI course may teach workplace reporting without preparing learners for the exam, so "
            "check the course objective and syllabus.",
        ),
        (
            "Does completing a Power BI course give me Microsoft certification?",
            "No. A provider may issue a course-completion certificate. Microsoft awards the Microsoft Certified: Power BI "
            "Data Analyst Associate certification after the candidate meets the requirements and passes the PL-300 examination.",
        ),
        (
            "Is online Power BI training effective?",
            "Live online training can be effective when it includes instructor interaction, practical labs, real datasets, "
            "demonstrations, feedback, and post-course support. Confirm whether the programme is live or recorded before registering.",
        ),
        (
            "Is Power BI training HRDC claimable?",
            "Some programmes may support HRDC-related employer claims. Confirm the status of the exact provider, programme, "
            "participant, and intake, and request the required documentation before booking.",
        ),
        (
            "Do I need Power BI experience before taking PL-300 training?",
            "Basic Excel and reporting knowledge can help, but the required background depends on the course. Ask whether "
            "the programme is beginner-friendly and whether it includes Power BI Desktop, Power Query, data modelling, and "
            "DAX from the beginning.",
        ),
    ]
    for q, ans in faqs:
        parts.append(f'<div class="faq-item"><p class="faq-q"><strong>{esc(q)}</strong></p>{p(ans)}</div>')
    parts.append("</div>")
    parts.append(p("Last reviewed: 30 December 2026"))
    parts.append(
        p_html(f"Related course: {a(C_PL300, 'PL-300 Power BI Training Malaysia')}")
    )

    cards = f"""      <a class="card" href="{C_PL300}">
        <h3>PL-300 Power BI Training</h3>
        <p>Review the current Power BI syllabus, delivery format, schedule, fee and enrolment details.</p>
        <span class="card-link">Learn more →</span>
      </a>
      <a class="card" href="{C_ANALYST}">
        <h3>Become a Data Analyst in Malaysia</h3>
        <p>Skills, tools, certifications, portfolio projects and a practical learning roadmap.</p>
        <span class="card-link">Learn more →</span>
      </a>
      <a class="card" href="{C_SQL}">
        <h3>SQL for Data Professionals</h3>
        <p>Query, join and summarise business data from relational databases with confidence.</p>
        <span class="card-link">Learn more →</span>
      </a>"""

    html = page_shell(
        meta_title=meta_title,
        meta_desc=meta_desc,
        hero_title_html="How to Choose a Power BI Course in Malaysia:<br><em>Fees, PL-300 and HRDC Guide</em>",
        hero_crumb="Power BI Course Guide",
        hero_meta="December 2026 · Data & Analytics Practice",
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
            '                "Become a DevOps Engineer in Malaysia",\n'
            '                "/blog/how-to-become-devops-engineer-malaysia",\n'
            "            ),\n"
        )
        addition = (
            marker
            + '            (\n'
            '                "Choose a Power BI Course in Malaysia",\n'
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
        inj_marker = '    "blog/how-to-become-devops-engineer-malaysia.html",\n'
        if inj_marker not in inj:
            raise SystemExit("inject marker not found")
        inject_path.write_text(inj.replace(inj_marker, inj_marker + inj_entry), encoding="utf-8")
        print("Updated inject_addons_nav.py")
    else:
        print("inject_addons_nav.py already wired")

    blog_hub = ROOT / "blog.html"
    hub = blog_hub.read_text(encoding="utf-8")
    if f"/blog/{SLUG}" not in hub:
        card_marker = '      <a class="card" href="/blog/unlocking-the-power-of-data-science-applications-and-challenges">'
        new_card = (
            f'      <a class="card" href="/blog/{SLUG}">\n'
            "        <h3>How to Choose a Power BI Course in Malaysia</h3>\n"
            "        <p>Compare fees, PL-300 preparation, delivery formats, HRDC checks and certificates.</p>\n"
            '        <span class="card-link">Learn more →</span>\n'
            "      </a>\n"
        )
        if card_marker not in hub:
            raise SystemExit("blog hub marker not found")
        blog_hub.write_text(hub.replace(card_marker, new_card + card_marker), encoding="utf-8")
        print("Updated blog.html")
    else:
        print("blog.html already wired")

    sitemap = ROOT / "sitemap.xml"
    sm = sitemap.read_text(encoding="utf-8")
    loc = f"{SITE}/blog/{SLUG}"
    if loc not in sm:
        marker = "  <url><loc>https://www.nexpertsacademy.com/blog/how-to-become-devops-engineer-malaysia</loc><changefreq>monthly</changefreq><priority>0.7</priority></url>\n"
        addition = (
            marker
            + f"  <url><loc>{loc}</loc><changefreq>monthly</changefreq><priority>0.7</priority></url>\n"
        )
        if marker not in sm:
            raise SystemExit("sitemap marker not found")
        sitemap.write_text(sm.replace(marker, addition, 1), encoding="utf-8")
        print("Updated sitemap.xml")
    else:
        print("sitemap.xml already wired")

    course = ROOT / "courses" / "pl-300.html"
    course_html = course.read_text(encoding="utf-8")
    course_marker = (
        'For career guidance, read <a href="/blog/how-to-become-a-data-analyst-in-malaysia" '
        'style="color:var(--blue);font-weight:600">how to become a data analyst in Malaysia</a>.'
    )
    course_add = (
        course_marker
        + '<br>To compare course options, read <a href="/blog/how-to-choose-power-bi-course-malaysia" '
        'style="color:var(--blue);font-weight:600">how to choose a Power BI course in Malaysia</a>.'
    )
    if SLUG not in course_html:
        if course_marker not in course_html:
            raise SystemExit("pl-300 related-article marker not found")
        course.write_text(course_html.replace(course_marker, course_add, 1), encoding="utf-8")
        print("Updated courses/pl-300.html")
    else:
        print("courses/pl-300.html already wired")


if __name__ == "__main__":
    wire_site()
    build_page()
