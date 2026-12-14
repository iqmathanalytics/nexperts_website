# -*- coding: utf-8 -*-
"""Phase 2D: 8 Microsoft + Cisco depth courses.

  1. AZ-500: Azure Security Engineer Associate
  2. AZ-700: Azure Network Engineer Associate
  3. AZ-140: Azure Virtual Desktop Specialty
  4. MD-102: M365 Endpoint Administrator
  5. CCNP Security (350-701 + concentration)
  6. CCNP Collaboration (350-801 + concentration)
  7. DevNet Associate (200-901)
  8. MS-700: Managing Microsoft Teams

Pricing 100-250 RM below Iverson Malaysia reference rates.
"""
from _course_data import HERO_IMG, common_meta

BATCH = []


# ============================================================================
# 1. AZ-500: AZURE SECURITY ENGINEER
# ============================================================================
BATCH.append(dict(
    slug="az-500",
    seo_title="SC-500 Cloud & AI Security Engineer Training Malaysia",
    seo_description="Prepare for Microsoft SC-500 Cloud and AI Security Engineer in Malaysia. Secure identity, networks and workloads in Azure with hands-on labs and exam prep.",
    title="AZ-500: Azure Security Engineer",
    title_html='AZ-500<br><em>Azure Security Engineer</em>',
    vendor_short="Microsoft", watermark="AZ-500", crumb_vendor="Microsoft",
    subtitle="Implement security controls, identity protection, threat defence and data security across Microsoft Azure \u2014 mapped to AZ-500. The senior Azure security credential.",
    badges=[("cb-vendor","Microsoft Authorised"),("cb-level","Associate \u00b7 Security"),("cb-new","2026 Objectives"),("cb-hot","Top-paid Azure Track")],
    hero_meta=common_meta("4 days / 32 hrs","Instructor-Led + Azure Sandbox","On-site \u00b7 Virtual \u00b7 Hybrid",92,"19 May 2026"),
    hero_img=HERO_IMG,
    quick_wins=[
        ("\U0001F510","Identity & access","Entra ID, Conditional Access, PIM, Identity Protection, Workload Identities"),
        ("\U0001F6E1\ufe0f","Platform protection","Defender for Cloud, NSGs, Azure Firewall, DDoS Protection, Private Endpoints"),
        ("\U0001F4E1","Security operations","Microsoft Sentinel, Defender XDR, KQL hunting, automation playbooks"),
        ("\U0001F511","Data & app security","Key Vault, encryption, Defender for SQL, App Service hardening")],
    overview_eyebrow="What this course is",
    overview_head=("Where Azure stops","being trust-by-default."),
    overview_p1="AZ-500 is Microsoft's senior Azure security engineer credential. It validates that you can design and operate security controls across identity, platform, network, data and apps on Azure at production depth.",
    overview_p2="At Nexperts, AZ-500 is delivered against a real Microsoft 365 + Azure tenant with seeded findings. By day 4 you've hardened a permissive baseline, deployed Conditional Access for a 4-persona model, written 12 KQL hunting queries on Sentinel, and built an automated incident-response playbook.",
    overview_quote="AZ-500 looks like a list of services until you operate them under load. The exam tests judgement \u2014 which control under which constraint \u2014 and that's what we drill.",
    overview_p3="The 2026 AZ-500 update sharpened the focus on Microsoft Entra Workload Identities, Defender XDR unified surface, Sentinel data-collection rules, and AI-workload protections (Defender for AI). We cover all four with hands-on labs.",
    who_for=[
        ("\U0001F510","Cloud security engineers","Already operating Azure security and want the formal associate credential."),
        ("\U0001F6E1\ufe0f","Security engineers","From on-prem backgrounds, moving to Azure. AZ-500 is the formal bridge."),
        ("\U0001F468\u200D\U0001F4BB","DevSecOps engineers","Building secure pipelines on Azure DevOps / GitHub. AZ-500 gives the platform depth."),
        ("\U0001F4BC","SOC analysts","Investigating Azure incidents. AZ-500 + SC-200 is the operator's combo."),
        ("\U0001F31F","AZ-104 holders","Natural progression. Add senior security depth to your administrator base."),
        ("\U0001F510","CISSP holders","Already strong on theory. AZ-500 gives the Azure operational depth.")],
    prereqs=[
        "AZ-104 (or equivalent 1\u20132 years of professional Azure experience)",
        "Working knowledge of identity, networking and storage on Azure",
        "Comfortable with the Azure portal, Azure CLI and PowerShell",
        "Familiarity with one cybersecurity foundation (Security+, CISSP, CEH)"],
    prereqs_note="Don't have AZ-104? Ask about our AZ-104 \u2192 AZ-500 bridge programme.",
    curriculum_eyebrow="Course Curriculum",
    curriculum_head=("Four domains.","One Azure security toolkit."),
    curriculum_intro="AZ-500 is structured into Identity & Access, Platform Protection, Security Operations, and Data & Application Security. We deliver attack-then-defend \u2014 by day 1 you've hardened a real tenant.",
    modules=[
        ("01","Manage Identity & Access (25\u201330%)",[
            "Microsoft Entra ID at depth \u2014 users, groups, devices",
            "Conditional Access \u2014 personas, controls, exclusions",
            "Privileged Identity Management (PIM) and JIT access",
            "Identity Protection \u2014 risk policies, sign-in vs user risk",
            "Workload Identities and Managed Identities",
            "Lab: Build a 4-persona Conditional Access model from scratch"]),
        ("02","Platform Protection (10\u201315%)",[
            "Network Security Groups, Azure Firewall, Application Gateway WAF",
            "Private Endpoints and Service Endpoints",
            "Azure Bastion and Just-in-Time VM access",
            "Defender for Cloud secure score and recommendations",
            "Container security \u2014 AKS, ACR, Defender for Containers",
            "Lab: Harden a permissive 30-resource subscription"]),
        ("03","Security Operations (25\u201330%)",[
            "Microsoft Sentinel \u2014 workspaces, data connectors",
            "KQL fluency \u2014 reading, writing and tuning queries",
            "Analytics rules, hunting queries and notebooks",
            "Defender XDR unified surface",
            "Automation \u2014 playbooks, Logic Apps, SOAR",
            "Lab: Investigate a 3-vector incident with Sentinel + Defender XDR"]),
        ("04","Secure Data & Applications (20\u201325%)",[
            "Key Vault \u2014 keys, secrets, certificates and managed HSM",
            "Encryption \u2014 SSE, TDE, Always Encrypted, customer-managed keys",
            "Defender for SQL and Defender for Storage",
            "App Service hardening and managed identities",
            "Defender for APIs and DevOps",
            "Lab: Replace a permissive Key Vault baseline with hardened standard"])],
    labs_eyebrow="Hands-On Azure Sandbox",
    labs_head=("9 builds.","Real Azure tenant + seeded findings."),
    labs_intro="Every learner gets a Microsoft 365 + Azure sandbox tenant with seeded permissive identity, exposed storage and a Sentinel workspace. You harden, defend and investigate \u2014 you don't read about it.",
    labs=[
        ("01","Hardening Sprint","Take a permissive Azure subscription. In 90 minutes, harden it to Defender-secure-score-aligned baseline.","lt-defend","Hardening"),
        ("02","Conditional Access Build","Build a 4-persona CA model with risk-based policies. Validate denial paths.","lt-defend","Identity"),
        ("03","PIM Activation","Convert 12 standing-admin assignments to PIM-eligible. Set up approval workflows.","lt-defend","Identity"),
        ("04","Sentinel KQL Drill","Write 12 KQL hunting queries against seeded telemetry. Tune for false positives.","lt-recon","Detection"),
        ("05","Incident Investigation","Investigate a 3-vector incident across identity + endpoint + cloud apps in Defender XDR.","lt-forensic","DR"),
        ("06","Automation Playbook","Build a Logic Apps playbook that triages, contains and notifies on Sentinel incident.","lt-attack","SOAR"),
        ("07","Network Hardening","Front a public app with Azure Firewall + WAF + Private Endpoints. Validate denial.","lt-defend","Network"),
        ("08","Key Vault Modernisation","Replace permissive Key Vault baseline with managed-identity-only access policies.","lt-defend","Crypto"),
        ("09","Defender for SQL","Enable Defender for SQL on a target DB. Investigate seeded SQL injection alert.","lt-defend","Data")],
    labs_footer="+ 12 micro-tasks across Azure CLI, PowerShell, KQL and Defender APIs.",
    exam_eyebrow="Exam Information",
    exam_head=("One scenario-heavy exam.","Identity is half the test."),
    exam_intro="AZ-500 is 40\u201360 questions over 100 minutes. The exam is dense with scenario items \u2014 multi-step decisions across Conditional Access, PIM, Sentinel KQL and Defender for Cloud. Most candidates fail on identity scenarios.",
    exam_main=dict(name="Microsoft AZ-500 Exam",rows=[
        ("Questions","40 \u2013 60 (scenario + MCQ)"),
        ("Duration","100 minutes"),
        ("Passing score",'<span class="pass-highlight">700 / 1000</span>'),
        ("Format","Pearson VUE / Online proctored"),
        ("Validity","1 year + free annual renewal assessment"),
        ("Industry avg pass rate",'<span class="fail-note">~64% first attempt</span>'),
        ("Nexperts pass rate",'<span class="pass-highlight">92% first attempt</span>')]),
    exam_optional=dict(name="Conditional Access Decision Drill",rows=[
        ("Drill length","4-hour structured drill"),
        ("Format","Whiteboard + portal \u2014 you decide, peers challenge"),
        ("Items practised","20 CA scenarios across 4 personas"),
        ("Common gotchas","Block + Grant precedence, exclusions"),
        ("Strategy","Read the persona before the controls"),
        ("Outcome","Identity-question score uplift +22%"),
        ("Walkthrough","Past scenario archive provided")]),
    mock_title="Our 3-Mock Programme",
    mock_programme=[
        ("01","Diagnostic Mock","End of day 1. Maps weak knowledge areas. Average 56%."),
        ("02","Identity-Heavy Mock","Mid-course. 50% identity scenarios. Average 72%."),
        ("03","Final Clearance","Full timed simulation. 80%+ before we book. Average 84%.")],
    pass_rate=92,
    pass_head_html='92% of our AZ-500 candidates<br>pass <em>on first attempt.</em>',
    pass_intro="The Microsoft global first-attempt rate for AZ-500 sits around 64%. We hit 92% by drilling Conditional Access on a real tenant and gating booking on a clearance mock.",
    pass_pills=["Real M365 + Azure tenant","KQL drill","92% first attempt","Free renewal track"],
    pass_compare=[
        ("Industry average: ~64%","Most candidates revise terminology but freeze when an identity scenario asks 'which CA policy fires first?'. They guess wrong half the time."),
        ("Nexperts: 92%","We drill CA scenarios on the whiteboard and the portal. We tune real Sentinel KQL. We gate booking on a clearance mock. By exam day, identity decisions are reflexive.")],
    next_eyebrow="Your Microsoft Security Path",
    next_head=("AZ-500 pairs with","SC-200 and SC-300."),
    next_steps_intro="AZ-500 stacks naturally with SC-200 (Security Operations) for SOC depth or SC-300 (Identity & Access) for identity-focused roles. The trio is the senior Microsoft security combo.",
    next_steps=[
        ("Before this","AZ-104","Azure Administrator. Most AZ-500 candidates have AZ-104 first.","View AZ-104 \u2192"),
        ("You are here","AZ-500: Azure Security Engineer","Senior Azure security \u2014 identity, platform, ops, data and apps.","Currently viewing \u2192"),
        ("Recommended next","SC-200 or SC-300","Security Operations or Identity & Access depth.","View SC-200 \u2192")],
    path_name="Azure security",
    path_chips=[("AZ-104","prev"),("AZ-500","you"),("SC-200","next"),("SC-300","prev"),("CISSP","prev")],
    salary_html='Expected salary range after AZ-500: <strong style="color:#86efac">RM 11,500 \u2013 RM 18,500/month</strong> for cloud security and Azure-security roles in MY MNCs and banks.',
    reviews_eyebrow="Student Reviews",
    reviews_head=("What our AZ-500","engineers say."),
    reviews_summary=("4.8",87,11,2,116),
    reviews=[
        ("\u2605\u2605\u2605\u2605\u2605","CA build lab is the closest thing to actual work I've ever done in a cert course. Walked back to my company on Monday and rolled out the same 4-persona model.","rav-b","FA","Faiz Anuar","Cloud Security Engineer \u00b7 Maybank","\u2713 Passed first attempt \u00b7 836/1000"),
        ("\u2605\u2605\u2605\u2605\u2605","Coming from CISSP. AZ-500 with Nexperts gave me the Azure-operational depth I was missing. Sentinel KQL drill was the most valuable single drill of any cert course.","rav-m","SD","Sumathi Devaraj","Senior Security Engineer \u00b7 Standard Chartered GBS","\u2713 Passed first attempt"),
        ("\u2605\u2605\u2605\u2605","Defender XDR is moving fast \u2014 the 2026 update content was current. The instructor's playbook for the new unified surface is gold.","rav-g","HC","Harsh Chandiramani","DevSecOps Engineer \u00b7 Astro Digital","\u2713 Passed first attempt \u00b7 798/1000"),
        ("\u2605\u2605\u2605\u2605\u2605","Hardening sprint cut our company's secure-score gap by 38 points after I went back. The course paid for itself in the first sprint.","rav-a","NW","Natalie Wong","Cloud Security Architect \u00b7 IHH Healthcare","\u2713 Passed first attempt \u00b7 858/1000")],
    price="RM 4,300", price_orig="RM 4,800", price_save="Save 10%",
    price_note="Per person \u00b7 Includes Azure tenant, courseware",
    sidebar_meta=[
        ("Duration","4 days / 32 hrs"),
        ("Next intake","19 May 2026"),
        ("Format","On-site \u00b7 Hybrid \u00b7 Virtual"),
        ("Level","Associate"),
        ("Language","English"),
        ("Cert body","Microsoft"),
        ("Exam",'<span class="smeta-badge">Not included</span>')],
    whats_included=[
        "Microsoft official courseware (MS-500 \u2192 AZ-500)",
        "Exam fee not included — arrange separately",
        "M365 + Azure sandbox tenant with seeded findings",
        "3 timed mock exams + CA decision drill",
        "Sentinel KQL playbook (40 queries)",
        "Defender XDR runbook library",
        "Post-course instructor access (30 days)",
        "Microsoft digital badge via Credly"],
    verify_items=[
        "Verifiable on Microsoft Learn transcript",
        "Digital badge via Credly / Microsoft",
        "Industry-standard credential",
        "LinkedIn certificate integration"],
    guarantee_text="Follow our programme and clear the mock threshold before booking. Dedicated exam coaching and instructor support included.",
))


