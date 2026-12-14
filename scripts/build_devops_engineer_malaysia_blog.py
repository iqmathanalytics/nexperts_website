# -*- coding: utf-8 -*-
"""Generate DevOps Engineer Malaysia career blog and wire nav/hub/sitemap/course links."""
from __future__ import annotations

import html as html_lib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from site_nav import NAV_ASSET_TAGS, render_site_nav, render_whatsapp_float  # noqa: E402

SITE = "https://www.nexpertsacademy.com"
SLUG = "how-to-become-devops-engineer-malaysia"
IMG = f"/image/blog/{SLUG}"
OG_IMAGE = f"{SITE}{IMG}/image1.jpg"

LINUX = "/courses/linux-administration"
CICD = "/courses/cicd-jenkins-gitlab"
CKA = "/courses/cka"
TERRAFORM = "/courses/terraform-associate"
AWS_DEVOPS = "/courses/aws-devops-engineer-professional"
DOCKER = "/courses/docker-containers"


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


def ul(items: list[str]) -> str:
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def p(text: str) -> str:
    return f"<p>{text}</p>"


def a(href: str, label: str) -> str:
    return f'<a href="{href}">{esc(label)}</a>'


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
  <p style="margin-top:2rem"><a href="/contact-us#enquire" style="color:var(--blue);font-weight:700">Enquire about DevOps training →</a></p>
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
    for q, a_html in items:
        parts.append(
            f'<div class="faq-item"><h3 class="faq-q">{esc(q)}</h3>'
            f"<p>{a_html}</p></div>"
        )
    parts.append("</div>")
    return "\n".join(parts)