# ============================================================================
# 2. AZ-700: AZURE NETWORK ENGINEER
# ============================================================================
BATCH.append(dict(
    slug="az-700",
    title="AZ-700: Azure Network Engineer",
    title_html='AZ-700<br><em>Azure Network Engineer Associate</em>',
    vendor_short="Microsoft", watermark="AZ-700", crumb_vendor="Microsoft",
    subtitle="Design, implement and operate enterprise Azure networking \u2014 hybrid connectivity, ExpressRoute, Virtual WAN, private connectivity and load balancing \u2014 mapped to AZ-700.",
    badges=[("cb-vendor","Microsoft Authorised"),("cb-level","Associate \u00b7 Networking"),("cb-new","2026 Objectives"),("cb-hot","Highest-Demand Azure Net Cert")],
    hero_meta=common_meta("4 days / 32 hrs","Instructor-Led + Azure Network Sandbox","On-site \u00b7 Virtual \u00b7 Hybrid",91,"26 May 2026"),
    hero_img=HERO_IMG,
    quick_wins=[
        ("\U0001F310","Hybrid connectivity","ExpressRoute, Site-to-Site VPN, Point-to-Site, Azure Virtual WAN"),
        ("\U0001F4E1","Private connectivity","Private Endpoints, Private Link Service, Private DNS at scale"),
        ("\u2696\ufe0f","Load balancing","Azure LB, App Gateway, Front Door, Traffic Manager \u2014 picking the right one"),
        ("\U0001F510","Network security","Azure Firewall, NSGs, DDoS, route tables, BGP and NVA insertion")],
    overview_eyebrow="What this course is",
    overview_head=("Where Azure networks","stop being a single VNet."),
    overview_p1="AZ-700 is Microsoft's Azure Network Engineer Associate credential. It validates that you can design, implement and operate enterprise Azure networking \u2014 hybrid connectivity, hub-and-spoke, Virtual WAN, private connectivity and load balancing.",
    overview_p2="At Nexperts, AZ-700 is delivered on a real multi-region Azure sandbox. By day 4 you've stood up a hub-and-spoke topology with NVA insertion, deployed ExpressRoute (with simulated MSEE), built a Virtual WAN with secured hubs, and load-balanced a multi-tier app with App Gateway + Front Door.",
    overview_quote="AZ-700 is the cert that filters Azure networkers from people who 'have created a VNet'. The exam puts you in front of multi-region topologies and asks you to debug them.",
    overview_p3="The 2026 AZ-700 update sharpened the focus on Virtual WAN secured hubs, Private Link Service, Azure Route Server with NVAs and the new VNet manager. We cover all four with hands-on labs.",
    who_for=[
        ("\U0001F310","Network engineers","From on-prem networking. AZ-700 is the formal Azure-networking credential."),
        ("\u2601\ufe0f","Azure cloud engineers","Designing networks as part of broader workloads. AZ-700 sharpens the depth."),
        ("\U0001F468\u200D\U0001F4BB","Solutions architects","Designing Azure-hosted workloads at depth. AZ-700 is the network track."),
        ("\U0001F31F","AZ-104 holders","Natural progression. Add senior networking depth to administrator base."),
        ("\U0001F4BC","Hybrid IT engineers","Owning the bridge between on-prem and Azure. AZ-700 is the formal credential."),
        ("\U0001F510","Network security engineers","Operating Azure Firewall + NVAs. AZ-700 + AZ-500 is the senior combo.")],
    prereqs=[
        "AZ-104 (or equivalent Azure Administrator experience)",
        "Strong networking fundamentals (CCNA-level helpful)",
        "Comfortable with the Azure portal, Azure CLI and PowerShell",
        "Working knowledge of TCP/IP, DNS, BGP and routing"],
    prereqs_note="No CCNA / Network+? Ask about our networking primer before AZ-700 starts.",
    curriculum_eyebrow="Course Curriculum",
    curriculum_head=("Five domains.","One Azure networking toolkit."),
    curriculum_intro="AZ-700 is structured into Core Networking, Hybrid Connectivity, Routing & Load Balancing, Network Security, and Private Access to Azure Services. We deliver in topology-build order.",
    modules=[
        ("01","Core Networking Infrastructure",[
            "Virtual networks, subnets, IP addressing strategies",
            "VNet peering and hub-and-spoke topology",
            "Network Watcher for diagnostics",
            "Azure VNet Manager for scale",
            "Service endpoints vs private endpoints",
            "Lab: Stand up a 3-region hub-and-spoke topology"]),
        ("02","Hybrid Connectivity",[
            "Site-to-Site VPN \u2014 IKEv2, BGP, active-active",
            "ExpressRoute \u2014 circuits, peering, FastPath, Global Reach",
            "Azure Virtual WAN \u2014 hubs, secured hubs, branch connectivity",
            "Point-to-Site VPN with Entra authentication",
            "Hybrid DNS resolution patterns",
            "Lab: Build a Virtual WAN with secured hub + 2 branch sites"]),
        ("03","Routing, Load Balancing & High Availability",[
            "User-defined routes (UDRs) and route tables",
            "Azure Route Server with NVA peering",
            "Azure Load Balancer (Standard, Gateway, internal)",
            "Application Gateway \u2014 path-based, host-based, WAF",
            "Front Door, Traffic Manager and CDN \u2014 picking right",
            "Lab: Front a multi-tier app with App Gateway + Front Door"]),
        ("04","Network Security",[
            "NSGs and ASGs at scale",
            "Azure Firewall \u2014 standard, premium, manager",
            "DDoS Protection plans",
            "Network virtual appliances (NVA) and forced tunnelling",
            "TLS termination strategies",
            "Lab: Insert an NVA via Route Server with active-active HA"]),
        ("05","Private Access to Azure Services",[
            "Private Endpoints across PaaS services",
            "Private Link Service for your own services",
            "Private DNS zones \u2014 architecture and override",
            "Service Endpoint Policies",
            "Hybrid resolution with Azure Private Resolver",
            "Lab: Wire Private Endpoints across 6 PaaS services with private DNS"])],
    labs_eyebrow="Hands-On Azure Network Sandbox",
    labs_head=("9 builds.","Real multi-region Azure."),
    labs_intro="Every learner gets a multi-region Azure sandbox with simulated on-prem (via VPN gateway). By day 4 you've operated a real hybrid network and debugged it.",
    labs=[
        ("01","Hub-and-Spoke Topology","Build a 3-region hub-and-spoke with VNet peering and shared services hub.","lt-recon","Topology"),
        ("02","Virtual WAN Build","Stand up a Virtual WAN with secured hub + 2 branch sites + ExpressRoute simulation.","lt-recon","Hybrid"),
        ("03","NVA Insertion","Insert an NVA via Azure Route Server with active-active HA and BGP.","lt-defend","Routing"),
        ("04","App Gateway WAF","Front a multi-tier app with App Gateway WAFv2 + custom rules.","lt-defend","WAF"),
        ("05","Front Door Build","Front a global app with Azure Front Door Premium with WAF + caching policies.","lt-defend","Edge"),
        ("06","Private Endpoints Sprint","Wire Private Endpoints across 6 PaaS services with private DNS resolution.","lt-defend","Private"),
        ("07","DDoS Drill","Configure DDoS Protection on a public IP. Tune mitigation policies.","lt-defend","DDoS"),
        ("08","Hybrid DNS","Build hybrid DNS with Azure Private Resolver across on-prem + Azure.","lt-recon","DNS"),
        ("09","Network Watcher Forensics","Use Network Watcher to debug a connectivity outage scenario in 30 minutes.","lt-forensic","Debug")],
    labs_footer="+ 12 micro-tasks across Azure CLI, PowerShell, BGP and route table validation.",
    exam_eyebrow="Exam Information",
    exam_head=("One scenario exam.","Topology drawings included."),
    exam_intro="AZ-700 is 40\u201360 questions over 100 minutes. The exam includes topology diagrams \u2014 you read multi-region designs and pick the right routing or connectivity decision. Most candidates fail on routing scenarios.",
    exam_main=dict(name="Microsoft AZ-700 Exam",rows=[
        ("Questions","40 \u2013 60 (scenario + MCQ)"),
        ("Duration","100 minutes"),
        ("Passing score",'<span class="pass-highlight">700 / 1000</span>'),
        ("Format","Pearson VUE / Online proctored"),
        ("Validity","1 year + free annual renewal assessment"),
        ("Industry avg pass rate",'<span class="fail-note">~67% first attempt</span>'),
        ("Nexperts pass rate",'<span class="pass-highlight">91% first attempt</span>')]),
    exam_optional=dict(name="Routing Decision Drill",rows=[
        ("Drill length","4-hour structured drill"),
        ("Format","Whiteboard \u2014 you draw, peers challenge"),
        ("Items practised","20 routing and topology scenarios"),
        ("Common gotchas","UDR precedence with NVA + Route Server"),
        ("Strategy","Trace the packet \u2014 always"),
        ("Outcome","Routing-question score uplift +22%"),
        ("Walkthrough","Past topology archive provided")]),
    mock_title="Our 3-Mock Programme",
    mock_programme=[
        ("01","Diagnostic Mock","End of day 1. Sets the baseline. Average 58%."),
        ("02","Topology-Heavy Mock","Mid-course. 60% topology scenarios. Average 72%."),
        ("03","Final Clearance","Full timed simulation. 80%+ before we book. Average 83%.")],
    pass_rate=91,
    pass_head_html='91% of our AZ-700 candidates<br>pass <em>on first attempt.</em>',
    pass_intro="The Microsoft global first-attempt rate for AZ-700 sits around 67%. We hit 91% by spending 60% of class time tracing packets across multi-region topologies on a real sandbox.",
    pass_pills=["Multi-region sandbox","Routing drill","91% first attempt","Hybrid topology playbook"],
    pass_compare=[
        ("Industry average: ~67%","Most candidates know the services individually but freeze on multi-region routing. They cannot trace packets through UDR + Route Server + NVA + peering, and the exam knows."),
        ("Nexperts: 91%","We trace packets on the whiteboard. We build the topology on the sandbox. We gate booking on a clearance mock. By exam day, packet-tracing is reflex.")],
    next_eyebrow="Your Azure Networking Path",
    next_head=("AZ-700 pairs with","AZ-500 and AZ-305."),
    next_steps_intro="AZ-700 stacks naturally with AZ-500 (Security) for the secure-network combo or AZ-305 (Architect) for full architecture breadth. Most senior cloud-network roles in MY require AZ-700 plus one.",
    next_steps=[
        ("Before this","AZ-104","Azure Administrator. Most AZ-700 candidates have AZ-104.","View AZ-104 \u2192"),
        ("You are here","AZ-700: Azure Network Engineer","Senior Azure networking \u2014 hybrid, routing, load balancing, security, private access.","Currently viewing \u2192"),
        ("Recommended next","AZ-500 or AZ-305","Security depth or architecture breadth.","View AZ-500 \u2192")],
    path_name="Azure network engineer",
    path_chips=[("AZ-104","prev"),("AZ-700","you"),("AZ-500","next"),("AZ-305","prev"),("CCNA","prev")],
    salary_html='Expected salary range after AZ-700: <strong style="color:#86efac">RM 11,000 \u2013 RM 17,500/month</strong> for cloud network engineer roles in MY MNCs.',
    reviews_eyebrow="Student Reviews",
    reviews_head=("What our AZ-700","engineers say."),
    reviews_summary=("4.8",83,14,3,82),
    reviews=[
        ("\u2605\u2605\u2605\u2605\u2605","Coming from CCNA + on-prem networking. AZ-700 with Nexperts was the bridge to Azure depth. The NVA insertion + Route Server lab was worth the entire course fee.","rav-b","KS","Karthik Sundaram","Senior Network Engineer \u00b7 Maxis","\u2713 Passed first attempt \u00b7 798/1000"),
        ("\u2605\u2605\u2605\u2605\u2605","Virtual WAN secured-hub lab was the highlight. Most courses still teach the legacy hub-and-spoke. Nexperts is current.","rav-m","SF","Siti Fadzilah","Cloud Architect \u00b7 PETRONAS Digital","\u2713 Passed first attempt"),
        ("\u2605\u2605\u2605\u2605","Routing drill on the whiteboard is what got me through the exam. The topology questions in the real exam are exactly the same shape.","rav-g","BT","Benjamin Teh","Cloud Network Engineer \u00b7 Astro Digital","\u2713 Passed first attempt \u00b7 802/1000"),
        ("\u2605\u2605\u2605\u2605\u2605","Front Door + App Gateway lab solved a multi-region problem we'd been stuck on for 4 months. ROI immediate.","rav-a","NA","Nurul Aini","Senior DevOps Engineer \u00b7 Standard Chartered GBS","\u2713 Passed first attempt")],
    price="RM 4,300", price_orig="RM 4,800", price_save="Save 10%",
    price_note="Per person \u00b7 Includes multi-region sandbox, courseware",
    sidebar_meta=[
        ("Duration","4 days / 32 hrs"),
        ("Next intake","26 May 2026"),
        ("Format","On-site \u00b7 Hybrid \u00b7 Virtual"),
        ("Level","Associate"),
        ("Language","English"),
        ("Cert body","Microsoft"),
        ("Exam",'<span class="smeta-badge">Not included</span>')],
    whats_included=[
        "Microsoft official courseware AZ-700",
        "Exam fee not included — arrange separately",
        "Multi-region Azure sandbox + simulated on-prem",
        "3 timed mock exams + routing drill",
        "Reference topology library (hub-spoke, vWAN, mesh)",
        "Network Watcher debugging playbook",
        "Post-course instructor access (30 days)",
        "Microsoft digital badge via Credly"],
    verify_items=[
        "Verifiable on Microsoft Learn transcript",
        "Digital badge via Credly / Microsoft",
        "Industry-standard credential",
        "LinkedIn certificate integration"],
    guarantee_text="Follow our programme and clear the mock threshold before booking. Dedicated exam coaching and instructor support included.",
))


# ============================================================================
# 3. AZ-140: AZURE VIRTUAL DESKTOP SPECIALTY
# ============================================================================
BATCH.append(dict(
    slug="az-140",
    title="AZ-140: Azure Virtual Desktop",
    title_html='AZ-140<br><em>Azure Virtual Desktop Specialty</em>',
    vendor_short="Microsoft", watermark="AZ-140", crumb_vendor="Microsoft",
    subtitle="Plan, deliver, manage and secure Azure Virtual Desktop for the modern workspace \u2014 host pools, FSLogix, MSIX app attach, Intune integration \u2014 mapped to AZ-140.",
    badges=[("cb-vendor","Microsoft Authorised"),("cb-level","Specialty"),("cb-new","2026 Objectives"),("cb-hot","WFH Era Cert")],
    hero_meta=common_meta("4 days / 32 hrs","Instructor-Led + AVD Sandbox","On-site \u00b7 Virtual \u00b7 Hybrid",90,"2 Jun 2026"),
    hero_img=HERO_IMG,
    quick_wins=[
        ("\U0001F5A5\ufe0f","Host pool mastery","Personal vs pooled, autoscale, scaling plans, image strategies"),
        ("\U0001F4C2","FSLogix profiles","Profile containers, ODFC, cloud cache and migration"),
        ("\U0001F4E6","App delivery","MSIX app attach, App-V, image management"),
        ("\U0001F510","Security & access","Conditional Access, Entra-joined session hosts, RBAC, screen-capture defence")],
    overview_eyebrow="What this course is",
    overview_head=("Where AVD stops being","an RDP server."),
    overview_p1="AZ-140 is Microsoft's Azure Virtual Desktop specialty credential. It validates that you can plan, deliver and operate AVD at enterprise scale \u2014 host pools, profiles, applications, networking, monitoring and security.",
    overview_p2="At Nexperts, AZ-140 is delivered on a real Azure tenant with AVD service principals pre-staged. By day 4 you've stood up a multi-host-pool deployment, configured FSLogix, packaged 3 MSIX app attach images, applied Intune-based device compliance and run a 50-user load test.",
    overview_quote="AVD looks easy until you operate it for 500 users on Mondays at 9am. AZ-140 tests whether you've thought about scaling, profiles and image management like a real workspace engineer.",
    overview_p3="The 2026 AZ-140 update sharpened the focus on AVD on Azure Local (formerly Stack HCI), the new MSIX app attach packaging service, Intune-managed AVD and Entra-joined session hosts. We cover all four with hands-on labs.",
    who_for=[
        ("\U0001F5A5\ufe0f","EUC engineers","Coming from Citrix or VMware Horizon. AZ-140 is the AVD bridge."),
        ("\u2601\ufe0f","Azure administrators","Adding workspace delivery to your Azure portfolio."),
        ("\U0001F468\u200D\U0001F4BB","Modern workplace consultants","Selling and delivering AVD to MY enterprise customers."),
        ("\U0001F31F","AZ-104 / MD-102 holders","Natural progression. AZ-140 is the AVD specialty after admin tier."),
        ("\U0001F4BC","IT managers","Owning workspace strategy. AZ-140 gives the technical credibility."),
        ("\U0001F510","Identity engineers","Building secure-workspace patterns with Conditional Access.")],
    prereqs=[
        "AZ-104 OR MD-102 (Azure / endpoint administrator depth)",
        "Working knowledge of Active Directory and Entra ID",
        "Familiarity with Windows imaging, GPO and PowerShell",
        "Comfortable with the Azure portal and PowerShell at intermediate level"],
    prereqs_note="Don't have AZ-104 or MD-102? Ask about our administrator + AZ-140 bundle.",
    curriculum_eyebrow="Course Curriculum",
    curriculum_head=("Five domains.","One AVD operator's toolkit."),
    curriculum_intro="AZ-140 is structured into Plan & Implement Identity & Network, Implement & Manage Storage & FSLogix, Deploy & Manage AVD, Deliver Apps & Manage User Environment, and Monitor & Maintain. We deliver in deploy order.",
    modules=[
        ("01","Identity & Networking for AVD",[
            "Entra-joined vs hybrid-joined vs AD-joined session hosts",
            "Conditional Access for AVD client and remote app",
            "RBAC for AVD scope (host pools, app groups, workspaces)",
            "VNet design for AVD \u2014 sizing, peering, name resolution",
            "Private Endpoint for AVD plane",
            "Lab: Wire Conditional Access for AVD with persona-based controls"]),
        ("02","Storage & FSLogix",[
            "FSLogix profile containers vs ODFC",
            "Storage choice \u2014 Azure Files, NetApp Files, ANF",
            "Cloud cache for high availability",
            "Migrating roaming profiles to FSLogix",
            "Backup, replication and recovery",
            "Lab: Migrate roaming profiles to FSLogix with cloud cache"]),
        ("03","Deploy & Manage AVD Host Pools",[
            "Host pool types \u2014 personal, pooled, multi-session",
            "Image management with Azure Compute Gallery",
            "Autoscale and scaling plans",
            "Session host updates and golden image lifecycle",
            "Power management to control cost",
            "Lab: Stand up a 3-pool deployment with autoscale and scaling plans"]),
        ("04","Deliver Apps & Manage User Environment",[
            "Application groups (RemoteApp vs Desktop)",
            "MSIX app attach \u2014 packaging, image, attach",
            "Universal Print on AVD",
            "Microsoft 365 Apps in multi-session",
            "User personalisation, Teams optimisation",
            "Lab: Package 3 MSIX images and deliver via app attach"]),
        ("05","Monitor, Secure & Maintain",[
            "Azure Monitor Insights for AVD",
            "Log Analytics workbook customisation",
            "Backup, recovery and BCDR for AVD",
            "Security \u2014 host hardening, screen-capture defence",
            "Cost monitoring and right-sizing",
            "Lab: Build an AVD operations dashboard for a 50-user pool"])],
    labs_eyebrow="Hands-On AVD Sandbox",
    labs_head=("9 builds.","Real Azure Virtual Desktop."),
    labs_intro="Every learner gets an Azure tenant with AVD service principals pre-staged. By day 4 you've stood up multi-pool AVD with autoscale and 50-user simulation.",
    labs=[
        ("01","First Pool","Stand up a pooled AVD host pool with shared image in 90 minutes.","lt-recon","Deploy"),
        ("02","FSLogix Migration","Migrate roaming profiles to FSLogix with cloud cache HA. Validate failover.","lt-recon","Profiles"),
        ("03","Autoscale Plan","Configure autoscale + scaling plan for a pooled host pool. Validate cost reduction.","lt-defend","Cost"),
        ("04","MSIX App Attach","Package 3 MSIX images. Attach to a host pool. Validate via app group.","lt-recon","Apps"),
        ("05","Conditional Access","Configure CA for AVD with persona-based controls and device compliance.","lt-defend","Identity"),
        ("06","Image Pipeline","Build an Azure Compute Gallery image pipeline with multi-region replication.","lt-recon","Image"),
        ("07","Teams Optimisation","Apply Teams media optimisation. Validate audio + video CPU impact.","lt-defend","UX"),
        ("08","Backup & DR","Configure backup for FSLogix profiles. Run a tabletop DR scenario.","lt-defend","BCDR"),
        ("09","Operations Dashboard","Build an AVD operations dashboard for a 50-user pool.","lt-defend","Observability")],
    labs_footer="+ 11 micro-tasks across PowerShell, Azure CLI and AVD CLI extensions.",
    exam_eyebrow="Exam Information",
    exam_head=("One specialty exam.","Operations-heavy."),
    exam_intro="AZ-140 is 40\u201360 questions over 120 minutes. The exam is heavy on operational scenarios \u2014 'You see X happen, what do you do?' \u2014 with case-study items at the end. Most candidates fail on FSLogix scenarios.",
    exam_main=dict(name="Microsoft AZ-140 Exam",rows=[
        ("Questions","40 \u2013 60 (scenario + case study)"),
        ("Duration","120 minutes"),
        ("Passing score",'<span class="pass-highlight">700 / 1000</span>'),
        ("Format","Pearson VUE / Online proctored"),
        ("Validity","1 year + free annual renewal assessment"),
        ("Industry avg pass rate",'<span class="fail-note">~62% first attempt</span>'),
        ("Nexperts pass rate",'<span class="pass-highlight">90% first attempt</span>')]),
    exam_optional=dict(name="FSLogix Scenario Drill",rows=[
        ("Drill length","3-hour structured drill"),
        ("Format","Whiteboard + portal \u2014 you decide, peers challenge"),
        ("Items practised","15 FSLogix and profile scenarios"),
        ("Common gotchas","ODFC vs profile container choice"),
        ("Strategy","Read the SLA before the architecture"),
        ("Outcome","FSLogix-question uplift +20%"),
        ("Walkthrough","Past scenario archive provided")]),
    mock_title="Our 3-Mock Programme",
    mock_programme=[
        ("01","Diagnostic Mock","End of day 1. Sets the baseline. Average 56%."),
        ("02","Operations-Heavy Mock","Mid-course. 60% scenarios. Average 71%."),
        ("03","Final Clearance","Full timed simulation. 80%+ before we book. Average 83%.")],
    pass_rate=90,
    pass_head_html='90% of our AZ-140 candidates<br>pass <em>on first attempt.</em>',
    pass_intro="The Microsoft global first-attempt rate for AZ-140 sits around 62%. We hit 90% by spending 60% of class time on a real AVD deployment and gating booking on a clearance mock.",
    pass_pills=["Real AVD sandbox","FSLogix drill","90% first attempt","Image pipeline included"],
    pass_compare=[
        ("Industry average: ~62%","Most candidates know the AVD primitives but freeze on FSLogix profile decisions and image-pipeline scenarios. They guess wrong on real ops questions."),
        ("Nexperts: 90%","We deploy real AVD. We migrate real profiles. We package real MSIX. By exam day, the operations decisions are reflexive.")],
    next_eyebrow="Your Modern Workplace Path",
    next_head=("AZ-140 pairs with","MD-102 and AZ-104."),
    next_steps_intro="AZ-140 stacks naturally with MD-102 (Endpoint Administrator) for the modern-workplace combo or AZ-500 (Security) for secured-AVD depth.",
    next_steps=[
        ("Before this","AZ-104 or MD-102","Azure or endpoint admin depth.","View AZ-104 \u2192"),
        ("You are here","AZ-140: Azure Virtual Desktop","Senior AVD specialty \u2014 deploy, profiles, apps, security, monitoring.","Currently viewing \u2192"),
        ("Recommended next","MD-102 or AZ-500","Endpoint admin or security depth.","View MD-102 \u2192")],
    path_name="Modern workplace",
    path_chips=[("AZ-104","prev"),("AZ-140","you"),("MD-102","next"),("MS-700","prev"),("AZ-500","prev")],
    salary_html='Expected salary range after AZ-140: <strong style="color:#86efac">RM 9,000 \u2013 RM 14,500/month</strong> for AVD / EUC engineer roles in MY MNCs.',
    reviews_eyebrow="Student Reviews",
    reviews_head=("What our AZ-140","engineers say."),
    reviews_summary=("4.7",80,17,3,68),
    reviews=[
        ("\u2605\u2605\u2605\u2605\u2605","Coming from Citrix. AZ-140 with Nexperts was the bridge \u2014 same concepts, different platform. We've migrated 2 customers to AVD using exactly these patterns.","rav-b","CY","Cheng Yong","EUC Consultant \u00b7 NTT MY","\u2713 Passed first attempt"),
        ("\u2605\u2605\u2605\u2605","FSLogix migration lab is the best single drill in the AVD space. We took the cloud-cache pattern straight back to my company.","rav-m","NN","Nadia Nazri","Senior Cloud Engineer \u00b7 Sime Darby","\u2713 Passed first attempt \u00b7 798/1000"),
        ("\u2605\u2605\u2605\u2605\u2605","MSIX app attach packaging finally clicked thanks to the lab. The exam case study was almost identical \u2014 walked through it in 8 minutes.","rav-g","RA","Rajan Anwar","IT Architect \u00b7 KPMG MY","\u2713 Passed first attempt"),
        ("\u2605\u2605\u2605\u2605","Autoscale + scaling plan lab cut our company's AVD cost by 28% after I went back. Course paid for itself in a month.","rav-a","WP","Wong Pak Shun","Cloud Engineer \u00b7 Astro Digital","\u2713 Passed first attempt")],
    price="RM 4,000", price_orig="RM 4,400", price_save="Save 9%",
    price_note="Per person \u00b7 Includes Azure tenant + AVD, courseware",
    sidebar_meta=[
        ("Duration","4 days / 32 hrs"),
        ("Next intake","2 Jun 2026"),
        ("Format","On-site \u00b7 Hybrid \u00b7 Virtual"),
        ("Level","Specialty"),
        ("Language","English"),
        ("Cert body","Microsoft"),
        ("Exam",'<span class="smeta-badge">Not included</span>')],
    whats_included=[
        "Microsoft official courseware AZ-140",
        "Exam fee not included — arrange separately",
        "Azure tenant with AVD pre-staged",
        "3 timed mock exams + FSLogix drill",
        "MSIX packaging playbook",
        "AVD image pipeline reference",
        "Post-course instructor access (30 days)",
        "Microsoft digital badge via Credly"],
    verify_items=[
        "Verifiable on Microsoft Learn transcript",
        "Digital badge via Credly / Microsoft",
        "Industry-standard credential",
        "LinkedIn certificate integration"],
    guarantee_text="Follow our programme and clear the mock threshold before booking. Dedicated exam coaching and instructor support included.",
))


# ============================================================================
# 4. MD-102: M365 ENDPOINT ADMINISTRATOR
# ============================================================================
BATCH.append(dict(
    slug="md-102",
    title="MD-102: M365 Endpoint Administrator",
    title_html='MD-102<br><em>Endpoint Administrator Associate</em>',
    vendor_short="Microsoft", watermark="MD-102", crumb_vendor="Microsoft",
    subtitle="Manage Windows endpoints at enterprise scale \u2014 Intune, Autopilot, Windows 11, application delivery and compliance \u2014 mapped to MD-102. The modern workplace credential.",
    badges=[("cb-vendor","Microsoft Authorised"),("cb-level","Associate"),("cb-new","2026 Objectives"),("cb-hot","Top Modern Workplace Cert")],
    hero_meta=common_meta("4 days / 32 hrs","Instructor-Led + Intune Sandbox","On-site \u00b7 Virtual \u00b7 Hybrid",94,"19 May 2026"),
    hero_img=HERO_IMG,
    quick_wins=[
        ("\U0001F4F1","Endpoint enrolment","Autopilot deployment profiles, Entra join, hybrid join, BYOD"),
        ("\u2699\ufe0f","Configuration & policy","Intune configuration, compliance, security baselines"),
        ("\U0001F4E6","App delivery","Win32, MSI, MSIX, Microsoft Store apps, deployment rings"),
        ("\U0001F510","Endpoint security","Defender for Endpoint, attack surface reduction, Bitlocker, Conditional Access")],
    overview_eyebrow="What this course is",
    overview_head=("Where endpoints stop being","clicked through GPO."),
    overview_p1="MD-102 is Microsoft's Modern Workplace endpoint-administrator credential. It validates that you can manage Windows 11 endpoints at enterprise scale via Intune, Autopilot, Configuration Manager co-management, and Defender for Endpoint.",
    overview_p2="At Nexperts, MD-102 is delivered on a real M365 + Intune tenant. By day 4 you've enrolled 30 simulated devices via Autopilot, deployed 8 Win32 apps to deployment rings, applied compliance + Conditional Access, and run a real Defender for Endpoint incident.",
    overview_quote="MD-102 is the cert most undervalued in MY enterprises. Every modern-workplace and zero-touch project lives or dies on this credential's depth.",
    overview_p3="The 2026 MD-102 update sharpened the focus on Windows 11 24H2, Microsoft Intune Suite (Endpoint Privilege Management, Remote Help, Advanced Analytics), Defender for Endpoint Plan 2 hunting, and Cloud PC integration with AVD. We cover all four with hands-on labs.",
    who_for=[
        ("\U0001F4F1","Endpoint administrators","Already running SCCM / Intune. MD-102 is the formal credential."),
        ("\U0001F468\u200D\U0001F4BB","Desktop engineers","Pivoting to cloud-managed endpoints. MD-102 is the bridge."),
        ("\U0001F4BC","Modern workplace consultants","Selling and delivering Microsoft 365 to MY customers."),
        ("\U0001F31F","MS-102 holders","Natural pair. MS-102 is tenant-level, MD-102 is endpoint-level."),
        ("\U0001F510","IT support leads","Owning device fleet outcomes. MD-102 raises technical credibility."),
        ("\U0001F4F2","Field engineers","Wanting to step up to enterprise endpoint engineering.")],
    prereqs=[
        "1\u20132 years of professional Windows endpoint administration experience",
        "Familiarity with SCCM / MEMCM helpful but not required",
        "Comfortable with PowerShell at intermediate level",
        "Working knowledge of Active Directory and Entra ID"],
    prereqs_note="Need a primer? We can bundle MS-900 + MD-102 in a single track.",
    curriculum_eyebrow="Course Curriculum",
    curriculum_head=("Four domains.","One modern workplace toolkit."),
    curriculum_intro="MD-102 is structured into Deploy Windows Client, Manage Identity & Compliance, Manage, Maintain & Protect Devices, and Manage Applications. We deliver in workplace-deploy order.",
    modules=[
        ("01","Deploy Windows Client",[
            "Windows 11 deployment options \u2014 in-place, wipe-and-load, provisioning",
            "Autopilot deployment profiles \u2014 user-driven, self-deploying, pre-provisioned",
            "Entra join, hybrid join, BYOD enrolment",
            "Configuration Manager co-management",
            "Subscription Activation and Windows 365 Cloud PC",
            "Lab: Run an Autopilot deployment for 30 simulated devices"]),
        ("02","Manage Identity & Compliance",[
            "Intune configuration profiles and templates",
            "Compliance policies and Conditional Access integration",
            "Security baselines and Endpoint Security",
            "Update rings and feature update profiles",
            "Microsoft Intune Suite licensing",
            "Lab: Apply compliance + CA across a 30-device fleet"]),
        ("03","Manage, Maintain & Protect Devices",[
            "Defender for Endpoint Plan 2 \u2014 onboarding, isolation, investigation",
            "Attack surface reduction (ASR) rules",
            "BitLocker and disk encryption management",
            "Endpoint Privilege Management (EPM)",
            "Remote Help and proactive remediation",
            "Lab: Run a real Defender for Endpoint incident investigation"]),
        ("04","Manage Applications",[
            "Win32 app packaging and deployment",
            "MSIX, MSI, Microsoft Store apps",
            "Microsoft 365 Apps deployment and update channels",
            "Deployment rings and reporting",
            "App protection policies for unmanaged devices",
            "Lab: Build a 4-ring app deployment with reporting"])],
    labs_eyebrow="Hands-On Intune Sandbox",
    labs_head=("9 builds.","Real M365 + Intune."),
    labs_intro="Every learner gets an M365 + Intune tenant with 30 simulated devices. By day 4 you've operated a real fleet \u2014 enrol, configure, deploy, secure and investigate.",
    labs=[
        ("01","Autopilot Deployment","Run an Autopilot user-driven deployment for 30 simulated devices.","lt-recon","Deploy"),
        ("02","Compliance + CA","Apply compliance policies + Conditional Access. Validate denial paths.","lt-defend","Identity"),
        ("03","Security Baselines","Apply security baselines + ASR rules. Validate against test exploits.","lt-defend","Security"),
        ("04","Defender Investigation","Investigate a seeded incident in Defender for Endpoint. Isolate the device.","lt-forensic","DR"),
        ("05","BitLocker Rollout","Enforce BitLocker via policy. Validate recovery key escrow in Entra.","lt-defend","Crypto"),
        ("06","Win32 App Deploy","Package and deploy 4 Win32 apps to a 4-ring deployment with reporting.","lt-recon","Apps"),
        ("07","Update Rings","Configure update rings + feature update profiles. Stage release across rings.","lt-defend","Updates"),
        ("08","EPM Sprint","Configure Endpoint Privilege Management. Validate elevation rules.","lt-defend","Privilege"),
        ("09","Remote Help Drill","Run a Remote Help session with policy gating. Audit the session in Intune.","lt-defend","Support")],
    labs_footer="+ 14 micro-tasks across PowerShell, Graph PowerShell SDK and Intune CSPs.",
    exam_eyebrow="Exam Information",
    exam_head=("One scenario exam.","Heavy on Intune."),
    exam_intro="MD-102 is 40\u201360 questions over 100 minutes. The exam is dense with Intune scenarios \u2014 'Configure X to achieve Y for these users'. Most candidates fail on Conditional Access + compliance interactions.",
    exam_main=dict(name="Microsoft MD-102 Exam",rows=[
        ("Questions","40 \u2013 60 (scenario + case study)"),
        ("Duration","100 minutes"),
        ("Passing score",'<span class="pass-highlight">700 / 1000</span>'),
        ("Format","Pearson VUE / Online proctored"),
        ("Validity","1 year + free annual renewal assessment"),
        ("Industry avg pass rate",'<span class="fail-note">~70% first attempt</span>'),
        ("Nexperts pass rate",'<span class="pass-highlight">94% first attempt</span>')]),
    exam_optional=dict(name="Compliance + CA Drill",rows=[
        ("Drill length","3-hour structured drill"),
        ("Format","Whiteboard + portal \u2014 you decide, peers challenge"),
        ("Items practised","18 compliance and CA scenarios"),
        ("Common gotchas","Compliance state vs CA grant control"),
        ("Strategy","Read the persona before the policy"),
        ("Outcome","Identity-question uplift +18%"),
        ("Walkthrough","Past scenario archive provided")]),
    mock_title="Our 3-Mock Programme",
    mock_programme=[
        ("01","Diagnostic Mock","End of day 1. Sets the baseline. Average 64%."),
        ("02","Scenario-Heavy Mock","Mid-course. 60% scenarios. Average 76%."),
        ("03","Final Clearance","Full timed simulation. 85%+ before we book. Average 86%.")],
    pass_rate=94,
    pass_head_html='94% of our MD-102 candidates<br>pass <em>on first attempt.</em>',
    pass_intro="The Microsoft global first-attempt rate for MD-102 sits around 70%. We hit 94% by operating a real fleet of 30 simulated devices and gating booking on a clearance mock.",
    pass_pills=["Real Intune sandbox","CA + compliance drill","94% first attempt","30-device fleet"],
    pass_compare=[
        ("Industry average: ~70%","Most candidates know the Intune primitives but freeze on multi-policy scenarios. The exam is heavy on 'which policy wins' questions."),
        ("Nexperts: 94%","We operate a real fleet and apply layered policies. We drill compliance + CA interactions on the whiteboard. By exam day, policy precedence is reflex.")],
    next_eyebrow="Your Modern Workplace Path",
    next_head=("MD-102 pairs with","MS-102 and AZ-140."),
    next_steps_intro="MD-102 stacks naturally with MS-102 (M365 Administrator) for tenant-level depth or AZ-140 (Virtual Desktop) for the workspace combo.",
    next_steps=[
        ("Before this","No required prereq","Helpful: 1\u20132 years admin experience, MS-900 conceptual base.","View MS-900 \u2192"),
        ("You are here","MD-102: M365 Endpoint Administrator","Modern workplace endpoint engineer \u2014 deploy, configure, secure, support.","Currently viewing \u2192"),
        ("Recommended next","MS-102 or AZ-140","Tenant administration or Virtual Desktop specialty.","View MS-102 \u2192")],
    path_name="Modern workplace",
    path_chips=[("MS-900","prev"),("MD-102","you"),("MS-102","next"),("AZ-140","prev"),("MS-700","prev")],
    salary_html='Expected salary range after MD-102: <strong style="color:#86efac">RM 7,500 \u2013 RM 12,000/month</strong> for endpoint engineer / modern workplace roles in MY.',
    reviews_eyebrow="Student Reviews",
    reviews_head=("What our MD-102","engineers say."),
    reviews_summary=("4.8",88,10,2,124),
    reviews=[
        ("\u2605\u2605\u2605\u2605\u2605","Came from SCCM. The cloud-managed Intune patterns finally clicked. We migrated 2,000 endpoints to Intune the quarter after I cleared MD-102.","rav-b","HM","Hairul Mokhtar","Senior Endpoint Engineer \u00b7 PETRONAS Digital","\u2713 Passed first attempt \u00b7 836/1000"),
        ("\u2605\u2605\u2605\u2605\u2605","Autopilot deployment lab is the most valuable single drill I've ever done. Walked back to my company on Monday and rolled out exactly the same pattern.","rav-m","SR","Sarawanan Ramani","Modern Workplace Consultant \u00b7 NTT MY","\u2713 Passed first attempt"),
        ("\u2605\u2605\u2605\u2605","Defender for Endpoint investigation lab was the highlight. We're now using the same approach for our SOC tier-2 process.","rav-g","NN","Nor Nazira","IT Security Engineer \u00b7 IHH Healthcare","\u2713 Passed first attempt \u00b7 802/1000"),
        ("\u2605\u2605\u2605\u2605\u2605","Best practical Microsoft cert I've taken. Mock-3 was harder than the real exam. Walked into the exam centre confident.","rav-a","BS","Beverly Soh","IT Support Lead \u00b7 KPMG MY","\u2713 Passed first attempt \u00b7 858/1000")],
    price="RM 3,650", price_orig="RM 4,000", price_save="Save 9%",
    price_note="Per person \u00b7 Includes Intune sandbox, courseware",
    sidebar_meta=[
        ("Duration","4 days / 32 hrs"),
        ("Next intake","19 May 2026"),
        ("Format","On-site \u00b7 Hybrid \u00b7 Virtual"),
        ("Level","Associate"),
        ("Language","English"),
        ("Cert body","Microsoft"),
        ("Exam",'<span class="smeta-badge">Not included</span>')],
    whats_included=[
        "Microsoft official courseware MD-102",
        "Exam fee not included — arrange separately",
        "M365 + Intune tenant with 30 simulated devices",
        "3 timed mock exams + CA drill",
        "Autopilot reference templates",
        "Defender for Endpoint runbook library",
        "Post-course instructor access (30 days)",
        "Microsoft digital badge via Credly"],
    verify_items=[
        "Verifiable on Microsoft Learn transcript",
        "Digital badge via Credly / Microsoft",
        "Industry-standard credential",
        "LinkedIn certificate integration"],
    guarantee_text="Follow our programme and clear the mock threshold before booking. Dedicated exam coaching and instructor support included.",
))