def build_page() -> None:
    meta_title = "How to Become a DevOps Engineer in Malaysia: Career Guide"
    meta_desc = (
        "Explore how to become a DevOps engineer in Malaysia. Learn essential skills, "
        "Linux, Docker, Kubernetes, CI/CD, Terraform and certification pathways."
    )
    meta_keywords = (
        "DevOps engineer Malaysia, how to become a DevOps engineer, Linux Docker Kubernetes, "
        "CI/CD Terraform, CKA, AWS DevOps, Jenkins GitLab, DevOps career roadmap Malaysia"
    )

    toc = [
        ("what-is-devops-engineer", "What Is a DevOps Engineer?"),
        ("skills", "What Skills Do You Need?"),
        ("roadmap", "DevOps Career Roadmap in Malaysia"),
        ("certifications", "Which DevOps Certifications to Consider"),
        ("projects", "Projects to Build"),
        ("employers", "What Malaysian Employers Look For"),
        ("jobs", "Jobs You Can Apply For"),
        ("nexperts", "How Nexperts Academy Can Help"),
        ("faq", "Frequently Asked Questions"),
        ("conclusion", "Conclusion"),
    ]

    parts: list[str] = []
    parts.append(
        p(
            "Modern organisations need reliable ways to develop, test, deploy and maintain software applications. "
            "As businesses adopt cloud platforms and automation, DevOps engineers play an important role in "
            "connecting software development with IT operations."
        )
    )
    parts.append(
        p(
            "For IT graduates, system administrators, software developers and cloud professionals, DevOps "
            "engineering offers a career path that combines automation, infrastructure management, cloud "
            "computing and software delivery."
        )
    )
    parts.append(
        p(
            "But how do you become a DevOps engineer in Malaysia? Which technologies should you learn? "
            "Do you need programming experience? Which certifications can help you develop the right skills?"
        )
    )
    parts.append(
        p(
            "This guide explains the DevOps engineer career path, essential technical skills, commonly used "
            "tools, certification options and practical steps to prepare for DevOps opportunities in Malaysia."
        )
    )
    parts.append(
        figure(
            f"{IMG}/image1.jpg",
            "How to become a DevOps engineer in Malaysia — skills, tools and career roadmap",
        )
    )

    parts.append('<h2 id="what-is-devops-engineer">1. What Is a DevOps Engineer?</h2>')
    parts.append(
        p(
            "A DevOps engineer helps organisations improve the way software is developed, tested, deployed and maintained."
        )
    )
    parts.append(
        p(
            "DevOps combines development (Dev) and operations (Ops), bringing together people, processes and "
            "technologies to improve collaboration and software delivery."
        )
    )
    parts.append(
        p(
            "Instead of treating software development and infrastructure operations as completely separate "
            "activities, DevOps encourages teams to work together throughout the application lifecycle."
        )
    )
    parts.append("<p>A DevOps engineer may be responsible for:</p>")
    parts.append(
        ul(
            [
                "<strong>CI/CD pipeline management:</strong> Automating software building, testing and deployment processes.",
                "<strong>Infrastructure automation:</strong> Provisioning and managing infrastructure using Infrastructure as Code (IaC) tools.",
                "<strong>Cloud operations:</strong> Managing applications and infrastructure across cloud environments.",
                "<strong>Containerisation:</strong> Packaging applications and their dependencies using technologies such as Docker.",
                "<strong>Orchestration:</strong> Managing containerised applications using Kubernetes.",
                "<strong>Monitoring and troubleshooting:</strong> Tracking application performance, identifying failures and improving system reliability.",
                "<strong>Security integration:</strong> Incorporating security checks and access controls into development and deployment workflows.",
            ]
        )
    )
    parts.append(
        p(
            "DevOps engineers collaborate with software developers, cloud administrators, security engineers, "
            "quality assurance teams and site reliability engineers."
        )
    )
    parts.append(
        p(
            "Their work helps organisations deliver software more consistently while maintaining application "
            "performance, security and availability."
        )
    )

    parts.append('<h2 id="skills">2. What Skills Do You Need to Become a DevOps Engineer?</h2>')
    parts.append(
        p(
            "DevOps engineering requires a combination of operating system knowledge, programming fundamentals, "
            "automation and cloud infrastructure skills."
        )
    )
    parts.append(
        p("You do not need to master every technology at the beginning. Build your skills progressively.")
    )

    parts.append("<h3>A. Linux and Operating System Fundamentals</h3>")
    parts.append(p("Linux is an important foundation for many DevOps environments."))
    parts.append(
        p(
            "Many applications, servers, containers and cloud workloads operate on Linux-based infrastructure. "
            "Understanding Linux helps you manage systems, troubleshoot issues and automate administrative tasks."
        )
    )
    parts.append("<p>Start by learning:</p>")
    parts.append(
        ul(
            [
                "Linux command-line operations.",
                "File and directory management.",
                "User and permission management.",
                "Process and service management.",
                "Shell scripting.",
                "Package management.",
                "System logs and troubleshooting.",
                "SSH and remote server administration.",
            ]
        )
    )
    parts.append(
        p(
            "You should also understand basic networking concepts such as IP addressing, DNS, ports, firewalls and HTTP/HTTPS."
        )
    )
    parts.append(
        '<p class="tip"><strong>Practical exercise:</strong> Install a Linux virtual machine, create users, '
        "configure permissions, manage services and investigate system logs.</p>"
    )

    parts.append("<h3>B. Git and Version Control</h3>")
    parts.append(
        p(
            "DevOps engineers work closely with development teams. Therefore, understanding version control is essential."
        )
    )
    parts.append(
        p(
            "Git helps teams track code changes, collaborate on software projects and maintain different versions "
            "of their applications."
        )
    )
    parts.append("<p>Important concepts include:</p>")
    parts.append(
        ul(
            [
                "Git repositories.",
                "Commits and branches.",
                "Merging and resolving conflicts.",
                "Pull requests.",
                "Repository management.",
                "GitHub and GitLab.",
                "Basic branching strategies.",
            ]
        )
    )
    parts.append(p("Learn how to manage a project repository and collaborate with other developers."))

    parts.append("<h3>C. Programming and Scripting</h3>")
    parts.append(
        p(
            "You do not necessarily need to become a full-stack software developer to work in DevOps. However, "
            "programming and scripting skills help you automate repetitive tasks and manage infrastructure more efficiently."
        )
    )
    parts.append("<p>Focus on:</p>")
    parts.append(
        table_html(
            ["Language", "How it is used in DevOps"],
            [
                ["Bash", "Linux automation and administrative scripts"],
                ["Python", "Automation, APIs and operational tasks"],
                ["YAML", "CI/CD pipelines and infrastructure configuration"],
                ["PowerShell", "Windows administration and automation"],
            ],
        )
    )
    parts.append(
        p(
            "Start with basic scripts that automate file management, system checks and deployment-related tasks. "
            "Understanding JSON, APIs and configuration files is also useful."
        )
    )

    parts.append("<h3>D. Continuous Integration and Continuous Delivery (CI/CD)</h3>")
    parts.append(p("CI/CD is one of the most important areas of DevOps engineering."))
    parts.append(
        p(
            "Continuous Integration (CI) involves frequently integrating code changes and automatically running "
            "tests to identify problems early."
        )
    )
    parts.append(
        p(
            "Continuous Delivery (CD) focuses on preparing and delivering tested software through controlled "
            "deployment processes."
        )
    )
    parts.append("<p>Commonly used CI/CD tools include:</p>")
    parts.append(
        ul(
            [
                "Jenkins.",
                "GitLab CI/CD.",
                "GitHub Actions.",
                "Azure Pipelines.",
            ]
        )
    )
    parts.append("<p>Learn how to create pipelines that:</p>")
    parts.append(
        ul(
            [
                "Retrieve source code from a repository.",
                "Build the application.",
                "Run automated tests.",
                "Scan for potential security issues.",
                "Package the application.",
                "Deploy it to the appropriate environment.",
                "Monitor the deployment and handle failures.",
            ]
        )
    )
    parts.append(
        '<p class="tip"><strong>Practical exercise:</strong> Create a GitLab CI/CD or Jenkins pipeline that '
        "automatically builds and tests a sample application whenever code is pushed to a repository.</p>"
    )

    parts.append("<h3>E. Docker and Containerisation</h3>")
    parts.append(p("Docker is used to package applications and their dependencies into containers."))
    parts.append(
        p(
            "Containers help applications run consistently across development, testing and production environments."
        )
    )
    parts.append("<p>Important concepts to learn include:</p>")
    parts.append(
        ul(
            [
                "Containers and images.",
                "Dockerfiles.",
                "Docker commands.",
                "Container networking.",
                "Volumes and persistent storage.",
                "Docker Compose.",
                "Image management.",
                "Container security fundamentals.",
            ]
        )
    )
    parts.append(
        '<p class="tip"><strong>Practical exercise:</strong> Create a Dockerfile for a sample application, build '
        "an image, run the container and configure it to communicate with a database.</p>"
    )
    parts.append(p("You should understand Docker before moving into advanced container orchestration."))

    parts.append("<h3>F. Kubernetes and Container Orchestration</h3>")
    parts.append(
        p(
            "When organisations operate many containerised applications, managing individual containers manually "
            "becomes difficult."
        )
    )
    parts.append(
        p(
            "Kubernetes helps automate the deployment, scaling and management of containerised applications."
        )
    )
    parts.append("<p>Important Kubernetes concepts include:</p>")
    parts.append(
        ul(
            [
                "Pods and Nodes.",
                "Deployments and ReplicaSets.",
                "Services.",
                "ConfigMaps and Secrets.",
                "Namespaces.",
                "Persistent Volumes.",
                "Ingress.",
                "Kubernetes networking.",
                "Cluster monitoring and troubleshooting.",
            ]
        )
    )
    parts.append(p("Start with a local Kubernetes environment before moving to managed cloud platforms."))
    parts.append(
        p(
            "You can then explore Amazon EKS, Azure Kubernetes Service (AKS) or Google Kubernetes Engine (GKE)."
        )
    )

    parts.append("<h3>G. Infrastructure as Code (IaC)</h3>")
    parts.append(
        p(
            "Infrastructure as Code allows engineers to provision and manage infrastructure using configuration "
            "files rather than relying entirely on manual configuration."
        )
    )
    parts.append(
        p(
            "Terraform is a widely used Infrastructure as Code tool that supports infrastructure management across "
            "different cloud environments."
        )
    )
    parts.append("<p>Learn the following:</p>")
    parts.append(
        ul(
            [
                "Terraform fundamentals.",
                "Providers and resources.",
                "Variables and outputs.",
                "Terraform modules.",
                "State management.",
                "Remote backends.",
                "Infrastructure provisioning.",
                "Infrastructure changes and validation.",
            ]
        )
    )
    parts.append(
        '<p class="tip"><strong>Practical exercise:</strong> Use Terraform to provision a basic cloud environment, '
        "configure networking and deploy a virtual machine.</p>"
    )

    parts.append("<h3>H. Cloud Computing</h3>")
    parts.append(p("DevOps engineers frequently work with public cloud platforms."))
    parts.append(
        p(
            "Choose one cloud platform initially and develop practical knowledge before expanding into other environments."
        )
    )
    parts.append("<p>Common platforms include:</p>")
    parts.append(
        ul(
            [
                "Amazon Web Services (AWS).",
                "Microsoft Azure.",
                "Google Cloud Platform (GCP).",
            ]
        )
    )
    parts.append(
        p(
            "Understand compute, storage, networking, identity and access management, monitoring, security and "
            "cloud cost management."
        )
    )
    parts.append(
        p(
            "For example, AWS professionals may work with EC2, IAM, VPC, S3, CloudWatch, ECS and EKS."
        )
    )
    parts.append(
        p(
            "You do not need to learn every cloud platform simultaneously. Developing strong practical skills in "
            "one platform is a more useful starting point."
        )
    )

    parts.append("<h3>I. Monitoring, Security and Reliability</h3>")
    parts.append(
        p(
            "Deploying an application is only one part of DevOps. Engineers must also ensure that applications "
            "remain stable, secure and available."
        )
    )
    parts.append("<p>Learn about:</p>")
    parts.append(
        ul(
            [
                "Application and infrastructure monitoring.",
                "Centralised logging.",
                "Metrics and alerting.",
                "Performance troubleshooting.",
                "Backup and recovery.",
                "Access management.",
                "Secrets management.",
                "Vulnerability scanning.",
                "Deployment rollback strategies.",
            ]
        )
    )
    parts.append(
        p(
            "Tools such as Prometheus, Grafana and cloud-native monitoring services can help engineers understand "
            "application and infrastructure performance."
        )
    )
    parts.append(
        p(
            "Security should also be integrated into development and deployment processes. This approach is "
            "commonly associated with DevSecOps."
        )
    )

    parts.append(
        figure(
            f"{IMG}/image2.jpg",
            "DevOps learning roadmap covering Linux, CI/CD, Docker, Kubernetes and cloud skills",
        )
    )

    parts.append('<h2 id="roadmap">3. DevOps Engineer Career Roadmap in Malaysia</h2>')
    parts.append(
        p(
            "If you are starting from the beginning, following a structured learning sequence can help you avoid "
            "jumping between technologies without understanding their relationship."
        )
    )
    parts.append(p("Here is a suggested DevOps learning pathway."))

    parts.append("<h3>Stage 1: Build IT and Linux Fundamentals</h3>")
    parts.append("<p><strong>Level:</strong> Beginner</p>")
    parts.append(p("Start with operating systems, networking and basic IT administration."))
    parts.append("<p>Focus on:</p>")
    parts.append(
        ul(
            [
                "Linux administration.",
                "Networking fundamentals.",
                "IP addressing and DNS.",
                "System processes and services.",
                "Basic troubleshooting.",
                "Command-line operations.",
            ]
        )
    )
    parts.append(
        p(
            f"Recommended learning options include {a(LINUX, 'Linux Administration training')} and foundational "
            "networking courses."
        )
    )
    parts.append(
        p(
            "At the end of this stage, you should be comfortable managing a Linux environment and understanding "
            "how computers communicate over a network."
        )
    )

    parts.append("<h3>Stage 2: Learn Git, Programming and Automation</h3>")
    parts.append("<p><strong>Level:</strong> Beginner to Intermediate</p>")
    parts.append(p("Learn how development teams manage code and automate repetitive tasks."))
    parts.append("<p>Your learning should include:</p>")
    parts.append(
        ul(
            [
                "Git and GitHub or GitLab.",
                "Bash scripting.",
                "Python fundamentals.",
                "YAML and JSON.",
                "Basic application deployment.",
                "API fundamentals.",
            ]
        )
    )
    parts.append(p("Practise creating repositories, managing code changes and writing small automation scripts."))

    parts.append("<h3>Stage 3: Develop CI/CD Pipeline Skills</h3>")
    parts.append("<p><strong>Level:</strong> Intermediate</p>")
    parts.append(p("Learn how software moves from source code to a working application."))
    parts.append(
        p(
            f"Start with Jenkins or GitLab CI/CD through programmes such as "
            f"{a(CICD, 'Jenkins and GitLab CI/CD training')}."
        )
    )
    parts.append("<p>Practise:</p>")
    parts.append(
        ul(
            [
                "Configuring pipeline stages.",
                "Automating application builds.",
                "Running automated tests.",
                "Managing credentials and secrets.",
                "Deploying applications to development environments.",
                "Handling pipeline failures.",
            ]
        )
    )
    parts.append(p("Create at least one complete pipeline project to demonstrate your understanding."))

    parts.append("<h3>Stage 4: Learn Docker and Kubernetes</h3>")
    parts.append("<p><strong>Level:</strong> Intermediate</p>")
    parts.append(
        p(
            "Once you understand Linux and CI/CD, develop your containerisation and orchestration skills."
        )
    )
    parts.append(
        p(
            f"Start with {a(DOCKER, 'Docker')} and then progress to Kubernetes."
        )
    )
    parts.append("<p>Your practical learning should cover:</p>")
    parts.append(
        ul(
            [
                "Creating container images.",
                "Running multi-container applications.",
                "Configuring container networking.",
                "Deploying applications to Kubernetes.",
                "Managing application scaling.",
                "Troubleshooting failed deployments.",
            ]
        )
    )
    parts.append(
        p(
            f"The {a(CKA, 'Certified Kubernetes Administrator (CKA)')} is one certification option for "
            "professionals who want to demonstrate practical Kubernetes administration skills."
        )
    )

    parts.append("<h3>Stage 5: Learn Terraform and Cloud Infrastructure</h3>")
    parts.append("<p><strong>Level:</strong> Intermediate to Advanced</p>")
    parts.append(p("Develop your ability to provision and automate infrastructure."))
    parts.append(
        p(
            f"Start with {a(TERRAFORM, 'Terraform fundamentals')} and choose either AWS, Azure or Google Cloud."
        )
    )
    parts.append("<p>Learn how to:</p>")
    parts.append(
        ul(
            [
                "Provision cloud infrastructure.",
                "Create reusable Terraform modules.",
                "Manage infrastructure state.",
                "Configure cloud networking.",
                "Apply identity and access controls.",
                "Automate infrastructure changes.",
                "Integrate infrastructure provisioning into CI/CD pipelines.",
            ]
        )
    )
    parts.append(
        p(
            "At this stage, you should be able to deploy an application using a repeatable infrastructure configuration."
        )
    )

    parts.append("<h3>Stage 6: Develop Production and DevOps Engineering Skills</h3>")
    parts.append("<p><strong>Level:</strong> Advanced</p>")
    parts.append(
        p(
            "Move beyond basic tool knowledge and understand how to operate reliable application environments."
        )
    )
    parts.append("<p>Focus on:</p>")
    parts.append(
        ul(
            [
                "Production deployment strategies.",
                "Monitoring and observability.",
                "Infrastructure security.",
                "Backup and disaster recovery.",
                "High availability.",
                "Performance optimisation.",
                "Incident management.",
                "Automated rollback.",
                "Cost management.",
            ]
        )
    )
    parts.append(
        p(
            "Build an end-to-end project that demonstrates how you can manage the application lifecycle from "
            "development to production."
        )
    )

    parts.append('<h2 id="certifications">4. Which DevOps Certifications Should You Consider?</h2>')
    parts.append(
        p(
            "Certifications can help validate your technical knowledge, but they should support your practical "
            "learning rather than replace it."
        )
    )
    parts.append(p("You do not need to complete every available certification."))
    parts.append(p("Consider these options based on your career stage."))
    parts.append(
        table_html(
            ["Certification", "Focus area", "Suitable learning stage"],
            [
                [
                    "AWS Certified Solutions Architect – Associate",
                    "AWS architecture and cloud fundamentals",
                    "Beginner to Intermediate",
                ],
                [
                    "HashiCorp Terraform Associate",
                    "Infrastructure as Code using Terraform",
                    "Intermediate",
                ],
                [
                    "Certified Kubernetes Administrator (CKA)",
                    "Kubernetes cluster administration",
                    "Intermediate to Advanced",
                ],
                [
                    "AWS Certified DevOps Engineer – Professional",
                    "Advanced AWS automation, deployment and operations",
                    "Experienced professionals",
                ],
                [
                    "Microsoft Certified: DevOps Engineer Expert",
                    "Azure DevOps, CI/CD and release management",
                    "Experienced Azure professionals",
                ],
            ],
        )
    )
    parts.append("<h3>Which certification should you choose first?</h3>")
    parts.append(p("The answer depends on your existing experience."))
    parts.append(
        p(
            "If you have limited IT knowledge, start with Linux, networking and cloud fundamentals."
        )
    )
    parts.append(
        p(
            "If you already work in system administration or cloud operations, Terraform Associate or a "
            "Kubernetes-focused certification may be more relevant."
        )
    )
    parts.append(
        p(
            "If you have significant AWS experience, you can consider the AWS Certified DevOps Engineer – "
            "Professional certification."
        )
    )
    parts.append(
        p(
            "AWS positions this professional-level certification for candidates with at least two years of "
            "experience performing DevOps engineering activities on AWS."
        )
    )
    parts.append(
        p(
            "The certification covers software delivery automation, Infrastructure as Code, resilient cloud "
            "solutions, monitoring, incident response, security and compliance."
        )
    )
    parts.append(
        p(
            "Always check the latest vendor certification requirements before registering for an examination."
        )
    )

    parts.append(
        figure(
            f"{IMG}/image3.jpg",
            "DevOps portfolio projects combining Linux automation, CI/CD, Docker, Terraform and Kubernetes",
        )
    )

    parts.append('<h2 id="projects">5. What Projects Should You Build to Become a DevOps Engineer?</h2>')
    parts.append(
        p(
            "Practical projects are important because they demonstrate how you apply technical knowledge."
        )
    )
    parts.append(
        p(
            "Instead of simply listing Docker, Kubernetes and Terraform on your resume, demonstrate how you use them together."
        )
    )
    parts.append(p("Here are five projects to include in your learning portfolio."))

    parts.append("<h3>Project 1: Automate Linux Administration</h3>")
    parts.append(p("Create a Linux environment and automate routine administrative tasks."))
    parts.append("<p>Your project should include:</p>")
    parts.append(
        ul(
            [
                "User creation and permission management.",
                "Shell scripts for system monitoring.",
                "Log collection.",
                "Service status checks.",
                "Scheduled tasks.",
            ]
        )
    )
    parts.append("<p><em>Skills demonstrated:</em> Linux administration and Bash scripting.</p>")

    parts.append("<h3>Project 2: Build a CI/CD Pipeline</h3>")
    parts.append(
        p(
            "Create a sample application repository and configure an automated build and deployment pipeline "
            "using Jenkins or GitLab CI/CD."
        )
    )
    parts.append("<p>Include:</p>")
    parts.append(
        ul(
            [
                "Source code management.",
                "Automated build.",
                "Basic testing.",
                "Pipeline stages.",
                "Deployment automation.",
                "Pipeline failure handling.",
            ]
        )
    )
    parts.append("<p><em>Skills demonstrated:</em> Git, CI/CD and automation.</p>")

    parts.append("<h3>Project 3: Containerise an Application</h3>")
    parts.append(
        p("Create an application Dockerfile, build a container image and deploy the application using Docker.")
    )
    parts.append("<p>Include:</p>")
    parts.append(
        ul(
            [
                "Docker image creation.",
                "Environment variables.",
                "Container networking.",
                "Persistent storage.",
                "Docker Compose.",
            ]
        )
    )
    parts.append("<p><em>Skills demonstrated:</em> Docker and containerisation.</p>")

    parts.append("<h3>Project 4: Provision Cloud Infrastructure Using Terraform</h3>")
    parts.append(p("Use Terraform to create a basic cloud infrastructure environment."))
    parts.append("<p>Include:</p>")
    parts.append(
        ul(
            [
                "Virtual network configuration.",
                "Compute resources.",
                "Security groups or equivalent access controls.",
                "Infrastructure variables.",
                "Terraform state management.",
                "Infrastructure deployment and cleanup.",
            ]
        )
    )
    parts.append("<p><em>Skills demonstrated:</em> Terraform, cloud computing and Infrastructure as Code.</p>")

    parts.append("<h3>Project 5: Deploy an Application on Kubernetes</h3>")
    parts.append(p("Deploy a containerised application to a Kubernetes environment."))
    parts.append("<p>Include:</p>")
    parts.append(
        ul(
            [
                "Kubernetes Deployments.",
                "Services and networking.",
                "ConfigMaps and Secrets.",
                "Application scaling.",
                "Health checks.",
                "Monitoring and troubleshooting.",
            ]
        )
    )
    parts.append(
        "<p><em>Skills demonstrated:</em> Kubernetes, application operations and container orchestration.</p>"
    )
    parts.append(
        p(
            "Document each project with screenshots, architecture diagrams, configuration files and explanations."
        )
    )
    parts.append(
        p(
            "You can publish the projects on GitHub and include the repository links in your resume."
        )
    )
    parts.append(
        p(
            "Never include passwords, API keys, cloud credentials or other sensitive information in a public repository."
        )
    )

    parts.append('<h2 id="employers">6. What Do Malaysian Employers Look for in DevOps Engineers?</h2>')
    parts.append(
        p(
            "DevOps job requirements vary depending on the organisation, role and experience level."
        )
    )
    parts.append(
        p(
            "However, recent Kuala Lumpur job listings provide useful examples of the skills employers may expect."
        )
    )
    parts.append("<p>For example, a Cloud Kinetics DevOps Engineer vacancy highlights:</p>")
    parts.append(
        ul(
            [
                "CI/CD pipeline management.",
                "Infrastructure as Code using Terraform and Ansible.",
                "AWS cloud operations.",
                "Container technologies.",
                "Reliability engineering.",
                "Monitoring and observability.",
            ]
        )
    )
    parts.append(
        p(
            "A separate junior developer and DevOps vacancy at Senang.io describes work involving Azure, "
            "Kubernetes, GitLab CI/CD, Helm and Linux administration."
        )
    )
    parts.append(
        p(
            "These examples show that DevOps positions can combine software development, infrastructure "
            "operations and automation."
        )
    )
    parts.append(
        p("When reviewing Malaysian DevOps vacancies, look for these common skill areas:")
    )
    parts.append(
        table_html(
            ["Skill area", "Technologies to understand"],
            [
                ["Operating systems", "Linux"],
                ["Version control", "Git, GitHub, GitLab"],
                ["CI/CD", "Jenkins, GitLab CI/CD, GitHub Actions"],
                ["Containerisation", "Docker"],
                ["Orchestration", "Kubernetes"],
                ["Infrastructure as Code", "Terraform, Ansible"],
                ["Cloud", "AWS, Azure, GCP"],
                ["Monitoring", "Prometheus, Grafana"],
                ["Scripting", "Bash, Python, PowerShell"],
            ],
        )
    )
    parts.append(
        p(
            "Do not assume every employer requires every tool. Study job descriptions for your target role and "
            "prioritise the technologies that appear repeatedly."
        )
    )

    parts.append('<h2 id="jobs">7. What Jobs Can You Apply for After Learning DevOps?</h2>')
    parts.append(
        p(
            "DevOps knowledge can support different career opportunities depending on your previous experience "
            "and technical skills."
        )
    )
    parts.append("<p>Some relevant job titles include:</p>")
    parts.append(
        ul(
            [
                "Junior DevOps Engineer.",
                "DevOps Engineer.",
                "Cloud Operations Engineer.",
                "Build and Release Engineer.",
                "CI/CD Engineer.",
                "Infrastructure Automation Engineer.",
                "Kubernetes Administrator.",
                "Platform Engineer.",
                "Site Reliability Engineer (SRE).",
            ]
        )
    )
    parts.append(
        p(
            "For beginners, entry-level opportunities may also be available in Linux administration, cloud "
            "support, IT operations and technical support."
        )
    )
    parts.append(
        p(
            "These roles can provide relevant experience before progressing towards dedicated DevOps engineering positions."
        )
    )
    parts.append(
        p(
            "A practical project portfolio, technical knowledge and relevant work experience can help demonstrate "
            "your readiness to employers."
        )
    )

    parts.append('<h2 id="nexperts">8. How Nexperts Academy Can Help You Prepare for a DevOps Career</h2>')
    parts.append(
        p(
            "Developing DevOps skills requires structured learning across Linux, automation, cloud infrastructure "
            "and container technologies."
        )
    )
    parts.append(
        p(
            "Nexperts Academy offers training programmes that cover several important parts of the DevOps learning pathway."
        )
    )
    parts.append(p("Depending on your current experience, you can explore the following programmes."))

    parts.append("<h3>Linux Administration Training</h3>")
    parts.append(
        p(
            "Linux fundamentals are an important starting point for professionals working towards DevOps, cloud "
            "engineering and infrastructure administration."
        )
    )
    parts.append(
        p("Explore Linux commands, system management, user permissions, services and troubleshooting.")
    )
    parts.append(f"<p>{a(LINUX, 'Explore Linux Administration Training')}.</p>")

    parts.append("<h3>Jenkins and GitLab CI/CD Training</h3>")
    parts.append(
        p(
            "Learn how to automate application builds, testing and deployment using Jenkins and GitLab CI/CD."
        )
    )
    parts.append(
        p(
            "This programme supports learners who want to understand software delivery automation and pipeline management."
        )
    )
    parts.append(f"<p>{a(CICD, 'Explore Jenkins and GitLab CI/CD Training')}.</p>")

    parts.append("<h3>Certified Kubernetes Administrator (CKA)</h3>")
    parts.append(
        p(
            "Develop practical Kubernetes administration knowledge, including cluster configuration, workloads, "
            "networking, storage and troubleshooting."
        )
    )
    parts.append(
        p(
            "The CKA certification is a hands-on credential from the Linux Foundation and Cloud Native Computing Foundation."
        )
    )
    parts.append(f"<p>{a(CKA, 'Explore CKA Training in Malaysia')}.</p>")

    parts.append("<h3>HashiCorp Terraform Associate Training</h3>")
    parts.append(
        p(
            "Learn Infrastructure as Code concepts, Terraform workflows, modules, providers and state management."
        )
    )
    parts.append(
        p(
            "Terraform knowledge is useful for professionals working with cloud infrastructure and automation."
        )
    )
    parts.append(f"<p>{a(TERRAFORM, 'Explore Terraform Associate Training')}.</p>")

    parts.append("<h3>AWS Certified DevOps Engineer – Professional</h3>")
    parts.append(
        p(
            "For experienced AWS professionals, this programme focuses on advanced cloud automation, software "
            "delivery, infrastructure management, monitoring and operational reliability."
        )
    )
    parts.append(
        p(
            "It is better suited to professionals who already have relevant AWS experience rather than complete beginners."
        )
    )
    parts.append(f"<p>{a(AWS_DEVOPS, 'Explore AWS DevOps Engineer Professional Training')}.</p>")
    parts.append(
        p(
            "The right learning sequence depends on your background. You can contact Nexperts Academy to understand "
            "current course schedules, prerequisites, training formats and hands-on lab availability."
        )
    )

    parts.append('<h2 id="faq">9. Frequently Asked Questions About Becoming a DevOps Engineer</h2>')
    parts.append(
        faq_block(
            [
                (
                    "Can I become a DevOps engineer without a programming background?",
                    "Yes. You can begin with Linux, networking and basic IT administration. However, learning Bash, Python, Git and configuration languages such as YAML will help you automate tasks and work effectively with development teams.",
                ),
                (
                    "Is DevOps difficult for beginners?",
                    "DevOps can feel challenging because it combines several technical disciplines. However, you can approach it progressively by learning Linux, Git, scripting, CI/CD, Docker, Kubernetes, cloud platforms and Infrastructure as Code. Building small projects at each stage can make the learning process more manageable.",
                ),
                (
                    "Which programming language is best for DevOps?",
                    "Python and Bash are useful starting points. Python supports automation and API integration, while Bash is widely used for Linux administration. PowerShell is also useful in Microsoft environments.",
                ),
                (
                    "Do I need to learn AWS before Kubernetes?",
                    "No. Kubernetes can be learned in a local environment without first mastering AWS. However, understanding cloud computing and networking will help you understand how managed Kubernetes platforms operate.",
                ),
                (
                    "Is Docker necessary before learning Kubernetes?",
                    "Learning Docker and container fundamentals first is recommended because Kubernetes manages containerised workloads. Understanding container images, networking, storage and deployment basics will make Kubernetes easier to learn.",
                ),
                (
                    "Which certification is best for becoming a DevOps engineer?",
                    "There is no single certification that guarantees a DevOps job. Terraform Associate, CKA and cloud-specific certifications validate different skill areas. Choose based on your technical experience and the requirements of your target roles.",
                ),
                (
                    "How long does it take to become a DevOps engineer?",
                    "The time required depends on your current IT knowledge, study schedule and practical experience. Someone with Linux and cloud administration experience may progress faster than a complete beginner. Focus on demonstrating practical skills rather than targeting a fixed certification count or learning deadline.",
                ),
                (
                    "Is DevOps the same as a Cloud Engineer?",
                    "No. There is some overlap, but their responsibilities can differ. Cloud Engineers primarily focus on designing, deploying and managing cloud infrastructure and services. DevOps Engineers focus on improving software delivery and operational workflows through automation, CI/CD, infrastructure management, monitoring and collaboration. Some organisations combine both responsibilities within the same role.",
                ),
            ]
        )
    )

    parts.append('<h2 id="conclusion">Conclusion</h2>')
    parts.append(
        p(
            "Becoming a DevOps engineer in Malaysia requires more than learning a collection of tools. You need "
            "to understand how software, infrastructure, cloud platforms and automation work together."
        )
    )
    parts.append(
        p(
            "Start with Linux and networking fundamentals, develop Git and scripting skills, learn CI/CD and "
            "containerisation, and progress towards Kubernetes, Terraform and cloud operations."
        )
    )
    parts.append(
        p(
            "Most importantly, build practical projects that demonstrate your ability to automate deployments, "
            "provision infrastructure and troubleshoot applications."
        )
    )
    parts.append(
        p(
            "With structured learning, practical experience and relevant certifications, you can work towards "
            "DevOps engineering opportunities and develop the skills needed for more advanced cloud and platform "
            "engineering roles."
        )
    )
    parts.append(
        p(
            "Explore the DevOps training programmes available at Nexperts Academy and identify the learning "
            "pathway that matches your current experience and career goals."
        )
    )

    cards = "\n".join(
        [
            f'      <a class="card" href="{LINUX}">\n'
            "        <h3>Linux Administration</h3>\n"
            "        <p>Build the operating-system foundation for DevOps, cloud and infrastructure roles.</p>\n"
            '        <span class="card-link">View course →</span>\n'
            "      </a>",
            f'      <a class="card" href="{CICD}">\n'
            "        <h3>Jenkins &amp; GitLab CI/CD</h3>\n"
            "        <p>Automate builds, tests and deployments with practical pipeline training.</p>\n"
            '        <span class="card-link">View course →</span>\n'
            "      </a>",
            f'      <a class="card" href="{CKA}">\n'
            "        <h3>Certified Kubernetes Administrator</h3>\n"
            "        <p>Develop hands-on cluster administration skills for production workloads.</p>\n"
            '        <span class="card-link">View course →</span>\n'
            "      </a>",
            f'      <a class="card" href="{TERRAFORM}">\n'
            "        <h3>Terraform Associate</h3>\n"
            "        <p>Provision cloud infrastructure with Infrastructure as Code workflows.</p>\n"
            '        <span class="card-link">View course →</span>\n'
            "      </a>",
            f'      <a class="card" href="{AWS_DEVOPS}">\n'
            "        <h3>AWS DevOps Engineer Professional</h3>\n"
            "        <p>Advanced AWS automation and operations for experienced cloud professionals.</p>\n"
            '        <span class="card-link">View course →</span>\n'
            "      </a>",
            f'      <a class="card" href="{DOCKER}">\n'
            "        <h3>Docker &amp; Containers</h3>\n"
            "        <p>Package and run applications consistently before moving into Kubernetes.</p>\n"
            '        <span class="card-link">View course →</span>\n'
            "      </a>",
        ]
    )

    html = page_shell(
        meta_title=meta_title,
        meta_desc=meta_desc,
        meta_keywords=meta_keywords,
        hero_title_html="How to Become a DevOps Engineer in Malaysia:<br><em>Skills, Tools and Career Roadmap</em>",
        hero_crumb="Become a DevOps Engineer",
        hero_meta="Skills, tools, certifications and a practical DevOps career pathway for Malaysia.",
        body_html="\n".join(parts),
        toc_items=toc,
        cards_html=cards,
    )
    out = ROOT / "blog" / f"{SLUG}.html"
    out.write_text(html, encoding="utf-8", newline="\n")
    print(f"Wrote {out.relative_to(ROOT)}")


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
            '                "Become a SOC Analyst in Malaysia",\n'
            '                "/blog/how-to-become-soc-analyst-malaysia",\n'
            "            ),\n"
        )
        addition = (
            marker
            + '            (\n'
            '                "Become a DevOps Engineer in Malaysia",\n'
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
        inj_marker = '    "blog/how-to-become-soc-analyst-malaysia.html",\n'
        if inj_marker not in inj:
            raise SystemExit("inject marker not found")
        inject_path.write_text(inj.replace(inj_marker, inj_marker + inj_entry), encoding="utf-8")
        print("Updated inject_addons_nav.py")
    else:
        print("inject_addons_nav.py already wired")

    blog_hub = ROOT / "blog.html"
    hub = blog_hub.read_text(encoding="utf-8")
    if f"/blog/{SLUG}" not in hub:
        card_marker = '      <a class="card" href="/blog/how-to-become-soc-analyst-malaysia">'
        new_card = (
            f'      <a class="card" href="/blog/{SLUG}">\n'
            "        <h3>Become a DevOps Engineer in Malaysia</h3>\n"
            "        <p>Skills, tools, certifications and a practical DevOps career roadmap for Malaysia.</p>\n"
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

    for slug, label in (
        ("linux-administration", "How to Become a DevOps Engineer in Malaysia →"),
        ("cicd-jenkins-gitlab", "How to Become a DevOps Engineer in Malaysia →"),
        ("cka", "How to Become a DevOps Engineer in Malaysia →"),
        ("terraform-associate", "How to Become a DevOps Engineer in Malaysia →"),
        ("aws-devops-engineer-professional", "How to Become a DevOps Engineer in Malaysia →"),
        ("docker-containers", "How to Become a DevOps Engineer in Malaysia →"),
    ):
        _link_course(ROOT / "courses" / f"{slug}.html", label)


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