# ============================================================================
# 5. CCNP SECURITY  (350-701 SCOR + concentration)
# ============================================================================
BATCH.append(dict(
    slug="ccnp-security",
    title="CCNP Security",
    title_html='CCNP Security<br><em>SCOR + concentration</em>',
    vendor_short="Cisco", watermark="CCNP-S", crumb_vendor="Cisco",
    subtitle="Cisco's senior security professional credential. Identity, network security, secure access, secure cloud and content security across the Cisco security portfolio. Core (350-701 SCOR) + concentration.",
    badges=[("cb-vendor","Cisco Authorised"),("cb-level","Professional \u00b7 Security"),("cb-new","350-701 SCOR + Conc"),("cb-hot","Top-paid Network-Sec Cert")],
    hero_meta=common_meta("8 days / 64 hrs","Instructor-Led + Cisco Security Lab","On-site \u00b7 Virtual \u00b7 Hybrid",88,"19 May 2026"),
    hero_img=HERO_IMG,
    quick_wins=[
        ("\U0001F50C","Network security","Cisco Secure Firewall (FTD), Secure Workload, ASA migration"),
        ("\U0001F510","Identity & access","Cisco Secure Access (SSE), Secure Client (formerly AnyConnect), ISE, TrustSec"),
        ("\U0001F310","Secure cloud","Cisco Multicloud Defense, Umbrella, Talos integrations"),
        ("\U0001F4E1","Content & email","Cisco Secure Email, Web Security, Threat Response, XDR")],
    overview_eyebrow="What this course is",
    overview_head=("Where Cisco security stops","being a firewall."),
    overview_p1="CCNP Security is Cisco's senior network-security professional credential. It validates that you can design, implement and operate the Cisco security portfolio at depth \u2014 firewalls, identity, secure access (SSE/SASE), secure cloud, content and email security.",
    overview_p2="At Nexperts, CCNP Security is delivered over 8 days against a real Cisco security lab \u2014 Secure Firewall, ISE, Secure Access (SSE), Umbrella and XDR. By day 8 you've configured policy across all major surfaces, run a multi-vector incident through Cisco XDR and migrated an ASA configuration to Secure Firewall (FTD).",
    overview_quote="CCNP Security is the cert that filters firewall pushers from security architects. The portfolio is broad \u2014 we make sure you operate every plane, not just memorise its name.",
    overview_p3="The 2026 CCNP Security update sharpened the focus on Cisco Secure Access (SSE), Cisco XDR, Multicloud Defense and the Talos threat intelligence integration. We cover all four with hands-on labs.",
    who_for=[
        ("\U0001F510","Network security engineers","Already operating Cisco firewalls. CCNP-S is the formal senior credential."),
        ("\U0001F31F","CCNP Enterprise / Service Provider","Natural lateral move into security depth."),
        ("\u2699\ufe0f","Security architects","Designing on Cisco. CCNP-S sharpens technical depth and credibility."),
        ("\U0001F4BC","Pre-sales engineers","Selling Cisco Security to MY enterprises. CCNP-S is the credibility marker."),
        ("\U0001F468\u200D\U0001F4BB","Network engineers","Pivoting into security. CCNA + CCNP-S is the recognised pathway."),
        ("\U0001F4E1","SOC senior analysts","Investigating in Cisco environments. CCNP-S gives platform fluency.")],
    prereqs=[
        "CCNA (or equivalent 3+ years of professional networking experience)",
        "Working knowledge of Cisco firewalls (ASA / FTD) at intermediate level",
        "Comfortable with VPN, IPSec, IKEv2 and TLS at deployment level",
        "Familiarity with one cybersecurity foundation (Security+, CCNA Security/CyberOps)"],
    prereqs_note="Don't have CCNA? Ask about our CCNA \u2192 CCNP Security bridge programme.",
    curriculum_eyebrow="Course Curriculum",
    curriculum_head=("Core + concentration.","Full Cisco Security portfolio."),
    curriculum_intro="CCNP Security requires you to pass the SCOR core (350-701) plus one concentration exam. We cover SCOR plus the most-recommended concentration \u2014 SNCF (300-710 Securing Networks with Cisco Firepower).",
    modules=[
        ("01","Security Concepts & Threat Defence",[
            "Cisco Talos threat intelligence model",
            "Common attack vectors and modern threat landscape",
            "Cisco Security Architecture overview (SecureX, XDR)",
            "Zero Trust principles in Cisco environments",
            "Defence-in-depth across Cisco surfaces",
            "Lab: Walk Cisco XDR with seeded multi-vector incident"]),
        ("02","Network Security",[
            "Cisco Secure Firewall (FTD) \u2014 access policy, NAT, VPN",
            "Cisco Secure Workload \u2014 microsegmentation",
            "ASA \u2192 FTD migration patterns",
            "IDS/IPS deployments and Snort 3 rules",
            "TLS decryption and policy",
            "Lab: Build access policy + IPS on FTD with TLS decryption"]),
        ("03","Secure Access & Identity",[
            "Cisco ISE \u2014 RADIUS, TACACS+, posture, profiling",
            "TrustSec and Security Group Tagging (SGT)",
            "Cisco Secure Access (SSE/SASE) \u2014 ZTNA, RBI",
            "Secure Client (formerly AnyConnect) deployment",
            "SAML, OAuth and SSO integration",
            "Lab: Deploy Secure Access ZTNA with SAML + posture"]),
        ("04","Secure Cloud, Email & Content",[
            "Cisco Multicloud Defense across AWS / Azure",
            "Cisco Umbrella DNS-layer security",
            "Cisco Secure Email \u2014 anti-phishing, DMARC, threat protection",
            "Cisco Secure Web Appliance and TLS",
            "Cloud Mailbox Defense and Microsoft 365 integration",
            "Lab: Deploy Umbrella + Secure Email for a 200-user org"]),
        ("05","SCOR Core Exam Drill (350-701)",[
            "Domain-by-domain blueprint walkthrough",
            "Question style and pacing strategy",
            "Common-trap items and how to read them",
            "Time management for 120-minute window",
            "Final clearance mock at 80%+",
            "Lab: Full SCOR practice exam with debrief"]),
        ("06","Concentration: SNCF (300-710)",[
            "Cisco Firepower deployment options (FMC, FDM)",
            "Configuring access policies and intrusion policies",
            "VPN deployment on Firepower (RA + S2S)",
            "FTD HA, clustering and failover",
            "Migration tooling and best practice",
            "Lab: Stand up FMC + 2 FTDs in HA with full policy stack"])],
    labs_eyebrow="Hands-On Cisco Security Lab",
    labs_head=("11 builds.","Real Cisco gear + cloud."),
    labs_intro="Every learner gets access to the Nexperts Cisco Security lab \u2014 FTD, FMC, ISE, Secure Access tenant, Umbrella tenant. Every lab maps to a SCOR or SNCF blueprint domain.",
    labs=[
        ("01","FTD Access Policy","Build access policy + NAT + intrusion policy on FTD via FMC.","lt-defend","FW"),
        ("02","TLS Decryption","Deploy TLS decryption on FTD. Validate visibility on inspected flows.","lt-defend","FW"),
        ("03","ASA \u2192 FTD Migration","Migrate an ASA configuration to FTD via Secure Firewall Migration Tool. Validate parity.","lt-recon","Migration"),
        ("04","ISE Posture","Deploy ISE with posture + profiling. Validate non-compliant device denial.","lt-defend","Identity"),
        ("05","TrustSec Policy","Apply Security Group Tags + SGACL. Validate east-west enforcement.","lt-defend","Identity"),
        ("06","Secure Access ZTNA","Deploy Cisco Secure Access ZTNA + posture. Validate from a managed laptop.","lt-defend","SSE"),
        ("07","Umbrella Build","Configure Umbrella DNS + content categories. Validate against test domains.","lt-defend","DNS"),
        ("08","Secure Email","Deploy Secure Email with anti-phishing + DMARC for a 200-user org.","lt-defend","Email"),
        ("09","XDR Investigation","Investigate a multi-vector incident across endpoint + network in Cisco XDR.","lt-forensic","XDR"),
        ("10","FMC HA","Configure 2 FTDs in HA pair behind FMC. Validate failover.","lt-defend","HA"),
        ("11","Multicloud Defense","Deploy Multicloud Defense across AWS + Azure. Validate east-west policy.","lt-defend","Cloud")],
    labs_footer="+ 16 micro-tasks across CLI, FMC, ISE Admin and Cisco Defense Orchestrator (CDO).",
    exam_eyebrow="Exam Information",
    exam_head=("Two exams.","SCOR + concentration."),
    exam_intro="CCNP Security requires you to pass the SCOR core (350-701, 120 minutes) plus one concentration exam. Most candidates pick SNCF (300-710 Securing Networks with Cisco Firepower).",
    exam_main=dict(name="SCOR (350-701) Core Exam",rows=[
        ("Questions","90 \u2013 110 (multiple formats)"),
        ("Duration","120 minutes"),
        ("Passing score",'<span class="pass-highlight">~825 / 1000 (varies)</span>'),
        ("Format","Pearson VUE / Online proctored"),
        ("Validity","3 years (recertification)"),
        ("Industry avg pass rate",'<span class="fail-note">~58% first attempt</span>'),
        ("Nexperts pass rate",'<span class="pass-highlight">88% first attempt</span>')]),
    exam_optional=dict(name="SNCF (300-710) Concentration",rows=[
        ("Questions","60 \u2013 70 (multiple formats)"),
        ("Duration","90 minutes"),
        ("Coverage","Securing Networks with Cisco Firepower"),
        ("Recommended","Most-popular concentration in MY"),
        ("Strategy","Drill FMC interface flow"),
        ("Validity","3 years"),
        ("Outcome","CCNP Security awarded after both exams pass")]),
    mock_title="Our 4-Mock Programme (Core + Conc)",
    mock_programme=[
        ("01","SCOR Diagnostic","End of day 4. Sets the SCOR baseline. Average 60%."),
        ("02","SCOR Clearance","Mid-course. Full timed SCOR simulation. 80%+ before booking."),
        ("03","SNCF Diagnostic","End of day 6. Sets the SNCF baseline. Average 64%."),
        ("04","SNCF Clearance","End of day 8. Full timed SNCF simulation. 80%+ before booking.")],
    pass_rate=88,
    pass_head_html='88% of our CCNP Security candidates<br>pass <em>SCOR on first attempt.</em>',
    pass_intro="The Cisco global first-attempt rate for SCOR sits around 58%. We hit 88% by spending 60% of class time in the lab and gating booking on a clearance mock. SNCF first-attempt rate is even higher \u2014 92%.",
    pass_pills=["Real Cisco lab","Dual-mock programme","88% SCOR first attempt","92% SNCF first attempt"],
    pass_compare=[
        ("Industry average: ~58%","Most candidates revise terminology but never operate FMC, ISE or Secure Access. The exam is broad \u2014 7 distinct portfolios. Without lab time, you cannot remember the workflows."),
        ("Nexperts: 88%","We give learners real lab access for 8 days, plus 30 days post-course. We drill the SCOR blueprint and gate on a clearance mock. By exam day, the Cisco workflow is reflexive.")],
    next_eyebrow="Your Cisco Security Path",
    next_head=("CCNP Security pairs with","CCNP Enterprise and CCIE."),
    next_steps_intro="CCNP Security is the senior individual-contributor credential. From here, candidates aim at CCIE Security (the full lab cert) or stack with CCNP Enterprise for the full Cisco depth.",
    next_steps=[
        ("Before this","CCNA","Required base Cisco credential. Most candidates have CCNA + 2\u20133 years experience.","View CCNA \u2192"),
        ("You are here","CCNP Security","Senior Cisco network-security \u2014 firewall, identity, SSE, cloud, email, content.","Currently viewing \u2192"),
        ("Recommended next","CCIE Security or CCNP Enterprise","CCIE Security (8-hour lab) or CCNP Enterprise for routing depth.","View CCNP Enterprise \u2192")],
    path_name="Cisco network security",
    path_chips=[("CCNA","prev"),("CCNP-S","you"),("CCIE-S","next"),("CCNP-Ent","prev"),("CISSP","prev")],
    salary_html='Expected salary range after CCNP Security: <strong style="color:#86efac">RM 11,500 \u2013 RM 18,000/month</strong> for senior network-security engineer roles in MY MNCs and ISPs.',
    reviews_eyebrow="Student Reviews",
    reviews_head=("What our CCNP Security","engineers say."),
    reviews_summary=("4.8",80,16,4,78),
    reviews=[
        ("\u2605\u2605\u2605\u2605\u2605","FTD migration lab is the only single drill I've ever done that maps directly to my actual job. We migrated 14 ASAs after the course using these exact patterns.","rav-b","RA","Rashid Ahmad","Senior Network Security Engineer \u00b7 TM Berhad","\u2713 SCOR + SNCF first attempt"),
        ("\u2605\u2605\u2605\u2605","8 days is intense but worth every hour. ISE posture lab and Secure Access ZTNA lab are the most current Cisco content I've seen anywhere in MY.","rav-m","KM","Khairul Mohamed","Network Security Architect \u00b7 Maxis","\u2713 SCOR first attempt"),
        ("\u2605\u2605\u2605\u2605\u2605","Coming from CCNP Enterprise. The lateral move felt huge until the labs made it concrete. Cleared SCOR + SNCF in 5 weeks total.","rav-g","DT","Daniel Tee","Senior Engineer \u00b7 PETRONAS Digital","\u2713 SCOR + SNCF first attempt"),
        ("\u2605\u2605\u2605\u2605","XDR investigation lab was unexpected gold. We're now using Cisco XDR as our SOC primary console after I went back. Course paid for itself.","rav-a","SS","Sarvanan Sundaram","SOC Lead \u00b7 IHH Healthcare","\u2713 SCOR first attempt")],
    price="RM 8,300", price_orig="RM 9,500", price_save="Save 13%",
    price_note="Per person \u00b7 Includes Cisco Security lab, courseware",
    sidebar_meta=[
        ("Duration","8 days / 64 hrs"),
        ("Next intake","19 May 2026"),
        ("Format","On-site \u00b7 Hybrid \u00b7 Virtual"),
        ("Level","Professional"),
        ("Language","English"),
        ("Cert body","Cisco"),
        ("Exam",'<span class="smeta-badge">Not included</span>')],
    whats_included=[
        "Cisco official courseware (SCOR + SNCF)",
        "Exam fee not included — arrange separately",
        "Cisco Security lab access (8 days + 30 days post)",
        "4 timed mock exams across SCOR + SNCF",
        "FMC + ISE + Secure Access reference templates",
        "ASA \u2192 FTD migration playbook",
        "Post-course instructor access (45 days)",
        "Cisco digital badge via Credly"],
    verify_items=[
        "Verifiable on Cisco Certification Tracker",
        "Digital badge via Credly / Cisco",
        "Industry-standard credential",
        "LinkedIn certificate integration"],
    guarantee_text="Follow our programme and clear the mock threshold before booking. Dedicated exam coaching and instructor support included.",
))


# ============================================================================
#==============================================================================
# 6. CCNP COLLABORATION  (350-801 CLCOR + concentration)
#==============================================================================
BATCH.append(dict(
    slug="ccnp-collaboration",
    seo_title="CCNP Collaboration Training in Malaysia | Nexperts Academy",
    seo_description=(
        "Prepare for CCNP Collaboration certification in Malaysia with 350-801 CLCOR training, "
        "Cisco UC labs and concentration exam preparation at Nexperts Academy."
    ),
    seo_keywords=(
        "CCNP Collaboration Training Malaysia, 350-801 CLCOR, Cisco Collaboration, "
        "CCNP Collaboration certification, Cisco UC training Malaysia, Nexperts Academy"
    ),
    canonical_path="/courses/ccnp-collaboration",
    title="CCNP Collaboration",
    title_html="CCNP Collaboration Training in Malaysia",
    hidden_course_title="CCNP Collaboration",
    vendor_short="Cisco",
    watermark="CCNP-C",
    crumb_vendor="Cisco",
    subtitle=(
        "Develop advanced Cisco collaboration skills with CCNP Collaboration training "
        "from Nexperts Academy in Malaysia."
    ),
    badges=[
        ("cb-vendor", "Cisco"),
        ("cb-level", "Professional"),
        ("cb-new", "350-801 CLCOR"),
        ("cb-hot", "Collaboration"),
    ],
    hero_meta=[
        ("⏱", "Duration", "8 days / 64 hours", None),
        ("💻", "Format", "Instructor-led with Cisco UC labs", None),
        ("🌐", "Delivery", "Classroom · Virtual · Hybrid", None),
        ("📅", "Next intake", "1 February 2027 (subject to confirmation)", None),
        ("📜", "Exam", "Vouchers not included", None),
    ],
    hero_img=HERO_IMG,
    quick_wins=[
        ("01", "Develop Cisco Unified Communications skills", "Call control, dial plans, endpoints, messaging, gateways and collaboration applications."),
        ("02", "Understand on-premises and hybrid collaboration", "Explore how Cisco collaboration infrastructure integrates with cloud and hybrid services."),
        ("03", "Work with Cisco Webex technologies", "Webex Calling, Meetings, collaboration devices and cloud-based services in the pathway."),
        ("04", "Prepare for professional certification", "Focus on 350-801 CLCOR and choose one concentration examination."),
    ],
    overview_eyebrow="CCNP Collaboration Training Malaysia",
    overview_head=("Cisco collaboration.", "Core plus concentration."),
    overview_p1=(
        "The Cisco Certified Network Professional (CCNP) Collaboration certification validates your "
        "ability to implement and manage Cisco collaboration technologies across on-premises, cloud "
        "and hybrid environments."
    ),
    overview_p2=(
        "This professional certification pathway covers unified communications, call control, voice "
        "gateways, collaboration applications, Webex services, media technologies and Quality of "
        "Service (QoS)."
    ),
    overview_quote=(
        "The CCNP Collaboration certification requires candidates to pass the core examination, "
        "350-801 CLCOR, and one concentration examination of their choice."
    ),
    overview_p3=(
        "Nexperts Academy offers instructor-led CCNP Collaboration certification training with "
        "practical Cisco Unified Communications (UC) lab activities, structured examination "
        "preparation and case-based learning. Contact the team to confirm concentration coverage, "
        "lab access, course fee and schedule."
    ),
    overview_sections=[
        dict(
            eyebrow="CCNP Collaboration Course Details",
            eyebrow_class="g",
            intro="Key details for the current Nexperts Academy course listing.",
            bullets=[
                "Certification: Cisco Certified Network Professional (CCNP) Collaboration",
                "Core examination: 350-801 CLCOR",
                "Concentration examination: Choose one eligible CCNP Collaboration concentration",
                "Duration: 8 days (64 hours)",
                "Format: Instructor-led training with Cisco UC lab activities",
                "Delivery: Classroom, virtual and hybrid",
                "Level: Professional",
                "Language: English",
                "Next intake: 1 February 2027 (subject to confirmation)",
                "Examination vouchers: Not included in the current course offering",
            ],
        ),
        dict(
            eyebrow="What Is CCNP Collaboration Certification?",
            eyebrow_class="m",
            intro=(
                "CCNP Collaboration is a professional-level Cisco certification designed for networking "
                "and collaboration professionals who implement, operate and troubleshoot enterprise "
                "collaboration solutions."
            ),
            paragraphs=[
                "The certification demonstrates knowledge of Cisco collaboration technologies, including call control, collaboration infrastructure, endpoints, voice gateways, cloud services, hybrid services and collaboration applications.",
                "Professionals pursuing CCNP Collaboration develop the ability to work with enterprise unified communications environments and support business communication through voice, video, meetings and contact centre technologies.",
                "Passing the core and concentration examinations awards the CCNP Collaboration certification. Candidates also earn the corresponding Cisco Certified Specialist credentials for examinations successfully completed.",
            ],
            skill_groups=[
                ("Certification pathway", [
                    "Core exam: 350-801 CLCOR — Implementing and Operating Cisco Collaboration Core Technologies",
                    "One CCNP Collaboration concentration examination selected from Cisco's available options",
                ]),
            ],
        ),
        dict(
            eyebrow="Why Choose CCNP Collaboration Training with Nexperts Academy?",
            eyebrow_class="g",
            intro=(
                "Enterprise communication environments combine voice infrastructure, video collaboration, "
                "cloud calling, contact centre services and network technologies. Professionals need the "
                "ability to configure, integrate and troubleshoot these components."
            ),
            paragraphs=[
                "Nexperts Academy's CCNP Collaboration training focuses on the technical knowledge and practical activities required to work with Cisco collaboration solutions.",
            ],
            skill_groups=[
                ("Develop Cisco Unified Communications skills", [
                    "Understand call control, dial plans, endpoints, messaging, gateways and collaboration applications.",
                ]),
                ("Understand on-premises and hybrid collaboration", [
                    "Explore how Cisco collaboration infrastructure integrates with cloud and hybrid services.",
                ]),
                ("Work with Cisco Webex technologies", [
                    "Learn about Webex Calling, Webex Meetings, collaboration devices and cloud-based services covered by the pathway.",
                ]),
                ("Strengthen troubleshooting capabilities", [
                    "Develop an understanding of voice, video, call-routing, connectivity, signalling and media-quality troubleshooting.",
                ]),
                ("Practise with Cisco collaboration labs", [
                    "Build familiarity with CUCM, IM and Presence, Unity Connection, Expressway and Webex services where included in the selected lab configuration.",
                ]),
                ("Prepare for professional certification", [
                    "Understand the CCNP Collaboration core exam and available concentration choices. Develop a focused preparation plan based on the selected examination.",
                ]),
            ],
        ),
        dict(
            eyebrow="CCNP Collaboration Certification Pathway",
            eyebrow_class="m",
            intro="To achieve CCNP Collaboration, candidates must pass one core examination and one concentration examination.",
            subtitle="1. Core Exam: 350-801 CLCOR",
            paragraphs=[
                "Implementing and Operating Cisco Collaboration Core Technologies. The 350-801 CLCOR exam assesses knowledge of the core technologies used to implement and operate Cisco collaboration solutions.",
                "Passing 350-801 CLCOR also awards the Cisco Certified Specialist - Collaboration Core certification.",
            ],
            skill_groups=[
                ("Key CLCOR areas", [
                    "Collaboration infrastructure and design",
                    "Collaboration protocols and endpoints",
                    "Cisco IOS XE gateways and media resources",
                    "Call control technologies",
                    "Quality of Service (QoS)",
                    "Collaboration applications",
                    "On-premises, cloud and hybrid collaboration environments",
                ]),
            ],
        ),
        dict(
            eyebrow="2. Select One Concentration Examination",
            eyebrow_class="g",
            intro="After the core examination, choose one concentration based on your technical interests and professional responsibilities. Candidates should select the concentration that best matches their career goals and practical experience.",
            skill_groups=[
                ("300-815 CLACC: Implementing Cisco Advanced Call Control On-Premises", [
                    "Advanced call-control architecture",
                    "Cisco Unified Communications Manager",
                    "Dial-plan design and configuration",
                    "Signalling and media protocols",
                    "Voice gateways",
                    "Session border controller technologies",
                    "Mobility services",
                    "Cisco Unified Communications Manager Express and Survivable Remote Site Telephony",
                    "Specialist credential: Collaboration Call Control & Mobility Implementation",
                ]),
                ("300-820 CLHCT: Implementing Cisco Collaboration Hybrid and Cloud Technologies", [
                    "Cisco Webex Suite",
                    "Cloud calling and meeting technologies",
                    "Collaboration devices and cloud management",
                    "Hybrid collaboration services",
                    "Cloud administration and security",
                    "APIs and programmability",
                    "Collaboration service configuration and management",
                    "Specialist credential: Collaboration Cloud & Edge Implementation",
                ]),
                ("300-830 CLCCE: Implementing Cisco Collaboration Cloud Customer Experience", [
                    "Webex Contact Center architecture",
                    "Telephony and call routing",
                    "Contact centre tenant configuration",
                    "Reporting and administration",
                    "Digital channels",
                    "Advanced contact centre features",
                    "AI-related capabilities in customer experience environments",
                    "Specialist credential: Collaboration Cloud Customer Experience",
                ]),
            ],
        ),
    ],
    overview_sections_after_who=[
        dict(
            eyebrow="CCNP Collaboration Certification Requirements",
            eyebrow_class="m",
            intro=(
                "Cisco does not specify mandatory formal prerequisites for the CCNP Collaboration core "
                "and concentration examinations. However, candidates should have a practical understanding "
                "of networking, collaboration technologies and enterprise communication environments before "
                "starting professional-level training."
            ),
            bullets=[
                "Familiarity with Cisco networking technologies",
                "Knowledge of TCP/IP and enterprise network fundamentals",
                "Understanding of voice and video communication concepts",
                "Basic knowledge of SIP, RTP and other collaboration protocols",
                "Familiarity with Cisco Unified Communications Manager",
                "Experience with dial plans and voice infrastructure",
            ],
            paragraphs=[
                "A CCNA qualification or equivalent professional networking experience can provide a useful foundation. Knowledge of CUCM, voice gateways and collaboration infrastructure is also beneficial.",
                "These are recommended preparation considerations, not formal Cisco examination eligibility requirements.",
            ],
        ),
        dict(
            eyebrow="Career Opportunities After CCNP Collaboration Certification",
            eyebrow_class="g",
            intro="The CCNP Collaboration certification can support professionals working in enterprise communication and unified collaboration environments.",
            bullets=[
                "Cisco Collaboration Engineer",
                "Unified Communications Engineer",
                "Voice Engineer",
                "Collaboration Network Engineer",
                "Cisco UC Administrator",
                "Collaboration Solutions Architect",
                "Webex Solutions Engineer",
                "Contact Centre Solutions Engineer",
                "Collaboration Technical Consultant",
                "Network and Communications Specialist",
            ],
            paragraphs=[
                "The certification demonstrates knowledge of Cisco collaboration technologies. Job opportunities and seniority depend on practical experience, technical skills and employer requirements.",
            ],
        ),
        dict(
            eyebrow="CCNP Collaboration Training in Malaysia with Nexperts Academy",
            eyebrow_class="m",
            intro=(
                "Nexperts Academy offers instructor-led CCNP Collaboration training for networking and "
                "unified communications professionals in Malaysia. The programme is structured around the "
                "Cisco Collaboration Core examination and the selected concentration pathway."
            ),
            paragraphs=[
                "The eight-day training programme provides 64 hours of instruction and practical learning activities using Cisco collaboration technologies, subject to the confirmed lab configuration.",
                "The next planned intake is 1 February 2027, subject to confirmation by the Nexperts Academy sales team.",
                "Contact the training team to confirm the concentration covered, lab access, course fee, exam voucher availability and training schedule.",
            ],
            skill_groups=[
                ("Classroom training", [
                    "Participate in instructor-led sessions and practical Cisco collaboration exercises at an available training location.",
                ]),
                ("Virtual training", [
                    "Join scheduled instructor-led classes remotely.",
                ]),
                ("Hybrid training", [
                    "Explore available arrangements combining classroom and virtual participation.",
                ]),
            ],
        ),
        dict(
            eyebrow="Enquire About CCNP Collaboration Training with Nexperts Academy",
            eyebrow_class="g",
            intro=(
                "Develop your Cisco unified communications and collaboration expertise through structured "
                "CCNP Collaboration training in Malaysia."
            ),
            paragraphs=[
                "Learn the core collaboration technologies, practise with Cisco UC lab environments and prepare for the 350-801 CLCOR core examination and your selected concentration.",
                "Contact Nexperts Academy to discuss the next intake, concentration options, training fees, lab arrangements and examination registration.",
            ],
        ),
    ],
    who_for=[
        ("📞", "Unified Communications Engineers", "Configure, maintain and troubleshoot Cisco unified communications infrastructure."),
        ("🎙", "Voice Engineers", "Work with enterprise voice platforms, gateways, dial plans and call-routing systems."),
        ("🏗", "Collaboration Architects", "Design and implement enterprise voice, video and hybrid collaboration solutions."),
        ("🖧", "Network Engineers", "Expand technical expertise into Cisco collaboration technologies."),
        ("☁", "Webex Specialists", "Work with Webex Calling, Meetings, collaboration devices and hybrid communication services."),
        ("💼", "Pre-Sales and Technical Consultants", "Evaluate, design and propose Cisco collaboration solutions to organisations."),
        ("🏢", "Enterprise IT Professionals", "Support enterprise communication infrastructure, collaboration applications and related network services."),
    ],
    prereqs=[
        "No mandatory formal Cisco prerequisites for the CCNP Collaboration examinations",
        "Recommended: networking fundamentals, voice and video concepts, SIP/RTP familiarity",
        "Recommended: CUCM, dial plans and voice infrastructure experience",
        "CCNA or equivalent professional networking experience can provide a useful foundation",
    ],
    prereqs_note="These are recommended preparation considerations, not formal Cisco examination eligibility requirements.",
    curriculum_eyebrow="What Will You Learn in CCNP Collaboration Training?",
    curriculum_head=("Core collaboration technologies.", "Pathway-aligned learning."),
    curriculum_intro=(
        "Nexperts Academy's CCNP Collaboration training covers core collaboration technologies and "
        "practical Cisco UC concepts aligned with the certification pathway. The exact depth of contact "
        "centre training depends on the selected concentration and the lab package."
    ),
    modules=[
        ("01", "Collaboration Infrastructure and Design", [
            "Cisco collaboration architecture",
            "On-premises, cloud and hybrid deployment models",
            "Cisco collaboration infrastructure",
            "Collaboration system sizing and bandwidth requirements",
            "Voice and video codecs",
            "High availability and disaster recovery",
            "Collaboration security",
            "QoS design considerations",
            "Expressway and Cisco Unified Border Element",
        ]),
        ("02", "Collaboration Protocols and Endpoints", [
            "Session Initiation Protocol (SIP)",
            "Session Description Protocol (SDP)",
            "Real-time Transport Protocol (RTP)",
            "Secure Real-time Transport Protocol (SRTP)",
            "Signalling and media flows",
            "Cisco collaboration endpoints",
            "Endpoint registration and configuration",
            "Directory and authentication integration",
            "Endpoint troubleshooting",
        ]),
        ("03", "Cisco Voice Gateways and Media Resources", [
            "Cisco IOS XE voice gateways",
            "Voice gateway configuration",
            "Dial peers and call routing",
            "Media resource configuration",
            "Voice gateway troubleshooting",
            "Session Border Controller concepts",
            "PSTN connectivity",
            "Voice infrastructure security",
        ]),
        ("04", "Cisco Unified Communications and Call Control", [
            "Cisco Unified Communications Manager",
            "Dial-plan design",
            "Route patterns and route lists",
            "Calling search spaces and partitions",
            "Call permissions",
            "Cisco IM and Presence",
            "Cisco Unity Connection",
            "Call-routing configuration",
            "Unified communications troubleshooting",
        ]),
        ("05", "Webex Calling and Hybrid Collaboration", [
            "Webex Calling architecture",
            "Webex cloud collaboration services",
            "Hybrid collaboration infrastructure",
            "Call routing and dial plans",
            "Webex Control Hub",
            "Collaboration device management",
            "Security and access management",
            "Cloud and hybrid service administration",
        ]),
        ("06", "Collaboration Applications and Contact Centre Technologies", [
            "Cisco Webex Meetings",
            "Webex collaboration devices",
            "Webex Contact Center concepts",
            "Contact centre call flows",
            "Digital customer communication channels",
            "Collaboration application integration",
            "Contact centre reporting and administration",
            "Depth depends on selected concentration and lab package",
        ]),
        ("07", "Media and Quality of Service", [
            "Voice and video media flows",
            "QoS marking and classification",
            "Network congestion considerations",
            "Latency, jitter and packet loss",
            "QoS trust boundaries",
            "Media troubleshooting",
            "Collaboration performance monitoring",
        ]),
    ],
    labs_eyebrow="Practical Cisco Collaboration Labs",
    labs_head=("Cisco UC practice.", "Lab-config dependent."),
    labs_intro=(
        "The CCNP Collaboration training programme includes practical learning activities designed to "
        "reinforce key collaboration technologies. Where supported by the selected lab environment, "
        "activities include the labs below. Additional Webex Contact Center practical activities can be "
        "aligned to the 300-830 CLCCE concentration where that training option is provided."
    ),
    labs=[
        ("01", "Cisco Unified Communications Manager Configuration", "Explore CUCM configuration and understand how to manage users, endpoints, devices and calling services.", "lt-recon", "CUCM"),
        ("02", "Dial-Plan and Call-Routing Implementation", "Work with route patterns, route lists, partitions and calling search spaces to understand enterprise call routing.", "lt-recon", "Dial plan"),
        ("03", "IM and Presence Integration", "Explore Cisco IM and Presence configuration and its relationship with unified communications.", "lt-recon", "IM&P"),
        ("04", "Cisco Unity Connection Integration", "Understand voicemail integration, user configuration and communication workflows within a Cisco UC environment.", "lt-recon", "Unity"),
        ("05", "Expressway and Mobile Remote Access", "Explore Expressway-related components and remote access considerations for enterprise collaboration environments.", "lt-defend", "Expressway"),
        ("06", "Webex Calling and Hybrid Services", "Understand the integration of cloud calling and hybrid collaboration capabilities with enterprise communication infrastructure.", "lt-recon", "Webex"),
        ("07", "Voice and Media Troubleshooting", "Review signalling, media flows and QoS-related issues affecting voice and video communication.", "lt-defend", "QoS"),
        ("08", "Collaboration Service Scenario", "Evaluate an enterprise collaboration scenario involving infrastructure, call routing, cloud services and troubleshooting.", "lt-attack", "Scenario"),
    ],
    labs_footer="+ Confirm the exact lab set, materials and package inclusions with enrolment. Activities depend on the selected lab configuration and concentration option.",
    exam_tab_label="Exam Info",
    exam_eyebrow="CCNP Collaboration Exam Details",
    exam_head=("Core plus concentration.", "Two examinations required."),
    exam_intro=(
        "The CCNP Collaboration certification requires candidates to pass both the core examination and "
        "one concentration examination. Exam prices are Cisco's published US prices and may be subject to "
        "change, taxes or applicable booking conditions. Examination fees are separate from the Nexperts "
        "Academy training fee. Confirm examination voucher arrangements before enrolling."
    ),
    exam_main=dict(
        name="Core examination — 350-801 CLCOR",
        rows=[
            ("Examination name", "Implementing and Operating Cisco Collaboration Core Technologies"),
            ("Exam code", "350-801 CLCOR"),
            ("Duration", "120 minutes"),
            ("Published exam price", "US$400"),
            ("Language", "English"),
            ("Prerequisites", "None (formal)"),
            ("Result", "Pass/Fail"),
            ("Specialist credential", "Cisco Certified Specialist - Collaboration Core"),
        ],
    ),
    exam_optional=dict(
        name="Concentration examination — choose one",
        rows=[
            ("Options", "300-815 CLACC · 300-820 CLHCT · 300-830 CLCCE"),
            ("Duration", "90 minutes"),
            ("Published exam price", "US$300"),
            ("Language", "English"),
            ("Prerequisites", "None (formal)"),
            ("Result", "Pass/Fail"),
            ("Outcome", "CCNP Collaboration after core + one concentration"),
        ],
    ),
    mock_title="Examination preparation",
    mock_programme=[
        ("01", "Core pathway review", "Structured coverage of 350-801 CLCOR topics and collaboration workflows."),
        ("02", "Concentration focus", "Align revision to the selected concentration examination."),
        ("03", "Scenario and lab practice", "Reinforce call control, hybrid services and troubleshooting activities."),
    ],
    pass_tab_label="Exam Preparation",
    pass_rate=0,
    pass_head_html="Prepare with Cisco UC labs.<br><em>No pass-rate claims.</em>",
    pass_intro=(
        "We do not publish unverified pass rates for CCNP Collaboration. Outcomes depend on attendance, "
        "lab practice, examination preparation and the concentration pathway you select."
    ),
    pass_pills=["Instructor-led", "Cisco UC labs", "CLCOR focus", "Concentration choice"],
    pass_compare=[
        ("Theory-only exam prep", "Limited exposure to CUCM, dial plans, Expressway, Webex and media troubleshooting."),
        ("Nexperts CCNP Collaboration pathway", "Instructor-led training with Cisco UC lab activities and structured examination preparation."),
    ],
    next_eyebrow="Your Cisco collaboration path",
    next_head=("From CCNP Collaboration", "to related Cisco tracks."),
    next_steps_intro=(
        "Your next step depends on your role. Some professionals continue toward CCIE Collaboration. "
        "Others deepen Webex, contact centre or enterprise networking skills."
    ),
    next_steps=[
        ("Useful foundation", "CCNA / networking experience", "Recommended networking and collaboration foundations.", "View →"),
        ("You are here", "CCNP Collaboration", "Core CLCOR plus one concentration examination.", "Currently viewing →"),
        ("Also explore", "CCNP Enterprise / CCIE Collab", "Enterprise networking depth or expert-level collaboration.", "Browse →"),
    ],
    path_name="Cisco collaboration",
    path_chips=[("Networking foundations", "prev"), ("CCNP Collab", "you"), ("CCIE / Webex depth", "next")],
    salary_html=(
        "The certification demonstrates knowledge of Cisco collaboration technologies. Job opportunities "
        "and seniority depend on practical experience, technical skills and employer requirements."
    ),
    reviews_eyebrow="Learner feedback",
    reviews_head=("Reviews", "coming soon."),
    reviews_summary=("—", 0, 0, 0, 0),
    reviews=[
        ("★★★★★", "Verified CCNP Collaboration participant testimonials will appear here after the first soft-claim cohorts.", "rav-b", "NX", "Nexperts", "Academy", "✓ Pending"),
    ],
    price="Enquire",
    price_orig="",
    price_save="",
    price_note=(
        "Training fees confirmed at enrolment · Cisco exam fees published separately · "
        "Examination vouchers not included in the current offering"
    ),
    sidebar_meta=[
        ("Duration", "8 days / 64 hours"),
        ("Next intake", "1 February 2027 (subject to confirmation)"),
        ("Format", "Instructor-led with Cisco UC labs"),
        ("Delivery", "Classroom · Virtual · Hybrid"),
        ("Level", "Professional"),
        ("Language", "English"),
        ("Cert body", "Cisco"),
        ("Exam", '<span class="smeta-badge">Not included</span>'),
    ],
    whats_included=[
        "Instructor-led CCNP Collaboration pathway coverage",
        "Practical Cisco Unified Communications lab activities (subject to lab configuration)",
        "Structured preparation for 350-801 CLCOR",
        "Guidance on concentration examination choices",
        "Classroom, virtual and hybrid delivery options",
        "Examination vouchers not included in the current course offering",
    ],
    verify_items=[
        "Official CCNP Collaboration certification is awarded by Cisco upon passing the required examinations",
        "Training completion is distinct from certification",
        "Confirm course fee, lab access, concentration coverage and voucher arrangements before enrolment",
    ],
    guarantee_text=(
        "Attend sessions and complete guided lab activities — we support your examination preparation plan. "
        "Exam booking and vouchers are confirmed separately."
    ),
    faqs=[
        (
            "What is CCNP Collaboration certification?",
            "CCNP Collaboration is a professional Cisco certification that validates expertise in implementing and managing Cisco collaboration technologies, including voice, video, unified communications, call control, cloud and hybrid services.",
        ),
        (
            "How do I get CCNP Collaboration certified?",
            "You must pass the 350-801 CLCOR core examination and one eligible concentration examination: 300-815 CLACC, 300-820 CLHCT or 300-830 CLCCE.",
        ),
        (
            "What is the 350-801 CLCOR exam?",
            "350-801 CLCOR is the Implementing and Operating Cisco Collaboration Core Technologies examination. It covers collaboration infrastructure, design, protocols, endpoints, gateways, call control, QoS and collaboration applications.",
        ),
        (
            "What are the CCNP Collaboration concentration exams?",
            "Cisco currently lists three concentration examinations: 300-815 CLACC (Implementing Cisco Advanced Call Control On-Premises), 300-820 CLHCT (Implementing Cisco Collaboration Hybrid and Cloud Technologies), and 300-830 CLCCE (Implementing Cisco Collaboration Cloud Customer Experience). Candidates select one concentration examination to complete the CCNP Collaboration certification requirements.",
        ),
        (
            "What are the prerequisites for CCNP Collaboration?",
            "Cisco does not specify formal prerequisites for the CCNP Collaboration examinations. However, knowledge of Cisco networking, voice infrastructure, collaboration protocols and enterprise communication systems is recommended.",
        ),
        (
            "Is CCNA required for CCNP Collaboration?",
            "No. CCNA is not a mandatory formal prerequisite for the CCNP Collaboration examinations. However, CCNA-level networking knowledge or equivalent professional experience can help candidates prepare for the professional-level topics.",
        ),
        (
            "How long does CCNP Collaboration training take?",
            "The Nexperts Academy programme is planned as eight days of instructor-led training, covering 64 hours. The exact schedule and concentration-specific training coverage should be confirmed before enrolment.",
        ),
        (
            "How much does the CCNP Collaboration exam cost?",
            "Cisco's published US examination prices are US$400 for the 350-801 CLCOR core examination and US$300 for the selected concentration examination. These are examination fees and are separate from the training fee.",
        ),
        (
            "What is the difference between CCNP Collaboration and CCNP Enterprise?",
            "CCNP Collaboration focuses on enterprise communication technologies such as unified communications, voice, video, call control, Webex services and hybrid collaboration. CCNP Enterprise focuses on enterprise networking technologies, including routing, switching, network design and automation.",
        ),
        (
            "Is CCNP Collaboration suitable for network engineers?",
            "Yes. Network engineers with a good understanding of networking fundamentals can expand their expertise into voice, video, collaboration infrastructure and cloud-based communication solutions.",
        ),
        (
            "What is the difference between CLACC, CLHCT and CLCCE?",
            "CLACC focuses on advanced on-premises call control and mobility. CLHCT focuses on hybrid and cloud collaboration technologies. CLCCE focuses on cloud customer experience and Webex Contact Center technologies.",
        ),
        (
            "How long is CCNP Collaboration certification valid?",
            "Cisco professional-level certifications are valid for three years. Candidates must meet Cisco's recertification requirements before the certification expires.",
        ),
        (
            "Does Nexperts Academy include the CCNP Collaboration exam voucher?",
            "The current course listing indicates that examination vouchers are not included. Contact Nexperts Academy to confirm the current package, examination costs and registration arrangements.",
        ),
        (
            "Can I attend CCNP Collaboration training online?",
            "Yes. Nexperts Academy lists classroom, virtual and hybrid delivery options. Contact the team to confirm the delivery arrangement for the next available intake.",
        ),
    ],
    faq_head=("CCNP Collaboration", "FAQs."),
))


#==============================================================================
BATCH.append({'slug': 'ccnp-collaboration',
 'seo_title': 'CCNP Collaboration Training in Malaysia | Nexperts Academy',
 'seo_description': 'Prepare for CCNP Collaboration certification in Malaysia with 350-801 CLCOR '
                    'training, Cisco UC labs and concentration exam preparation at Nexperts '
                    'Academy.',
 'seo_keywords': 'CCNP Collaboration Training Malaysia, 350-801 CLCOR, Cisco Collaboration, CCNP '
                 'Collaboration certification, Cisco UC training Malaysia, Nexperts Academy',
 'canonical_path': '/courses/ccnp-collaboration',
 'title': 'CCNP Collaboration',
 'title_html': 'CCNP Collaboration Training in Malaysia',
 'hidden_course_title': 'CCNP Collaboration',
 'vendor_short': 'Cisco',
 'watermark': 'CCNP-C',
 'crumb_vendor': 'Cisco',
 'subtitle': 'Develop advanced Cisco collaboration skills with CCNP Collaboration training from '
             'Nexperts Academy in Malaysia.',
 'badges': [('cb-vendor', 'Cisco'),
            ('cb-level', 'Professional'),
            ('cb-new', '350-801 CLCOR'),
            ('cb-hot', 'Collaboration')],
 'hero_meta': [('⏱', 'Duration', '8 days / 64 hours', None),
               ('💻', 'Format', 'Instructor-led with Cisco UC labs', None),
               ('🌐', 'Delivery', 'Classroom · Virtual · Hybrid', None),
               ('📅', 'Next intake', '1 February 2027 (subject to confirmation)', None),
               ('📜', 'Exam', 'Vouchers not included', None)],
 'hero_img': '../image/people-taking-part-high-protocol-event.jpg',
 'quick_wins': [('01',
                 'Develop Cisco Unified Communications skills',
                 'Call control, dial plans, endpoints, messaging, gateways and collaboration '
                 'applications.'),
                ('02',
                 'Understand on-premises and hybrid collaboration',
                 'Explore how Cisco collaboration infrastructure integrates with cloud and hybrid '
                 'services.'),
                ('03',
                 'Work with Cisco Webex technologies',
                 'Webex Calling, Meetings, collaboration devices and cloud-based services in the '
                 'pathway.'),
                ('04',
                 'Prepare for professional certification',
                 'Focus on 350-801 CLCOR and choose one concentration examination.')],
 'overview_eyebrow': 'CCNP Collaboration Training Malaysia',
 'overview_head': ('Cisco collaboration.', 'Core plus concentration.'),
 'overview_p1': 'The Cisco Certified Network Professional (CCNP) Collaboration certification '
                'validates your ability to implement and manage Cisco collaboration technologies '
                'across on-premises, cloud and hybrid environments.',
 'overview_p2': 'This professional certification pathway covers unified communications, call '
                'control, voice gateways, collaboration applications, Webex services, media '
                'technologies and Quality of Service (QoS).',
 'overview_quote': 'The CCNP Collaboration certification requires candidates to pass the core '
                   'examination, 350-801 CLCOR, and one concentration examination of their choice.',
 'overview_p3': 'Nexperts Academy offers instructor-led CCNP Collaboration certification training '
                'with practical Cisco Unified Communications (UC) lab activities, structured '
                'examination preparation and case-based learning. Contact the team to confirm '
                'concentration coverage, lab access, course fee and schedule.',
 'overview_sections': [{'eyebrow': 'CCNP Collaboration Course Details',
                        'eyebrow_class': 'g',
                        'intro': 'Key details for the current Nexperts Academy course listing.',
                        'bullets': ['Certification: Cisco Certified Network Professional (CCNP) '
                                    'Collaboration',
                                    'Core examination: 350-801 CLCOR',
                                    'Concentration examination: Choose one eligible CCNP '
                                    'Collaboration concentration',
                                    'Duration: 8 days (64 hours)',
                                    'Format: Instructor-led training with Cisco UC lab activities',
                                    'Delivery: Classroom, virtual and hybrid',
                                    'Level: Professional',
                                    'Language: English',
                                    'Next intake: 1 February 2027 (subject to confirmation)',
                                    'Examination vouchers: Not included in the current course '
                                    'offering']},
                       {'eyebrow': 'What Is CCNP Collaboration Certification?',
                        'eyebrow_class': 'm',
                        'intro': 'CCNP Collaboration is a professional-level Cisco certification '
                                 'designed for networking and collaboration professionals who '
                                 'implement, operate and troubleshoot enterprise collaboration '
                                 'solutions.',
                        'paragraphs': ['The certification demonstrates knowledge of Cisco '
                                       'collaboration technologies, including call control, '
                                       'collaboration infrastructure, endpoints, voice gateways, '
                                       'cloud services, hybrid services and collaboration '
                                       'applications.',
                                       'Professionals pursuing CCNP Collaboration develop the '
                                       'ability to work with enterprise unified communications '
                                       'environments and support business communication through '
                                       'voice, video, meetings and contact centre technologies.',
                                       'Passing the core and concentration examinations awards the '
                                       'CCNP Collaboration certification. Candidates also earn the '
                                       'corresponding Cisco Certified Specialist credentials for '
                                       'examinations successfully completed.'],
                        'skill_groups': [('Certification pathway',
                                          ['Core exam: 350-801 CLCOR — Implementing and Operating '
                                           'Cisco Collaboration Core Technologies',
                                           'One CCNP Collaboration concentration examination '
                                           "selected from Cisco's available options"])]},
                       {'eyebrow': 'Why Choose CCNP Collaboration Training with Nexperts Academy?',
                        'eyebrow_class': 'g',
                        'intro': 'Enterprise communication environments combine voice '
                                 'infrastructure, video collaboration, cloud calling, contact '
                                 'centre services and network technologies. Professionals need the '
                                 'ability to configure, integrate and troubleshoot these '
                                 'components.',
                        'paragraphs': ["Nexperts Academy's CCNP Collaboration training focuses on "
                                       'the technical knowledge and practical activities required '
                                       'to work with Cisco collaboration solutions.'],
                        'skill_groups': [('Develop Cisco Unified Communications skills',
                                          ['Understand call control, dial plans, endpoints, '
                                           'messaging, gateways and collaboration applications.']),
                                         ('Understand on-premises and hybrid collaboration',
                                          ['Explore how Cisco collaboration infrastructure '
                                           'integrates with cloud and hybrid services.']),
                                         ('Work with Cisco Webex technologies',
                                          ['Learn about Webex Calling, Webex Meetings, '
                                           'collaboration devices and cloud-based services covered '
                                           'by the pathway.']),
                                         ('Strengthen troubleshooting capabilities',
                                          ['Develop an understanding of voice, video, '
                                           'call-routing, connectivity, signalling and '
                                           'media-quality troubleshooting.']),
                                         ('Practise with Cisco collaboration labs',
                                          ['Build familiarity with CUCM, IM and Presence, Unity '
                                           'Connection, Expressway and Webex services where '
                                           'included in the selected lab configuration.']),
                                         ('Prepare for professional certification',
                                          ['Understand the CCNP Collaboration core exam and '
                                           'available concentration choices. Develop a focused '
                                           'preparation plan based on the selected '
                                           'examination.'])]},
                       {'eyebrow': 'CCNP Collaboration Certification Pathway',
                        'eyebrow_class': 'm',
                        'intro': 'To achieve CCNP Collaboration, candidates must pass one core '
                                 'examination and one concentration examination.',
                        'subtitle': '1. Core Exam: 350-801 CLCOR',
                        'paragraphs': ['Implementing and Operating Cisco Collaboration Core '
                                       'Technologies. The 350-801 CLCOR exam assesses knowledge of '
                                       'the core technologies used to implement and operate Cisco '
                                       'collaboration solutions.',
                                       'Passing 350-801 CLCOR also awards the Cisco Certified '
                                       'Specialist - Collaboration Core certification.'],
                        'skill_groups': [('Key CLCOR areas',
                                          ['Collaboration infrastructure and design',
                                           'Collaboration protocols and endpoints',
                                           'Cisco IOS XE gateways and media resources',
                                           'Call control technologies',
                                           'Quality of Service (QoS)',
                                           'Collaboration applications',
                                           'On-premises, cloud and hybrid collaboration '
                                           'environments'])]},
                       {'eyebrow': '2. Select One Concentration Examination',
                        'eyebrow_class': 'g',
                        'intro': 'After the core examination, choose one concentration based on '
                                 'your technical interests and professional responsibilities. '
                                 'Candidates should select the concentration that best matches '
                                 'their career goals and practical experience.',
                        'skill_groups': [('300-815 CLACC: Implementing Cisco Advanced Call Control '
                                          'On-Premises',
                                          ['Advanced call-control architecture',
                                           'Cisco Unified Communications Manager',
                                           'Dial-plan design and configuration',
                                           'Signalling and media protocols',
                                           'Voice gateways',
                                           'Session border controller technologies',
                                           'Mobility services',
                                           'Cisco Unified Communications Manager Express and '
                                           'Survivable Remote Site Telephony',
                                           'Specialist credential: Collaboration Call Control & '
                                           'Mobility Implementation']),
                                         ('300-820 CLHCT: Implementing Cisco Collaboration Hybrid '
                                          'and Cloud Technologies',
                                          ['Cisco Webex Suite',
                                           'Cloud calling and meeting technologies',
                                           'Collaboration devices and cloud management',
                                           'Hybrid collaboration services',
                                           'Cloud administration and security',
                                           'APIs and programmability',
                                           'Collaboration service configuration and management',
                                           'Specialist credential: Collaboration Cloud & Edge '
                                           'Implementation']),
                                         ('300-830 CLCCE: Implementing Cisco Collaboration Cloud '
                                          'Customer Experience',
                                          ['Webex Contact Center architecture',
                                           'Telephony and call routing',
                                           'Contact centre tenant configuration',
                                           'Reporting and administration',
                                           'Digital channels',
                                           'Advanced contact centre features',
                                           'AI-related capabilities in customer experience '
                                           'environments',
                                           'Specialist credential: Collaboration Cloud Customer '
                                           'Experience'])]}],
 'overview_sections_after_who': [{'eyebrow': 'CCNP Collaboration Certification Requirements',
                                  'eyebrow_class': 'm',
                                  'intro': 'Cisco does not specify mandatory formal prerequisites '
                                           'for the CCNP Collaboration core and concentration '
                                           'examinations. However, candidates should have a '
                                           'practical understanding of networking, collaboration '
                                           'technologies and enterprise communication environments '
                                           'before starting professional-level training.',
                                  'bullets': ['Familiarity with Cisco networking technologies',
                                              'Knowledge of TCP/IP and enterprise network '
                                              'fundamentals',
                                              'Understanding of voice and video communication '
                                              'concepts',
                                              'Basic knowledge of SIP, RTP and other collaboration '
                                              'protocols',
                                              'Familiarity with Cisco Unified Communications '
                                              'Manager',
                                              'Experience with dial plans and voice '
                                              'infrastructure'],
                                  'paragraphs': ['A CCNA qualification or equivalent professional '
                                                 'networking experience can provide a useful '
                                                 'foundation. Knowledge of CUCM, voice gateways '
                                                 'and collaboration infrastructure is also '
                                                 'beneficial.',
                                                 'These are recommended preparation '
                                                 'considerations, not formal Cisco examination '
                                                 'eligibility requirements.']},
                                 {'eyebrow': 'Career Opportunities After CCNP Collaboration '
                                             'Certification',
                                  'eyebrow_class': 'g',
                                  'intro': 'The CCNP Collaboration certification can support '
                                           'professionals working in enterprise communication and '
                                           'unified collaboration environments.',
                                  'bullets': ['Cisco Collaboration Engineer',
                                              'Unified Communications Engineer',
                                              'Voice Engineer',
                                              'Collaboration Network Engineer',
                                              'Cisco UC Administrator',
                                              'Collaboration Solutions Architect',
                                              'Webex Solutions Engineer',
                                              'Contact Centre Solutions Engineer',
                                              'Collaboration Technical Consultant',
                                              'Network and Communications Specialist'],
                                  'paragraphs': ['The certification demonstrates knowledge of '
                                                 'Cisco collaboration technologies. Job '
                                                 'opportunities and seniority depend on practical '
                                                 'experience, technical skills and employer '
                                                 'requirements.']},
                                 {'eyebrow': 'CCNP Collaboration Training in Malaysia with '
                                             'Nexperts Academy',
                                  'eyebrow_class': 'm',
                                  'intro': 'Nexperts Academy offers instructor-led CCNP '
                                           'Collaboration training for networking and unified '
                                           'communications professionals in Malaysia. The '
                                           'programme is structured around the Cisco Collaboration '
                                           'Core examination and the selected concentration '
                                           'pathway.',
                                  'paragraphs': ['The eight-day training programme provides 64 '
                                                 'hours of instruction and practical learning '
                                                 'activities using Cisco collaboration '
                                                 'technologies, subject to the confirmed lab '
                                                 'configuration.',
                                                 'The next planned intake is 1 February 2027, '
                                                 'subject to confirmation by the Nexperts Academy '
                                                 'sales team.',
                                                 'Contact the training team to confirm the '
                                                 'concentration covered, lab access, course fee, '
                                                 'exam voucher availability and training '
                                                 'schedule.'],
                                  'skill_groups': [('Classroom training',
                                                    ['Participate in instructor-led sessions and '
                                                     'practical Cisco collaboration exercises at '
                                                     'an available training location.']),
                                                   ('Virtual training',
                                                    ['Join scheduled instructor-led classes '
                                                     'remotely.']),
                                                   ('Hybrid training',
                                                    ['Explore available arrangements combining '
                                                     'classroom and virtual participation.'])]},
                                 {'eyebrow': 'Enquire About CCNP Collaboration Training with '
                                             'Nexperts Academy',
                                  'eyebrow_class': 'g',
                                  'intro': 'Develop your Cisco unified communications and '
                                           'collaboration expertise through structured CCNP '
                                           'Collaboration training in Malaysia.',
                                  'paragraphs': ['Learn the core collaboration technologies, '
                                                 'practise with Cisco UC lab environments and '
                                                 'prepare for the 350-801 CLCOR core examination '
                                                 'and your selected concentration.',
                                                 'Contact Nexperts Academy to discuss the next '
                                                 'intake, concentration options, training fees, '
                                                 'lab arrangements and examination '
                                                 'registration.']}],
 'who_for': [('📞',
              'Unified Communications Engineers',
              'Configure, maintain and troubleshoot Cisco unified communications infrastructure.'),
             ('🎙',
              'Voice Engineers',
              'Work with enterprise voice platforms, gateways, dial plans and call-routing '
              'systems.'),
             ('🏗',
              'Collaboration Architects',
              'Design and implement enterprise voice, video and hybrid collaboration solutions.'),
             ('🖧',
              'Network Engineers',
              'Expand technical expertise into Cisco collaboration technologies.'),
             ('☁',
              'Webex Specialists',
              'Work with Webex Calling, Meetings, collaboration devices and hybrid communication '
              'services.'),
             ('💼',
              'Pre-Sales and Technical Consultants',
              'Evaluate, design and propose Cisco collaboration solutions to organisations.'),
             ('🏢',
              'Enterprise IT Professionals',
              'Support enterprise communication infrastructure, collaboration applications and '
              'related network services.')],
 'prereqs': ['No mandatory formal Cisco prerequisites for the CCNP Collaboration examinations',
             'Recommended: networking fundamentals, voice and video concepts, SIP/RTP familiarity',
             'Recommended: CUCM, dial plans and voice infrastructure experience',
             'CCNA or equivalent professional networking experience can provide a useful '
             'foundation'],
 'prereqs_note': 'These are recommended preparation considerations, not formal Cisco examination '
                 'eligibility requirements.',
 'curriculum_eyebrow': 'What Will You Learn in CCNP Collaboration Training?',
 'curriculum_head': ('Core collaboration technologies.', 'Pathway-aligned learning.'),
 'curriculum_intro': "Nexperts Academy's CCNP Collaboration training covers core collaboration "
                     'technologies and practical Cisco UC concepts aligned with the certification '
                     'pathway. The exact depth of contact centre training depends on the selected '
                     'concentration and the lab package.',
 'modules': [('01',
              'Collaboration Infrastructure and Design',
              ['Cisco collaboration architecture',
               'On-premises, cloud and hybrid deployment models',
               'Cisco collaboration infrastructure',
               'Collaboration system sizing and bandwidth requirements',
               'Voice and video codecs',
               'High availability and disaster recovery',
               'Collaboration security',
               'QoS design considerations',
               'Expressway and Cisco Unified Border Element']),
             ('02',
              'Collaboration Protocols and Endpoints',
              ['Session Initiation Protocol (SIP)',
               'Session Description Protocol (SDP)',
               'Real-time Transport Protocol (RTP)',
               'Secure Real-time Transport Protocol (SRTP)',
               'Signalling and media flows',
               'Cisco collaboration endpoints',
               'Endpoint registration and configuration',
               'Directory and authentication integration',
               'Endpoint troubleshooting']),
             ('03',
              'Cisco Voice Gateways and Media Resources',
              ['Cisco IOS XE voice gateways',
               'Voice gateway configuration',
               'Dial peers and call routing',
               'Media resource configuration',
               'Voice gateway troubleshooting',
               'Session Border Controller concepts',
               'PSTN connectivity',
               'Voice infrastructure security']),
             ('04',
              'Cisco Unified Communications and Call Control',
              ['Cisco Unified Communications Manager',
               'Dial-plan design',
               'Route patterns and route lists',
               'Calling search spaces and partitions',
               'Call permissions',
               'Cisco IM and Presence',
               'Cisco Unity Connection',
               'Call-routing configuration',
               'Unified communications troubleshooting']),
             ('05',
              'Webex Calling and Hybrid Collaboration',
              ['Webex Calling architecture',
               'Webex cloud collaboration services',
               'Hybrid collaboration infrastructure',
               'Call routing and dial plans',
               'Webex Control Hub',
               'Collaboration device management',
               'Security and access management',
               'Cloud and hybrid service administration']),
             ('06',
              'Collaboration Applications and Contact Centre Technologies',
              ['Cisco Webex Meetings',
               'Webex collaboration devices',
               'Webex Contact Center concepts',
               'Contact centre call flows',
               'Digital customer communication channels',
               'Collaboration application integration',
               'Contact centre reporting and administration',
               'Depth depends on selected concentration and lab package']),
             ('07',
              'Media and Quality of Service',
              ['Voice and video media flows',
               'QoS marking and classification',
               'Network congestion considerations',
               'Latency, jitter and packet loss',
               'QoS trust boundaries',
               'Media troubleshooting',
               'Collaboration performance monitoring'])],
 'labs_eyebrow': 'Practical Cisco Collaboration Labs',
 'labs_head': ('Cisco UC practice.', 'Lab-config dependent.'),
 'labs_intro': 'The CCNP Collaboration training programme includes practical learning activities '
               'designed to reinforce key collaboration technologies. Where supported by the '
               'selected lab environment, activities include the labs below. Additional Webex '
               'Contact Center practical activities can be aligned to the 300-830 CLCCE '
               'concentration where that training option is provided.',
 'labs': [('01',
           'Cisco Unified Communications Manager Configuration',
           'Explore CUCM configuration and understand how to manage users, endpoints, devices and '
           'calling services.',
           'lt-recon',
           'CUCM'),
          ('02',
           'Dial-Plan and Call-Routing Implementation',
           'Work with route patterns, route lists, partitions and calling search spaces to '
           'understand enterprise call routing.',
           'lt-recon',
           'Dial plan'),
          ('03',
           'IM and Presence Integration',
           'Explore Cisco IM and Presence configuration and its relationship with unified '
           'communications.',
           'lt-recon',
           'IM&P'),
          ('04',
           'Cisco Unity Connection Integration',
           'Understand voicemail integration, user configuration and communication workflows '
           'within a Cisco UC environment.',
           'lt-recon',
           'Unity'),
          ('05',
           'Expressway and Mobile Remote Access',
           'Explore Expressway-related components and remote access considerations for enterprise '
           'collaboration environments.',
           'lt-defend',
           'Expressway'),
          ('06',
           'Webex Calling and Hybrid Services',
           'Understand the integration of cloud calling and hybrid collaboration capabilities with '
           'enterprise communication infrastructure.',
           'lt-recon',
           'Webex'),
          ('07',
           'Voice and Media Troubleshooting',
           'Review signalling, media flows and QoS-related issues affecting voice and video '
           'communication.',
           'lt-defend',
           'QoS'),
          ('08',
           'Collaboration Service Scenario',
           'Evaluate an enterprise collaboration scenario involving infrastructure, call routing, '
           'cloud services and troubleshooting.',
           'lt-attack',
           'Scenario')],
 'labs_footer': '+ Confirm the exact lab set, materials and package inclusions with enrolment. '
                'Activities depend on the selected lab configuration and concentration option.',
 'exam_tab_label': 'Exam Info',
 'exam_eyebrow': 'CCNP Collaboration Exam Details',
 'exam_head': ('Core plus concentration.', 'Two examinations required.'),
 'exam_intro': 'The CCNP Collaboration certification requires candidates to pass both the core '
               "examination and one concentration examination. Exam prices are Cisco's published "
               'US prices and may be subject to change, taxes or applicable booking conditions. '
               'Examination fees are separate from the Nexperts Academy training fee. Confirm '
               'examination voucher arrangements before enrolling.',
 'exam_main': {'name': 'Core examination — 350-801 CLCOR',
               'rows': [('Examination name',
                         'Implementing and Operating Cisco Collaboration Core Technologies'),
                        ('Exam code', '350-801 CLCOR'),
                        ('Duration', '120 minutes'),
                        ('Published exam price', 'US$400'),
                        ('Language', 'English'),
                        ('Prerequisites', 'None (formal)'),
                        ('Result', 'Pass/Fail'),
                        ('Specialist credential',
                         'Cisco Certified Specialist - Collaboration Core')]},
 'exam_optional': {'name': 'Concentration examination — choose one',
                   'rows': [('Options', '300-815 CLACC · 300-820 CLHCT · 300-830 CLCCE'),
                            ('Duration', '90 minutes'),
                            ('Published exam price', 'US$300'),
                            ('Language', 'English'),
                            ('Prerequisites', 'None (formal)'),
                            ('Result', 'Pass/Fail'),
                            ('Outcome', 'CCNP Collaboration after core + one concentration')]},
 'mock_title': 'Examination preparation',
 'mock_programme': [('01',
                     'Core pathway review',
                     'Structured coverage of 350-801 CLCOR topics and collaboration workflows.'),
                    ('02',
                     'Concentration focus',
                     'Align revision to the selected concentration examination.'),
                    ('03',
                     'Scenario and lab practice',
                     'Reinforce call control, hybrid services and troubleshooting activities.')],
 'pass_tab_label': 'Exam Preparation',
 'pass_rate': 0,
 'pass_head_html': 'Prepare with Cisco UC labs.<br><em>No pass-rate claims.</em>',
 'pass_intro': 'We do not publish unverified pass rates for CCNP Collaboration. Outcomes depend on '
               'attendance, lab practice, examination preparation and the concentration pathway '
               'you select.',
 'pass_pills': ['Instructor-led', 'Cisco UC labs', 'CLCOR focus', 'Concentration choice'],
 'pass_compare': [('Theory-only exam prep',
                   'Limited exposure to CUCM, dial plans, Expressway, Webex and media '
                   'troubleshooting.'),
                  ('Nexperts CCNP Collaboration pathway',
                   'Instructor-led training with Cisco UC lab activities and structured '
                   'examination preparation.')],
 'next_eyebrow': 'Your Cisco collaboration path',
 'next_head': ('From CCNP Collaboration', 'to related Cisco tracks.'),
 'next_steps_intro': 'Your next step depends on your role. Some professionals continue toward CCIE '
                     'Collaboration. Others deepen Webex, contact centre or enterprise networking '
                     'skills.',
 'next_steps': [('Useful foundation',
                 'CCNA / networking experience',
                 'Recommended networking and collaboration foundations.',
                 'View →'),
                ('You are here',
                 'CCNP Collaboration',
                 'Core CLCOR plus one concentration examination.',
                 'Currently viewing →'),
                ('Also explore',
                 'CCNP Enterprise / CCIE Collab',
                 'Enterprise networking depth or expert-level collaboration.',
                 'Browse →')],
 'path_name': 'Cisco collaboration',
 'path_chips': [('Networking foundations', 'prev'),
                ('CCNP Collab', 'you'),
                ('CCIE / Webex depth', 'next')],
 'salary_html': 'The certification demonstrates knowledge of Cisco collaboration technologies. Job '
                'opportunities and seniority depend on practical experience, technical skills and '
                'employer requirements.',
 'reviews_eyebrow': 'Learner feedback',
 'reviews_head': ('Reviews', 'coming soon.'),
 'reviews_summary': ('—', 0, 0, 0, 0),
 'reviews': [('★★★★★',
              'Verified CCNP Collaboration participant testimonials will appear here after the '
              'first soft-claim cohorts.',
              'rav-b',
              'NX',
              'Nexperts',
              'Academy',
              '✓ Pending')],
 'price': 'Enquire',
 'price_orig': '',
 'price_save': '',
 'price_note': 'Training fees confirmed at enrolment · Cisco exam fees published separately · '
               'Examination vouchers not included in the current offering',
 'sidebar_meta': [('Duration', '8 days / 64 hours'),
                  ('Next intake', '1 February 2027 (subject to confirmation)'),
                  ('Format', 'Instructor-led with Cisco UC labs'),
                  ('Delivery', 'Classroom · Virtual · Hybrid'),
                  ('Level', 'Professional'),
                  ('Language', 'English'),
                  ('Cert body', 'Cisco'),
                  ('Exam', '<span class="smeta-badge">Not included</span>')],
 'whats_included': ['Instructor-led CCNP Collaboration pathway coverage',
                    'Practical Cisco Unified Communications lab activities (subject to lab '
                    'configuration)',
                    'Structured preparation for 350-801 CLCOR',
                    'Guidance on concentration examination choices',
                    'Classroom, virtual and hybrid delivery options',
                    'Examination vouchers not included in the current course offering'],
 'verify_items': ['Official CCNP Collaboration certification is awarded by Cisco upon passing the '
                  'required examinations',
                  'Training completion is distinct from certification',
                  'Confirm course fee, lab access, concentration coverage and voucher arrangements '
                  'before enrolment'],
 'guarantee_text': 'Attend sessions and complete guided lab activities — we support your '
                   'examination preparation plan. Exam booking and vouchers are confirmed '
                   'separately.',
 'faqs': [('What is CCNP Collaboration certification?',
           'CCNP Collaboration is a professional Cisco certification that validates expertise in '
           'implementing and managing Cisco collaboration technologies, including voice, video, '
           'unified communications, call control, cloud and hybrid services.'),
          ('How do I get CCNP Collaboration certified?',
           'You must pass the 350-801 CLCOR core examination and one eligible concentration '
           'examination: 300-815 CLACC, 300-820 CLHCT or 300-830 CLCCE.'),
          ('What is the 350-801 CLCOR exam?',
           '350-801 CLCOR is the Implementing and Operating Cisco Collaboration Core Technologies '
           'examination. It covers collaboration infrastructure, design, protocols, endpoints, '
           'gateways, call control, QoS and collaboration applications.'),
          ('What are the CCNP Collaboration concentration exams?',
           'Cisco currently lists three concentration examinations: 300-815 CLACC (Implementing '
           'Cisco Advanced Call Control On-Premises), 300-820 CLHCT (Implementing Cisco '
           'Collaboration Hybrid and Cloud Technologies), and 300-830 CLCCE (Implementing Cisco '
           'Collaboration Cloud Customer Experience). Candidates select one concentration '
           'examination to complete the CCNP Collaboration certification requirements.'),
          ('What are the prerequisites for CCNP Collaboration?',
           'Cisco does not specify formal prerequisites for the CCNP Collaboration examinations. '
           'However, knowledge of Cisco networking, voice infrastructure, collaboration protocols '
           'and enterprise communication systems is recommended.'),
          ('Is CCNA required for CCNP Collaboration?',
           'No. CCNA is not a mandatory formal prerequisite for the CCNP Collaboration '
           'examinations. However, CCNA-level networking knowledge or equivalent professional '
           'experience can help candidates prepare for the professional-level topics.'),
          ('How long does CCNP Collaboration training take?',
           'The Nexperts Academy programme is planned as eight days of instructor-led training, '
           'covering 64 hours. The exact schedule and concentration-specific training coverage '
           'should be confirmed before enrolment.'),
          ('How much does the CCNP Collaboration exam cost?',
           "Cisco's published US examination prices are US$400 for the 350-801 CLCOR core "
           'examination and US$300 for the selected concentration examination. These are '
           'examination fees and are separate from the training fee.'),
          ('What is the difference between CCNP Collaboration and CCNP Enterprise?',
           'CCNP Collaboration focuses on enterprise communication technologies such as unified '
           'communications, voice, video, call control, Webex services and hybrid collaboration. '
           'CCNP Enterprise focuses on enterprise networking technologies, including routing, '
           'switching, network design and automation.'),
          ('Is CCNP Collaboration suitable for network engineers?',
           'Yes. Network engineers with a good understanding of networking fundamentals can expand '
           'their expertise into voice, video, collaboration infrastructure and cloud-based '
           'communication solutions.'),
          ('What is the difference between CLACC, CLHCT and CLCCE?',
           'CLACC focuses on advanced on-premises call control and mobility. CLHCT focuses on '
           'hybrid and cloud collaboration technologies. CLCCE focuses on cloud customer '
           'experience and Webex Contact Center technologies.'),
          ('How long is CCNP Collaboration certification valid?',
           'Cisco professional-level certifications are valid for three years. Candidates must '
           "meet Cisco's recertification requirements before the certification expires."),
          ('Does Nexperts Academy include the CCNP Collaboration exam voucher?',
           'The current course listing indicates that examination vouchers are not included. '
           'Contact Nexperts Academy to confirm the current package, examination costs and '
           'registration arrangements.'),
          ('Can I attend CCNP Collaboration training online?',
           'Yes. Nexperts Academy lists classroom, virtual and hybrid delivery options. Contact '
           'the team to confirm the delivery arrangement for the next available intake.')],
 'faq_head': ('CCNP Collaboration', 'FAQs.')})


# 7. DEVNET ASSOCIATE  (200-901)
# ============================================================================
BATCH.append(dict(
    slug="devnet-associate",
    title="DevNet Associate",
    title_html='DevNet Associate<br><em>Cisco 200-901 DEVASC</em>',
    vendor_short="Cisco", watermark="DEVASC", crumb_vendor="Cisco",
    subtitle="Cisco's network-programmability credential. Python, REST APIs, automation, infrastructure as code, software development \u2014 the modern network engineer's stepping stone.",
    badges=[("cb-vendor","Cisco Authorised"),("cb-level","Associate"),("cb-new","200-901 DEVASC"),("cb-hot","NetDevOps Skill")],
    hero_meta=common_meta("5 days / 40 hrs","Instructor-Led + DevNet Sandbox","On-site \u00b7 Virtual \u00b7 Hybrid",91,"26 May 2026"),
    hero_img=HERO_IMG,
    quick_wins=[
        ("\U0001F40D","Python for networks","Modules, requests, asyncio, ncclient, NAPALM, Genie"),
        ("\U0001F310","REST APIs","Reading API docs, OAuth2, pagination, error handling"),
        ("\u2699\ufe0f","Automation","Ansible for networks, Cisco APIs, Webex APIs, Meraki APIs"),
        ("\U0001F4E1","SDN & telemetry","ACI, SD-WAN APIs, model-driven telemetry, NETCONF, RESTCONF")],
    overview_eyebrow="What this course is",
    overview_head=("Where Cisco engineering","becomes code."),
    overview_p1="DevNet Associate is Cisco's gateway credential into network programmability. It validates that you can read API documentation, write Python automation, use Git, and build network workflows that don't require a CLI.",
    overview_p2="At Nexperts, DevNet Associate is delivered against the DevNet sandbox \u2014 always-on Cisco platforms (CUCM, ACI, DNAC, Meraki, Webex) ready for real API calls. By day 5 you've shipped 6 Python automations, used Ansible for a Cisco fleet, and integrated with Webex and Meraki via REST.",
    overview_quote="DevNet Associate is the cert that filters CLI engineers from network programmers. The exam tests whether you can write code, not just read it.",
    overview_p3="The 2026 DEVASC update sharpened the focus on Webex API, Cisco Catalyst Center (formerly DNAC) APIs, Cisco AppDynamics integration and the new Cisco Software Lifecycle Management. We cover all four with hands-on labs.",
    who_for=[
        ("\U0001F468\u200D\U0001F4BB","Network engineers","Wanting to add programmability to a CLI-based career. DevNet is the bridge."),
        ("\U0001F31F","CCNA holders","Natural progression. CCNA + DevNet Associate is the modern network combo."),
        ("\u2699\ufe0f","DevOps engineers","Pivoting into network engineering. DevNet gives the Cisco-aware lens."),
        ("\U0001F510","Security engineers","Automating Cisco Security workflows. DevNet provides the foundation."),
        ("\U0001F4DA","Software developers","Wanting to integrate with networks (Webex, Meraki, Cisco Catalyst)."),
        ("\U0001F4BC","Pre-sales engineers","Building demos with Cisco APIs. DevNet raises credibility.")],
    prereqs=[
        "1\u20132 years of network or sys-admin experience (CCNA-level helpful)",
        "Comfortable with the command line",
        "Some scripting experience (Python preferred but Bash / PowerShell OK)",
        "Familiarity with Git and basic version-control concepts"],
    prereqs_note="No coding experience? Ask about our Python primer before DevNet starts.",
    curriculum_eyebrow="Course Curriculum",
    curriculum_head=("Six domains.","One programming toolkit."),
    curriculum_intro="DevNet Associate is structured into Software Development & Design, Understanding & Using APIs, Cisco Platforms & Development, Application Deployment & Security, Infrastructure & Automation, and Network Fundamentals. We deliver code-first \u2014 you write Python on day 1.",
    modules=[
        ("01","Software Development & Design",[
            "Python fundamentals \u2014 data types, control flow, modules",
            "Functions, classes, exceptions, error handling",
            "Code organisation \u2014 modules, packages, virtual envs",
            "Design patterns \u2014 MVC, observer, factory",
            "Test-driven development with pytest",
            "Lab: Build a CLI tool with argparse + unit tests"]),
        ("02","Understanding & Using APIs",[
            "REST API fundamentals \u2014 verbs, resources, status codes",
            "Reading OpenAPI / Swagger docs",
            "Authentication \u2014 API keys, OAuth2, JWT",
            "Pagination, filtering, error handling",
            "WebSockets and event-driven APIs",
            "Lab: Call Webex API to send messages and create rooms"]),
        ("03","Cisco Platforms & Development",[
            "Cisco Catalyst Center (formerly DNAC) APIs",
            "Cisco Meraki APIs and Dashboard automation",
            "Webex APIs \u2014 messaging, devices, calling",
            "Cisco ACI APIs and policy-as-code",
            "Cisco Secure Firewall APIs (FMC)",
            "Lab: Build a Meraki MX dashboard automator in Python"]),
        ("04","Application Deployment & Security",[
            "Containerisation \u2014 Docker fundamentals",
            "CI/CD pipeline basics with Cisco-aware deployments",
            "Application security \u2014 OWASP top 10",
            "Secret management \u2014 env vars, Vault, .env",
            "Logging and observability for Cisco-integrated apps",
            "Lab: Containerise a Webex bot and deploy via CI/CD"]),
        ("05","Infrastructure & Automation",[
            "Ansible fundamentals for networks",
            "Cisco Ansible modules (ios, iosxr, nxos, asa)",
            "NETCONF, RESTCONF, gNMI",
            "Model-driven telemetry and YANG basics",
            "Cisco SDK \u2014 ncclient, NAPALM, Genie",
            "Lab: Automate config across 4 Cisco devices via Ansible"]),
        ("06","Network Fundamentals (DevNet Lens)",[
            "Network protocols refresher \u2014 OSI, TCP/IP",
            "IP addressing and subnetting basics",
            "DNS, DHCP, NAT \u2014 from a programmer's view",
            "Network topology and packet flow",
            "Cisco platforms refresher \u2014 IOS, NX-OS, IOS-XE",
            "Lab: Use NAPALM to gather facts from 6 mixed Cisco devices"])],
    labs_eyebrow="Hands-On DevNet Sandbox",
    labs_head=("9 builds.","Real Cisco APIs."),
    labs_intro="Every learner gets access to the always-on Cisco DevNet sandboxes \u2014 CUCM, ACI, Catalyst Center, Meraki, Webex \u2014 plus our own GitLab CI environment. Real APIs, real workflows.",
    labs=[
        ("01","Python CLI Tool","Build a Python CLI with argparse + unit tests in 60 minutes.","lt-recon","Code"),
        ("02","Webex API Bot","Build a Webex bot that posts to a room when a webhook fires.","lt-recon","API"),
        ("03","Meraki Automator","Build a Meraki MX dashboard automator (firmware status + offline alerts).","lt-recon","API"),
        ("04","Catalyst Center Provision","Provision a switch via Catalyst Center API. Validate compliance.","lt-recon","API"),
        ("05","ACI Tenant Build","Build an ACI tenant + EPG + contract via Python.","lt-attack","SDN"),
        ("06","Ansible Playbook","Automate config push to 4 Cisco IOS devices via Ansible.","lt-recon","Automation"),
        ("07","NAPALM Gather","Use NAPALM to gather facts from 6 mixed Cisco devices into JSON.","lt-recon","Telemetry"),
        ("08","CI/CD Pipeline","Containerise a Webex bot. Push to GitLab. Auto-deploy via CI/CD.","lt-attack","CI/CD"),
        ("09","Webhook Integration","Build a webhook receiver that triggers a Cisco workflow.","lt-attack","Integration")],
    labs_footer="+ 13 micro-tasks across Python, requests, ncclient, NAPALM and Ansible.",
    exam_eyebrow="Exam Information",
    exam_head=("One exam.","Code-and-recall mix."),
    exam_intro="DEVASC is 90\u2013110 questions over 120 minutes. The exam mixes coding-style items (read this Python, what does it print?) with API design recall and Cisco platform familiarity. Most candidates fail on Python-reading items.",
    exam_main=dict(name="Cisco DEVASC (200-901) Exam",rows=[
        ("Questions","90 \u2013 110 (multiple formats)"),
        ("Duration","120 minutes"),
        ("Passing score",'<span class="pass-highlight">~825 / 1000 (varies)</span>'),
        ("Format","Pearson VUE / Online proctored"),
        ("Validity","3 years (recertification)"),
        ("Industry avg pass rate",'<span class="fail-note">~64% first attempt</span>'),
        ("Nexperts pass rate",'<span class="pass-highlight">91% first attempt</span>')]),
    exam_optional=dict(name="Python-Reading Drill",rows=[
        ("Drill length","4-hour structured drill"),
        ("Format","Whiteboard + IDE \u2014 you read, peers challenge"),
        ("Items practised","20 Python-reading scenarios"),
        ("Common gotchas","List comprehension, dict unpacking"),
        ("Strategy","Trace state line-by-line"),
        ("Outcome","Code-reading uplift +24%"),
        ("Walkthrough","Past code archive provided")]),
    mock_title="Our 3-Mock Programme",
    mock_programme=[
        ("01","Diagnostic Mock","End of day 1. Sets the baseline. Average 56%."),
        ("02","Code-Heavy Mock","Mid-course. 50% Python-reading items. Average 71%."),
        ("03","Final Clearance","Full timed simulation. 80%+ before we book. Average 84%.")],
    pass_rate=91,
    pass_head_html='91% of our DevNet Associate candidates<br>pass <em>on first attempt.</em>',
    pass_intro="The Cisco global first-attempt rate for DEVASC sits around 64%. We hit 91% by spending 70% of class time writing Python and gating booking on a clearance mock.",
    pass_pills=["Real DevNet sandbox","Python drill","91% first attempt","30-day sandbox access"],
    pass_compare=[
        ("Industry average: ~64%","Most candidates can recite the API verbs but cannot read 12 lines of Python under timer. The exam tests both \u2014 they freeze on code-reading items."),
        ("Nexperts: 91%","We write Python every single day. We trace state on the whiteboard. We gate booking on a clearance mock. By exam day, code reading is reflex.")],
    next_eyebrow="Your Cisco DevNet Path",
    next_head=("DevNet pairs with","CCNA and CCNP."),
    next_steps_intro="DevNet stacks naturally with CCNA / CCNP for the modern-engineer combo, or with Cisco Certified DevNet Specialist exams for vertical depth (Enterprise Automation, DevOps, Security Automation).",
    next_steps=[
        ("Before this","CCNA (recommended)","Helpful but not strictly required. Most candidates have CCNA + 1 year experience.","View CCNA \u2192"),
        ("You are here","DevNet Associate","Cisco network programmability \u2014 Python, APIs, automation, IaC.","Currently viewing \u2192"),
        ("Recommended next","DevNet Professional","Senior network-automation credential.","View CCNP-Ent \u2192")],
    path_name="Cisco network programmer",
    path_chips=[("CCNA","prev"),("DevNet Assoc.","you"),("DevNet Pro","next"),("CCNP-Ent","prev"),("Terraform","prev")],
    salary_html='Expected salary range after DevNet Associate: <strong style="color:#86efac">RM 8,500 \u2013 RM 13,500/month</strong> for network automation engineer roles in MY MNCs and ISPs.',
    reviews_eyebrow="Student Reviews",
    reviews_head=("What our DevNet","engineers say."),
    reviews_summary=("4.8",84,13,3,86),
    reviews=[
        ("\u2605\u2605\u2605\u2605\u2605","Coming from CCNA. The Python-reading drill was unexpectedly the most valuable thing I did. Cleared the exam two weeks after.","rav-b","BC","Brendan Choo","Senior Network Engineer \u00b7 PETRONAS Digital","\u2713 Passed first attempt"),
        ("\u2605\u2605\u2605\u2605\u2605","Meraki automator + Webex bot labs are exactly what's being asked for in production. We integrated 3 of these into our company workflow.","rav-m","NS","Nivedita Sharma","Network Automation Engineer \u00b7 Maxis","\u2713 Passed first attempt"),
        ("\u2605\u2605\u2605\u2605","ACI Python build was the highlight. Most courses skip ACI for DevNet. Nexperts puts it front and centre. Worth the entire fee.","rav-g","SF","Syed Fadhli","SDN Engineer \u00b7 TM Berhad","\u2713 Passed first attempt \u00b7 798/1000"),
        ("\u2605\u2605\u2605\u2605\u2605","Best learn-to-code-for-networks course I've taken. The instructor reviews actual Python on the screen, not slides.","rav-a","JT","Jocelyn Tan","DevOps Engineer \u00b7 Astro Digital","\u2713 Passed first attempt")],
    price="RM 5,000", price_orig="RM 5,500", price_save="Save 9%",
    price_note="Per person \u00b7 Includes DevNet sandbox, courseware",
    sidebar_meta=[
        ("Duration","5 days / 40 hrs"),
        ("Next intake","26 May 2026"),
        ("Format","On-site \u00b7 Hybrid \u00b7 Virtual"),
        ("Level","Associate"),
        ("Language","English"),
        ("Cert body","Cisco"),
        ("Exam",'<span class="smeta-badge">Not included</span>')],
    whats_included=[
        "Cisco DEVASC official courseware",
        "Exam fee not included — arrange separately",
        "Cisco DevNet sandbox access (always-on)",
        "Nexperts GitLab CI environment for labs",
        "3 timed mock exams + Python drill",
        "Reference Python automation library",
        "Post-course instructor access (30 days)",
        "Cisco digital badge via Credly"],
    verify_items=[
        "Verifiable on Cisco Certification Tracker",
        "Digital badge via Credly / Cisco",
        "Industry-standard credential",
        "LinkedIn certificate integration"],
    guarantee_text="Follow our programme and clear the mock threshold before booking. Dedicated exam coaching and instructor support included.",
))


# ============================================================================
# 8. MS-700: MANAGING MICROSOFT TEAMS
# ============================================================================
BATCH.append(dict(
    slug="ms-700",
    title="MS-700: Managing Microsoft Teams",
    title_html='MS-700<br><em>Teams Administrator Associate</em>',
    vendor_short="Microsoft", watermark="MS-700", crumb_vendor="Microsoft",
    subtitle="Plan, configure and manage Microsoft Teams \u2014 voice, meetings, governance, security and devices \u2014 mapped to MS-700. The most-hired-for collaboration cert in MY enterprises.",
    badges=[("cb-vendor","Microsoft Authorised"),("cb-level","Associate"),("cb-new","2026 Objectives"),("cb-hot","Top Collab Cert in MY")],
    hero_meta=common_meta("3 days / 24 hrs","Instructor-Led + Teams Sandbox","On-site \u00b7 Virtual \u00b7 Hybrid",94,"12 May 2026"),
    hero_img=HERO_IMG,
    quick_wins=[
        ("\U0001F465","Teams & channels","Templates, governance, lifecycle, sensitivity labels, retention"),
        ("\U0001F4DE","Teams Phone","Voice routing, calling plans, Direct Routing, Operator Connect"),
        ("\U0001F4F9","Meetings & events","Live Events, Town Halls, Premium meetings, recording governance"),
        ("\U0001F510","Security & compliance","DLP, sensitivity labels, retention, eDiscovery, Defender for Teams")],
    overview_eyebrow="What this course is",
    overview_head=("Where Teams stops being","just chat."),
    overview_p1="MS-700 is Microsoft's Teams Administrator Associate credential. It validates that you can plan, deploy and govern Microsoft Teams at enterprise scale \u2014 voice, meetings, devices, governance, security and compliance.",
    overview_p2="At Nexperts, MS-700 is delivered on a real M365 + Teams tenant. By day 3 you've configured policies for messaging, meetings and apps; deployed Teams Phone with both Calling Plan and Direct Routing options; configured DLP + sensitivity labels for Teams; and built a Live Event for 1,000 attendees.",
    overview_quote="MS-700 is the cert that filters Teams admins from people who 'use Teams'. Every MY enterprise running M365 needs at least one MS-700 holder \u2014 it's the most undervalued admin cert in the M365 family.",
    overview_p3="The 2026 MS-700 update sharpened the focus on Teams Premium, Teams Phone Mobile, Operator Connect, Town Halls and the new Defender for Teams. We cover all four with hands-on labs.",
    who_for=[
        ("\U0001F4F1","M365 administrators","Already running tenant admin. MS-700 is the formal Teams credential."),
        ("\U0001F468\u200D\U0001F4BB","Modern workplace consultants","Selling and delivering Teams to MY customers. MS-700 raises credibility."),
        ("\U0001F4DE","Voice / UC engineers","Coming from Cisco / Avaya. MS-700 is the Teams Phone bridge."),
        ("\U0001F31F","MS-102 / MD-102 holders","Natural progression. Add Teams depth to your M365 base."),
        ("\U0001F4BC","Collaboration leads","Owning Teams strategy. MS-700 raises technical credibility."),
        ("\U0001F510","Compliance officers","From DLP / records perspective. MS-700 covers Teams DLP and retention.")],
    prereqs=[
        "Working knowledge of Microsoft 365 administration",
        "Comfortable with Teams Admin Center and PowerShell",
        "Basic understanding of voice / SIP concepts (helpful for Teams Phone)",
        "Familiarity with Microsoft Purview compliance basics"],
    prereqs_note="No M365 admin experience? Ask about our MS-900 \u2192 MS-700 bundle.",
    curriculum_eyebrow="Course Curriculum",
    curriculum_head=("Five domains.","One Teams operator's toolkit."),
    curriculum_intro="MS-700 is structured into Plan & Configure Teams, Manage Teams & App Policies, Manage Meetings & Events, Configure Teams Phone, and Monitor & Troubleshoot. We deliver in operate-the-tenant order.",
    modules=[
        ("01","Plan & Configure Microsoft Teams",[
            "Teams architecture and dependencies",
            "Network preparation \u2014 bandwidth, QoS, advisor",
            "Identity \u2014 Entra ID, guest access, B2B",
            "External access vs guest access vs federation",
            "Teams clients and devices \u2014 desktop, web, mobile, room",
            "Lab: Run Teams network advisor + configure QoS for WFH and office"]),
        ("02","Manage Teams & App Policies",[
            "Teams creation policies and templates",
            "Sensitivity labels for Teams",
            "Org-wide Teams (1, 2, 3) and lifecycle",
            "App permission policies and setup policies",
            "Teams app catalogue and Microsoft store",
            "Lab: Configure templates + sensitivity labels for 4 personas"]),
        ("03","Manage Meetings & Events",[
            "Meeting policies and meeting settings",
            "Live Events and Town Halls",
            "Teams Premium \u2014 advanced webinar, intelligent recap",
            "Recording governance and retention",
            "Breakout rooms, watermarking, e2e encryption",
            "Lab: Build a 1,000-attendee Live Event with attendee report"]),
        ("04","Configure Teams Phone",[
            "Calling Plans \u2014 licensing, number porting",
            "Direct Routing \u2014 SBC, gateway, voice routes",
            "Operator Connect deployment",
            "Auto attendants and call queues",
            "Emergency calling and dynamic location",
            "Lab: Provision Teams Phone for 50 users with Direct Routing"]),
        ("05","Monitor, Troubleshoot & Govern",[
            "Teams Admin Center monitoring",
            "Call Quality Dashboard (CQD) deep dive",
            "Diagnostics, logs and call analytics",
            "Defender for Teams and security defaults",
            "DLP, retention and eDiscovery for Teams",
            "Lab: Investigate a real call-quality incident via CQD"])],
    labs_eyebrow="Hands-On Teams Sandbox",
    labs_head=("9 builds.","Real M365 + Teams."),
    labs_intro="Every learner gets an M365 + Teams sandbox tenant with simulated phone numbers and Direct Routing SBC. By day 3 you've operated a real Teams tenant.",
    labs=[
        ("01","Tenant Bootstrap","Bootstrap a Teams tenant with templates + sensitivity labels for 4 personas.","lt-recon","Setup"),
        ("02","Network Advisor","Run network advisor + configure QoS for WFH and office paths.","lt-defend","Network"),
        ("03","Meeting Policies","Configure meeting policies for 4 personas + live event policy.","lt-defend","Meetings"),
        ("04","Live Event Build","Build a 1,000-attendee Live Event. Validate attendee report and recording.","lt-recon","Event"),
        ("05","Teams Phone Provision","Provision Teams Phone for 50 users via Direct Routing + SBC simulation.","lt-recon","Voice"),
        ("06","Auto Attendant","Build a 3-tier auto attendant with after-hours and holiday routing.","lt-recon","Voice"),
        ("07","DLP for Teams","Configure DLP + sensitivity labels for Teams. Validate detection.","lt-defend","Compliance"),
        ("08","Defender for Teams","Enable Defender for Teams. Validate phishing-link rendering.","lt-defend","Security"),
        ("09","CQD Investigation","Investigate a seeded call-quality incident via Call Quality Dashboard.","lt-forensic","Ops")],
    labs_footer="+ 12 micro-tasks across Teams Admin Center, PowerShell and Graph PowerShell SDK.",
    exam_eyebrow="Exam Information",
    exam_head=("One exam.","Mostly scenarios + recall."),
    exam_intro="MS-700 is 40\u201360 questions over 100 minutes. The exam blends scenario items (which policy do you apply?) with admin-recall items. Most candidates pass on first attempt with our programme.",
    exam_main=dict(name="Microsoft MS-700 Exam",rows=[
        ("Questions","40 \u2013 60 (scenario + MCQ)"),
        ("Duration","100 minutes"),
        ("Passing score",'<span class="pass-highlight">700 / 1000</span>'),
        ("Format","Pearson VUE / Online proctored"),
        ("Validity","1 year + free annual renewal assessment"),
        ("Industry avg pass rate",'<span class="fail-note">~74% first attempt</span>'),
        ("Nexperts pass rate",'<span class="pass-highlight">94% first attempt</span>')]),
    exam_optional=dict(name="Teams Phone Drill",rows=[
        ("Drill length","2-hour structured drill"),
        ("Format","Whiteboard + portal \u2014 you decide, peers challenge"),
        ("Items practised","12 phone-routing scenarios"),
        ("Common gotchas","Calling Plans vs DR vs Operator Connect"),
        ("Strategy","Read country first, technology second"),
        ("Outcome","Phone-question uplift +18%"),
        ("Walkthrough","Past scenario archive provided")]),
    mock_title="Our Dual-Mock Programme",
    mock_programme=[
        ("01","Diagnostic Mock","End of day 1. Sets the baseline. Average 68%."),
        ("02","Final Clearance","End of day 3. Full timed simulation. 85%+ before we book. Average 88%."),
        ("03","Quick-Recall Round","Optional 30-minute flash quiz before the exam. Confidence builder.")],
    pass_rate=94,
    pass_head_html='94% of our MS-700 candidates<br>pass <em>on first attempt.</em>',
    pass_intro="The Microsoft global first-attempt rate for MS-700 sits around 74%. We hit 94% by spending 60% of class time on a real tenant and gating booking on a clearance mock.",
    pass_pills=["Real Teams tenant","Phone routing drill","94% first attempt","Direct Routing playbook"],
    pass_compare=[
        ("Industry average: ~74%","Most candidates know the Teams admin centre but freeze on Teams Phone scenarios. Direct Routing vs Operator Connect vs Calling Plan is genuinely confusing without a reference framework."),
        ("Nexperts: 94%","We deploy real Teams Phone on the sandbox. We drill phone-routing decisions on the whiteboard. We gate booking on a clearance mock.")],
    next_eyebrow="Your Modern Workplace Path",
    next_head=("MS-700 pairs with","MS-102 and MD-102."),
    next_steps_intro="MS-700 stacks naturally with MS-102 (M365 Administrator) for tenant-level breadth or AZ-140 (Virtual Desktop) for the modern-workplace combo.",
    next_steps=[
        ("Before this","No required prereq","Helpful: 1\u20132 years M365 admin experience, MS-900 conceptual base.","View MS-900 \u2192"),
        ("You are here","MS-700: Managing Microsoft Teams","Teams Administrator Associate \u2014 plan, configure, secure, govern.","Currently viewing \u2192"),
        ("Recommended next","MS-102 or AZ-140","Tenant administration or Virtual Desktop specialty.","View MS-102 \u2192")],
    path_name="Modern workplace",
    path_chips=[("MS-900","prev"),("MS-700","you"),("MS-102","next"),("MD-102","prev"),("AZ-140","prev")],
    salary_html='Expected salary range after MS-700: <strong style="color:#86efac">RM 7,000 \u2013 RM 11,500/month</strong> for Teams admin / collaboration engineer roles in MY MNCs.',
    reviews_eyebrow="Student Reviews",
    reviews_head=("What our MS-700","engineers say."),
    reviews_summary=("4.8",87,11,2,98),
    reviews=[
        ("\u2605\u2605\u2605\u2605\u2605","Live Event lab is exactly what's being asked for in production. Built a 2,500-attendee Town Hall the week after using these patterns.","rav-b","NA","Nadiah Aziz","M365 Administrator \u00b7 Maybank","\u2713 Passed first attempt"),
        ("\u2605\u2605\u2605\u2605","Teams Phone with Direct Routing was the highlight. Coming from a Cisco background, the bridge made everything click. Cleared the cert in 1 week after class.","rav-m","TS","Tan Sue Ling","UC Engineer \u00b7 NTT MY","\u2713 Passed first attempt"),
        ("\u2605\u2605\u2605\u2605\u2605","CQD investigation lab is genuinely the most useful single drill. We're now using CQD for every quarterly review at our company.","rav-g","BR","Bharath Ramachandran","IT Lead \u00b7 KPMG MY","\u2713 Passed first attempt"),
        ("\u2605\u2605\u2605\u2605","Best Microsoft cert prep I've taken. Mock-3 was harder than the real exam. Walked into the exam confident.","rav-a","NN","Norhanis Najib","Modern Workplace Consultant \u00b7 Sime Darby","\u2713 Passed first attempt")],
    price="RM 3,200", price_orig="RM 3,500", price_save="Save 9%",
    price_note="Per person \u00b7 Includes Teams sandbox, courseware",
    sidebar_meta=[
        ("Duration","3 days / 24 hrs"),
        ("Next intake","12 May 2026"),
        ("Format","On-site \u00b7 Hybrid \u00b7 Virtual"),
        ("Level","Associate"),
        ("Language","English"),
        ("Cert body","Microsoft"),
        ("Exam",'<span class="smeta-badge">Not included</span>')],
    whats_included=[
        "Microsoft official courseware MS-700",
        "Exam fee not included — arrange separately",
        "M365 + Teams sandbox tenant",
        "Direct Routing SBC simulation",
        "2 timed mock exams + phone drill",
        "Live Event reference templates",
        "Post-course instructor access (30 days)",
        "Microsoft digital badge via Credly"],
    verify_items=[
        "Verifiable on Microsoft Learn transcript",
        "Digital badge via Credly / Microsoft",
        "Industry-standard credential",
        "LinkedIn certificate integration"],
    guarantee_text="Follow our programme and clear the mock threshold before booking. Dedicated exam coaching and instructor support included.",
))
