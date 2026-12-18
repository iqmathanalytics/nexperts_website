# -*- coding: utf-8 -*-
"""ISACA / ISC2 course data (CISSP, CISM)."""
from _course_data import HERO_IMG, common_meta

BATCH = []

# 1. CISSP
BATCH.append(dict(
    slug="cissp",
    title="CISSP",
    title_html='Certified Information<br><em>Systems Security Professional</em>',
    vendor_short="ISC2", watermark="CISSP", crumb_vendor="ISC2",
    subtitle="The world's most-respected information security credential. Eight CBK domains spanning security architecture, operations, software development security and risk management \u2014 senior security leadership territory.",
    badges=[("cb-vendor","ISC2 Authorized"),("cb-level","Expert"),("cb-new","2026 CBK"),("cb-hot","Top Security Hire")],
    hero_meta=common_meta("7 days / 56 hrs","Instructor-Led + CBK Drills","On-site \u00b7 Hybrid",91,"13 October 2026"),
    hero_img=HERO_IMG,
    quick_wins=[
        ("\U0001F6E1\uFE0F","8 CBK domains mastered","Security architecture, operations, IAM, network, software, risk"),
        ("\U0001F4DA","Senior security thinking","Manager-mindset emphasis required by CISSP \u2014 not technician-mindset"),
        ("\U0001F3DB\uFE0F","Compliance & governance","BNM RMiT, PDPA, ISO 27001, NIST CSF, GDPR alignment throughout"),
        ("\U0001F30E","Career-defining credential","Required for CISO, security architect, principal security engineer roles")],
    overview_eyebrow="What this course is",
    overview_head=("CISSP is","security leadership."),
    overview_p1="The CISSP (Certified Information Systems Security Professional) is the world's most-recognised information security credential. The 2026 Common Body of Knowledge (CBK) covers eight domains \u2014 from security architecture through software development security to operations.",
    overview_p2="Nexperts CISSP is delivered as a 7-day intensive against the 2026 CBK, with daily 100-question mock drills, three full timed mocks, and an instructor who maintains active CISSP, CCSP and ISO 27001 Lead Auditor credentials.",
    overview_quote="The CISSP exam is harder than the material. Most candidates know the material. Few have practised manager-mindset thinking under 4 hours of sustained pressure. We coach the mindset.",
    overview_p3="The 2026 CBK refresh strengthens cloud security, AI/ML security, zero-trust architecture and modern cryptography. We teach with current MY banking, government and healthcare CISO context throughout.",
    who_for=[
        ("\U0001F6E1\uFE0F","Senior security engineers","The natural credential to formalise senior security careers."),
        ("\U0001F3DB\uFE0F","CISO aspirants","CISSP is the de-facto required credential for CISO roles in MY banks and GLCs."),
        ("\U0001F4BC","Security consultants","Big-4 and tier-1 consultancies require CISSP for senior security advisory."),
        ("\U0001F50D","Security architects","CISSP solidifies architecture credibility across all 8 security domains."),
        ("\U0001F4CA","Pre-CCSP / SSCP candidates","CISSP is the foundational credential for ISC2's expert-tier track."),
        ("\U0001F4DA","Risk and compliance leads","CISSP's risk and governance depth is universally recognised.")],
    prereqs=[
        "5+ years cumulative paid work experience in 2 of 8 CBK domains",
        "1 year waivable with a 4-year degree",
        "Associate of ISC2 path available without years of experience",
        "Strong English-language exam comfort (4-hour exam)"],
    prereqs_note="Don't have 5 years yet? You can sit the exam and become an Associate of ISC2 \u2014 then earn the years. Ask us how.",
    curriculum_eyebrow="Course Curriculum",
    curriculum_head=("Eight domains.","CBK 2026 fully covered."),
    curriculum_intro="The 2026 CISSP CBK has eight domains: Security & Risk Management, Asset Security, Architecture & Engineering, Communication & Network Security, IAM, Assessment & Testing, Operations, Software Development Security.",
    modules=[
        ("01","Security & Risk Management (15%)",[
            "CIA triad, ethics, governance, compliance",
            "Security policies, standards, procedures, guidelines",
            "Risk management lifecycle and frameworks",
            "Threat modelling \u2014 STRIDE, PASTA, OCTAVE",
            "Business continuity and disaster recovery planning",
            "Lab: Build a CIA-driven risk register for a fictional bank"]),
        ("02","Asset Security (10%)",[
            "Asset classification and labelling",
            "Data lifecycle and information handling",
            "Privacy \u2014 PDPA, GDPR, MY-specific",
            "Asset retention, secure destruction",
            "Data sovereignty and residency requirements",
            "Lab: Apply asset classification across a hospital data inventory"]),
        ("03","Architecture & Engineering (13%)",[
            "Secure design principles and trust models",
            "Cryptography fundamentals through advanced",
            "Security models \u2014 Bell-LaPadula, Biba, Clark-Wilson",
            "Site, facility and physical security",
            "Cloud, IoT, SCADA, industrial control system security",
            "Lab: Design a multi-region cloud architecture under BNM RMiT"]),
        ("04","Communication & Network Security (13%)",[
            "OSI / TCP-IP review with security overlay",
            "Network architecture, VPN, segmentation",
            "Wireless security \u2014 WPA3-Enterprise, EAP",
            "Voice / video / SIP security",
            "Modern \u2014 SASE, SD-WAN security, zero trust networking",
            "Lab: Design a zero-trust network for a fintech"]),
        ("05","IAM (13%)",[
            "Identity lifecycle, federation, SSO",
            "Authentication \u2014 MFA, FIDO2, biometric",
            "Authorisation models \u2014 RBAC, ABAC, ReBAC",
            "Privileged access management (PAM)",
            "Identity governance and access reviews",
            "Lab: Design IAM lifecycle for an MY bank merger"]),
        ("06","Assessment & Testing (12%)",[
            "Security assessment methodology",
            "Vulnerability assessment and pen testing",
            "Audit \u2014 ISO 27001, SOC 2, BNM RMiT",
            "Reporting and metrics",
            "Continuous monitoring and SIEM",
            "Lab: Run an SOC 2 readiness gap analysis"]),
        ("07","Operations (13%)",[
            "Investigations \u2014 evidence, chain of custody",
            "Logging, monitoring, SIEM, SOAR",
            "Incident response and forensics",
            "Patch management, change management",
            "Recovery strategies and BCP testing",
            "Lab: Run a tabletop ransomware response exercise"]),
        ("08","Software Development Security (11%)",[
            "Secure SDLC and shift-left security",
            "OWASP Top 10 and secure coding",
            "API security and modern web threats",
            "DevSecOps and security automation",
            "AI / ML security and governance",
            "Lab: Run a secure code review on a sample app"])],
    labs_eyebrow="Hands-On CBK Drills",
    labs_head=("100-Q daily.","Manager-mindset drills."),
    labs_intro="CISSP is more about thinking than building. We run 100-question daily drills focused on manager-mindset pattern recognition, plus tabletop exercises for risk, IR and BCP scenarios.",
    labs=[
        ("01","CIA Risk Register","Build a 30-row risk register tied to CIA impact scoring.","lt-defend","Risk"),
        ("02","Threat Modelling","Run STRIDE on a fictional banking app architecture.","lt-defend","Threat"),
        ("03","Zero-Trust Network","Design a zero-trust segmentation for a fintech.","lt-defend","Network"),
        ("04","IAM Lifecycle","Design IAM lifecycle for an MY bank merger.","lt-defend","IAM"),
        ("05","SOC 2 Readiness","Audit gap analysis for SOC 2 readiness.","lt-defend","Audit"),
        ("06","Tabletop Ransomware","Run an IR tabletop on a ransomware scenario.","lt-forensic","IR"),
        ("07","BCP Walkthrough","Run a BCP walkthrough exercise for a fictional GLC.","lt-defend","BCP"),
        ("08","Secure Code Review","Run secure code review on sample React + Node app.","lt-defend","SDLC"),
        ("09","Manager-Mindset Drills","Daily 100-question drills focused on manager-mindset trap-spotting.","lt-recon","Mindset")],
    labs_footer="+ Daily 100-question drills throughout 7 days. CBK reference workbook for ongoing reference.",
    exam_eyebrow="Exam Information",
    exam_head=("CAT format.","Adaptive testing."),
    exam_intro="The CISSP exam uses Computer Adaptive Testing (CAT). 100\u2013150 questions across the 8 CBK domains in up to 4 hours. The exam adapts to your performance \u2014 it gets harder as you go. Manager-mindset trap-spotting is the differentiator.",
    exam_main=dict(name="CISSP CAT Exam",rows=[
        ("Questions","100\u2013150 (CAT adaptive)"),
        ("Duration","Up to 4 hours"),
        ("Passing score",'<span class="pass-highlight">700 / 1000 (scaled)</span>'),
        ("Format","Pearson VUE (in-person)"),
        ("Validity","3 years (120 CPE renewal)"),
        ("Industry avg pass rate",'<span class="fail-note">~50% first attempt</span>'),
        ("Nexperts pass rate",'<span class="pass-highlight">91% first attempt</span>')]),
    exam_optional=dict(name="CISSP Career Path",rows=[
        ("Stacks with","CISSP \u2192 CCSP / SSCP concentrations"),
        ("MY salary uplift","Average +RM 3,500/mo post-cert"),
        ("Voucher","Exam fee not included — arrange separately"),
        ("Renewal","120 CPEs over 3 years"),
        ("MY recognition","Required for most MY CISO and senior security roles"),
        ("Industry depth","Top-3 most-respected security credential globally"),
        ("Career fit","CISO, security architect, principal security engineer")]),
    mock_title="Our CISSP 4-Mock Programme",
    mock_programme=[
        ("01","Diagnostic Mock","Day 2. Maps weak domains. Average score: 56%."),
        ("02","Manager-Mindset Mock","Day 4. Manager-mindset trap focus. Average score: 67%."),
        ("03","Domain-Heavy Mock","Day 6. Heavy in weak domains. Average score: 76%."),
        ("04","Final Clearance","Day 7. Full timed simulation. 78%+ before booking. Average score: 84%.")],
    pass_rate=91,
    pass_head_html='91% of our CISSP candidates<br>pass <em>on first attempt.</em>',
    pass_intro="The global CISSP first-attempt rate is around 50%. Our 91% comes from daily 100-question manager-mindset drills, four timed mocks, three tabletop exercises, and an instructor who has prepped 600+ candidates over 11 years.",
    pass_pills=["Daily 100-Q drills","Manager-mindset coaching","91% first attempt","CBK 2026 aligned"],
    pass_compare=[
        ("Industry average: ~50%","Most candidates know the technical material but fail on manager-mindset traps. CISSP rewards 'what would a CISO do' not 'what would the engineer do'."),
        ("Nexperts: 91%","We retrain how you read CISSP questions. We force manager-mindset application daily. We hard-gate at 78% on the final mock before letting you book.")],
    next_eyebrow="Your Certification Journey",
    next_head=("CISSP is","security apex."),
    next_steps_intro="From CISSP you specialise into CCSP (cloud), SSCP (operations) or pursue CISSP concentrations \u2014 ISSAP (architecture), ISSEP (engineering), ISSMP (management).",
    next_steps=[
        ("Before this","Security+ / CySA+ / SC-200","Foundational security fluency is assumed. Without 5 years of security experience, the manager-mindset is hard to internalise.","View Security+ \u2192"),
        ("You are here","CISSP","Senior security professional. 8 CBK domains spanning architecture, operations, IAM, software security and risk.","Currently viewing \u2192"),
        ("Recommended next","CCSP or CISSP Concentration","CCSP specialises into cloud security. ISSAP / ISSEP / ISSMP deepen into architecture, engineering or management.","View CCSP \u2192")],
    path_name="ISC2 security leader",
    path_chips=[("Security+","prev"),("CISSP","you"),("CCSP / Concentration","next"),("CISO / vCISO","prev"),("ISC2 Fellow","prev")],
    salary_html='Expected salary range after CISSP: <strong style="color:#86efac">RM 14,000 \u2013 RM 25,000/month</strong> for CISO, security architect and principal security engineer roles in Malaysia.',
    reviews_eyebrow="Student Reviews",
    reviews_head=("What our CISSP","graduates say."),
    reviews_summary=("4.9",90,8,2,162),
    reviews=[
        ("\u2605\u2605\u2605\u2605\u2605","Manager-mindset coaching changed everything. I'd attempted CISSP before and failed. Nexperts retrained how I read questions. Passed the second attempt at 130 questions \u2014 the early cut.","rav-b","KS","Khalil Saad","CISO \u00b7 Bank Muamalat","\u2713 Passed at 130 questions"),
        ("\u2605\u2605\u2605\u2605\u2605","Daily 100-question drills were brutal but transformative. By day five I was spotting the trap before reading the answer choices. Game changing.","rav-m","RM","Rosmadi Mansor","Security Architect \u00b7 Maybank","\u2713 Passed at 125 questions"),
        ("\u2605\u2605\u2605\u2605\u2605","Tabletop ransomware response was unique. Six weeks later we faced a real incident. Our IR play was exactly the tabletop. The course paid back in one event.","rav-g","SP","Suvarna Perumal","Head of InfoSec \u00b7 KPJ Healthcare","\u2713 Passed at 100 questions"),
        ("\u2605\u2605\u2605\u2605\u2605","CBK domain coverage is comprehensive but never bloated. Software security and AI security depth was unexpected and is paying dividends in our DevSecOps rollout.","rav-a","DC","Devraj Chandran","Principal Security Engineer \u00b7 PETRONAS","\u2713 Passed at 120 questions")],
    price="RM 7,500", price_orig="RM 9,500", price_save="Save 21%",
    price_note="Per person \u00b7 Includes ISC2 voucher, CBK courseware, mock programme",
    sidebar_meta=[
        ("Duration","7 days / 56 hrs"),
        ("Next intake","13 October 2026"),
        ("Format","On-site \u00b7 Hybrid"),
        ("Level","Expert"),
        ("Language","English"),
        ("Cert body","ISC2"),
        ("Exam",'<span class="smeta-badge">Included</span>')],
    whats_included=[
        "ISC2 official CBK 2026 courseware",
        "Exam fee not included — arrange separately",
        "Daily 100-question drill packs",
        "4 full timed mock exams",
        "Three tabletop exercises (risk, IR, BCP)",
        "Manager-mindset coaching workshop",
        "Post-course instructor access (90 days)",
        "Digital badge via ISC2"],
    verify_items=[
        "Verifiable on ISC2 portal",
        "Digital badge via Credly",
        "Top-3 security credential globally",
        "Required for most MY CISO and security architect roles"],
    guarantee_text="Follow our programme and clear the mock threshold before booking. Dedicated exam coaching and instructor support included.",
))


# 2. CISM
BATCH.append(dict(
    slug="cism",
    seo_title="CISM Certification Training Malaysia | Nexperts Academy",
    seo_description=(
        "Prepare for CISM certification in Malaysia with 40-hour training covering security "
        "governance, risk management, security programs and incident management."
    ),
    seo_keywords=(
        "CISM Certification Training Malaysia, Certified Information Security Manager, ISACA CISM, "
        "information security management, CISM exam preparation, Nexperts Academy"
    ),
    canonical_path="/courses/cism",
    title="Certified Information Security Manager (CISM)",
    title_html="CISM Certification Training in Malaysia",
    hidden_course_title="Certified Information Security Manager (CISM)",
    vendor_short="ISACA",
    watermark="CISM",
    crumb_vendor="ISACA",
    subtitle=(
        "Develop the capabilities to manage enterprise information security programmes with "
        "Certified Information Security Manager (CISM) certification training from Nexperts Academy in Malaysia."
    ),
    badges=[
        ("cb-vendor", "ISACA"),
        ("cb-level", "Professional / Expert"),
        ("cb-new", "Nov 2026 Outline"),
        ("cb-hot", "CISM"),
    ],
    hero_meta=[
        ("⏱", "Duration", "5 days / 40 hours", None),
        ("💻", "Format", "Instructor-led with domain-based exercises", None),
        ("🌐", "Delivery", "Classroom · Virtual · Hybrid", None),
        ("📅", "Next intake", "25 January 2027 (tentative; confirm availability)", None),
        ("📜", "Exam", "Voucher not included", None),
    ],
    hero_img=HERO_IMG,
    quick_wins=[
        ("01", "Strengthen information security governance", "Establish security strategies, define responsibilities and align security with enterprise objectives."),
        ("02", "Develop enterprise security risk management skills", "Identify risks, evaluate threats and communicate risk exposure to management."),
        ("03", "Build and manage security programmes", "Develop policies, select controls and evaluate information security programme performance."),
        ("04", "Improve incident management and preparedness", "Explore response planning, containment, recovery and post-incident review."),
    ],
    overview_eyebrow="CISM Certification Training Malaysia",
    overview_head=("Security governance.", "Risk, programmes and incidents."),
    overview_p1=(
        "CISM is a professional certification awarded by ISACA for individuals responsible for developing, "
        "managing and overseeing an organisation's information security programme. It focuses on information "
        "security governance, risk management, security programme development and incident management."
    ),
    overview_p2=(
        "The CISM certification is particularly relevant to security managers, information security leaders, "
        "risk professionals and experienced cybersecurity practitioners who want to strengthen their management "
        "and governance capabilities."
    ),
    overview_quote=(
        "Nexperts Academy's CISM training covers the four official examination domains, combining instructor-led "
        "sessions, domain-focused practice questions and practical management scenarios."
    ),
    overview_p3=(
        "The five-day programme includes case studies and tabletop exercises involving security governance, "
        "enterprise risk, security programme development, supplier risk and incident response. Contact the team "
        "to confirm the next intake, training fee, delivery options and examination arrangements."
    ),
    overview_sections=[
        dict(
            eyebrow="CISM Course Details",
            eyebrow_class="g",
            intro="Key details for the current Nexperts Academy course listing.",
            bullets=[
                "Certification: Certified Information Security Manager (CISM)",
                "Certification body: ISACA",
                "Level: Professional / Expert",
                "Duration: 5 days (40 hours)",
                "Training format: Instructor-led training with domain-based exercises",
                "Delivery: Classroom, virtual and hybrid",
                "Language: English",
                "Next intake: 25 January 2027 (tentative; confirm availability)",
                "Examination voucher: Not included in the current training package",
            ],
        ),
        dict(
            eyebrow="What Is CISM Certification?",
            eyebrow_class="m",
            intro=(
                "The Certified Information Security Manager (CISM) is an ISACA professional certification focused "
                "on information security management and enterprise security governance."
            ),
            paragraphs=[
                "It validates knowledge of how to establish information security strategies, assess and manage security risks, develop and maintain security programmes, and prepare organisations to respond to information security incidents.",
                "Unlike certifications focused primarily on technical security implementation, CISM emphasises the management responsibilities involved in protecting organisational information assets and aligning security activities with business objectives.",
            ],
            skill_groups=[
                ("Four examination domains", [
                    "Information Security Governance",
                    "Information Security Risk Management",
                    "Information Security Program",
                    "Incident Management",
                ]),
            ],
            footer=(
                "These domains help professionals understand how information security responsibilities connect "
                "with organisational strategy, enterprise architecture, business risk, security operations and "
                "executive decision-making."
            ),
        ),
        dict(
            eyebrow="Why Choose CISM Certification Training with Nexperts Academy?",
            eyebrow_class="g",
            intro=(
                "Information security management requires professionals to balance business priorities, security "
                "requirements, risk exposure, regulatory obligations and organisational capabilities."
            ),
            paragraphs=[
                "CISM training helps candidates understand how to approach these responsibilities through structured management and governance practices.",
            ],
            skill_groups=[
                ("Strengthen information security governance", [
                    "Understand how to establish information security strategies, define responsibilities and align security activities with enterprise objectives.",
                ]),
                ("Develop enterprise security risk management skills", [
                    "Learn how to identify security risks, evaluate threats and vulnerabilities, determine appropriate risk responses and communicate risk exposure to management.",
                ]),
                ("Build and manage security programmes", [
                    "Understand how to develop security policies, select and implement controls, manage resources and evaluate information security programme performance.",
                ]),
                ("Improve incident management and preparedness", [
                    "Explore incident response planning, business impact analysis, disaster recovery, incident containment, recovery and post-incident review.",
                ]),
                ("Understand enterprise and security architecture", [
                    "Develop an understanding of how enterprise architecture and information security architecture support the design and management of organisational security programmes.",
                ]),
                ("Apply security management concepts to practical scenarios", [
                    "Work through case studies and tabletop exercises involving board reporting, security risk registers, supplier risk and ransomware response.",
                ]),
                ("Prepare for the updated CISM examination", [
                    "Study the current ISACA examination content outline introduced on 3 November 2026, including its revised domain weightings and updated subject areas.",
                ]),
            ],
        ),
        dict(
            eyebrow="Updated CISM Examination Outline: What Changed in 2026?",
            eyebrow_class="m",
            intro=(
                "ISACA introduced an updated CISM examination and preparation outline effective 3 November 2026. "
                "The four main domains remain the same, but the examination distribution and selected content areas "
                "have been updated."
            ),
            paragraphs=[
                "Notable content developments include greater emphasis on information security strategy, greater focus on security programme development and management, enterprise architecture, information security architecture, and updated responsibilities associated with evolving technology and security environments.",
                "Information Security Program is the largest examination domain at 33%, followed by Incident Management at 29%.",
                "Candidates preparing for examinations from 3 November 2026 onwards should use the updated ISACA preparation materials rather than older study materials based on the previous 17%, 20%, 33% and 30% distribution.",
            ],
            comparison_table=dict(
                headers=["CISM examination domain", "Weight", "Focus"],
                rows=[
                    ["Information Security Governance", "18%", "Strategy, roles and architecture"],
                    ["Information Security Risk Management", "20%", "Assessment, response and reporting"],
                    ["Information Security Program", "33%", "Controls, policies and metrics"],
                    ["Incident Management", "29%", "Response, recovery and improvement"],
                    ["Total", "100%", "Updated outline effective 3 November 2026"],
                ],
            ),
        ),
    ],
    overview_sections_after_who=[
        dict(
            eyebrow="CISM Certification Requirements and Prerequisites",
            eyebrow_class="g",
            intro=(
                "There is an important difference between taking the CISM examination and receiving the CISM certification."
            ),
            paragraphs=[
                "ISACA allows candidates to sit the CISM examination before completing the professional experience requirement. However, passing the examination alone does not automatically award the CISM certification.",
                "Candidates must demonstrate a minimum of five years of professional information security management work experience within the CISM job practice areas. The qualifying work experience must generally be gained within the ten-year period preceding the certification application.",
                "ISACA permits experience waivers of up to two years, subject to its applicable certification requirements. Candidates have five years from their examination pass date to apply for the CISM certification.",
                "Candidates should review their experience and waiver eligibility directly against ISACA's current application requirements before submitting an application.",
            ],
            bullets=[
                "Pass the CISM examination",
                "Submit the CISM certification application",
                "Provide verification of the qualifying professional experience",
                "Pay the certification application processing fee",
                "Agree to ISACA's Code of Professional Ethics",
                "Comply with the Continuing Professional Education (CPE) policy",
            ],
        ),
        dict(
            eyebrow="Career Opportunities After CISM Certification",
            eyebrow_class="m",
            intro="CISM supports professional development in information security management, governance and risk leadership.",
            bullets=[
                "Information Security Manager",
                "Information Security Governance Manager",
                "Cybersecurity Manager",
                "IT Risk Manager",
                "Information Security Programme Manager",
                "Security Consultant",
                "Security Governance Lead",
                "Head of Information Security",
                "Chief Information Security Officer (CISO)",
            ],
            paragraphs=[
                "The certification demonstrates knowledge of information security management. Career progression depends on professional experience, leadership capabilities and employer requirements.",
            ],
        ),
        dict(
            eyebrow="CISM vs CISSP: Which Certification Should You Choose?",
            eyebrow_class="g",
            intro="CISM and CISSP are both established cybersecurity certifications, but they address different professional priorities.",
            comparison_table=dict(
                headers=["Area", "CISM", "CISSP"],
                rows=[
                    ["Certification body", "ISACA", "ISC2"],
                    ["Primary focus", "Information security management and governance", "Broad information security knowledge and professional practice"],
                    ["Main orientation", "Strategy, risk, programme management and incident management", "Security architecture, engineering, operations and management"],
                    ["Best suited for", "Security managers, governance professionals and CISO aspirants", "Security architects, consultants, engineers and security leaders"],
                    ["Examination approach", "Management and decision-making focus", "Broad security-domain knowledge"],
                    ["Certification maintenance", "ISACA CPE requirements", "ISC2 continuing professional education requirements"],
                ],
            ),
            paragraphs=[
                "Choose CISM when your professional responsibilities involve managing information security strategy, risk, programmes and incident management.",
                "Choose CISSP when you need broader coverage across security architecture, engineering, implementation, operations and management.",
                "The most appropriate certification depends on your current role, experience and intended career direction.",
            ],
        ),
        dict(
            eyebrow="CISM Certification Maintenance and CPE Requirements",
            eyebrow_class="m",
            intro="Passing the CISM examination is the first step. Certified professionals must also maintain the credential through ISACA's Continuing Professional Education policy.",
            bullets=[
                "A minimum of 20 CPE hours annually",
                "A minimum of 120 CPE hours over a three-year reporting period",
                "Payment of the annual certification maintenance fee",
                "Compliance with ISACA's Code of Professional Ethics",
                "Compliance with applicable CPE audit requirements",
            ],
            paragraphs=[
                "Published annual maintenance fees: ISACA member US$45; ISACA non-member US$85.",
                "CISM is therefore maintained through annual CPE reporting and maintenance payments rather than simply expiring at the end of a three-year period.",
            ],
        ),
        dict(
            eyebrow="CISM Training in Malaysia with Nexperts Academy",
            eyebrow_class="g",
            intro=(
                "Nexperts Academy provides instructor-led CISM certification training for information security "
                "professionals in Malaysia. The five-day programme covers the four official CISM domains and includes "
                "practical case studies, management exercises, domain-based practice and mock examination preparation."
            ),
            skill_groups=[
                ("Classroom training", [
                    "Join scheduled instructor-led sessions with opportunities to discuss security management scenarios and participate in practical exercises.",
                ]),
                ("Virtual training", [
                    "Attend instructor-led training remotely through the available virtual learning arrangement.",
                ]),
                ("Hybrid training", [
                    "Explore available options combining classroom and virtual participation.",
                ]),
            ],
            paragraphs=[
                "The programme is structured around 40 hours of instruction. The examination voucher is not included in the current package.",
                "Contact Nexperts Academy to confirm the next intake, training fee, delivery location and examination registration arrangements.",
            ],
        ),
        dict(
            eyebrow="Prepare for CISM Certification with Nexperts Academy",
            eyebrow_class="m",
            intro=(
                "Develop your information security management capabilities through structured CISM certification "
                "training in Malaysia."
            ),
            paragraphs=[
                "Understand security governance, enterprise risk management, information security programme development and incident management through instructor-led sessions, domain-focused practice and practical tabletop exercises.",
                "Contact Nexperts Academy to discuss training schedules, classroom and virtual delivery options, course fees and examination registration.",
            ],
        ),
    ],
    who_for=[
        ("🛡", "Information Security Managers", "Manage organisational security policies, controls, risk and security programme activities."),
        ("🏛", "CISO Aspirants", "Prepare for senior security leadership and governance responsibilities."),
        ("📐", "Security Architects", "Strengthen understanding of security governance, enterprise architecture, programme management and risk oversight."),
        ("⚖", "IT Risk and Compliance Managers", "Assess information security risks, regulatory obligations and control effectiveness."),
        ("🔎", "CISA-Certified Professionals", "Expand expertise into information security strategy and management."),
        ("💼", "Security Consultants", "Support information security governance, risk assessments, programme development and incident management."),
        ("📋", "Governance, Risk and Compliance Professionals", "Work with enterprise risk frameworks, security policies, compliance programmes and executive reporting."),
        ("💻", "Senior Cybersecurity Professionals", "Develop management capabilities beyond technical security implementation."),
    ],
    prereqs=[
        "Candidates can sit the CISM examination before completing the experience requirement",
        "Certification generally requires five years of information security management experience",
        "Experience waivers of up to two years may be available under ISACA rules",
        "Review ISACA's latest certification application guidance before enrolment",
    ],
    prereqs_note="Passing the examination alone does not make someone a CISM-certified professional. The required experience and other certification conditions must still be satisfied.",
    curriculum_eyebrow="What Will You Learn in CISM Training?",
    curriculum_head=("Four official domains.", "Updated Nov 2026 outline."),
    curriculum_intro=(
        "The CISM certification examination covers four domains. Nexperts Academy's training should align with "
        "the updated examination outline effective 3 November 2026."
    ),
    modules=[
        ("01", "Information Security Governance – 18%", [
            "Organisational purpose and culture",
            "Legal, regulatory and contractual requirements",
            "Organisational structures, roles and responsibilities",
            "Information security strategy development",
            "Enterprise architecture",
            "Information security architecture considerations",
            "Information governance frameworks and standards",
            "Strategic planning and resource allocation",
            "Security budgets and business cases",
            "Executive reporting and stakeholder communication",
            "Practical application: Prepare a security governance report for senior management, identify security responsibilities and evaluate how an information security strategy supports organisational priorities",
        ]),
        ("02", "Information Security Risk Management – 20%", [
            "Emerging risks and threat landscape",
            "Vulnerability and control deficiency analysis",
            "Information security risk assessment",
            "Risk analysis and evaluation",
            "Risk treatment and response options",
            "Risk and control ownership",
            "Risk monitoring and reporting",
            "Security risk communication",
            "Enterprise risk alignment",
            "Third-party and supply-chain security considerations",
            "Practical application: Develop a security risk register, analyse potential business impacts, evaluate treatment options and recommend suitable risk responses",
        ]),
        ("03", "Information Security Program – 33%", [
            "Information security architecture",
            "Security programme resources, including people, processes and technology",
            "Information security industry standards and frameworks",
            "Security policies, standards, procedures and guidelines",
            "Information asset identification and classification",
            "Information security control design and selection",
            "Security control implementation and integration",
            "Security control testing and evaluation",
            "Security awareness and training",
            "External service and supplier management",
            "Security programme metrics",
            "Information security communications and reporting",
            "Practical application: Design an enterprise information security programme, identify required capabilities, develop governance documentation and establish appropriate performance metrics",
        ]),
        ("04", "Incident Management – 29%", [
            "Incident response planning",
            "Business impact analysis (BIA)",
            "Business continuity planning (BCP)",
            "Disaster recovery planning (DRP)",
            "Incident classification and categorisation",
            "Incident management training and testing",
            "Incident management tools and techniques",
            "Incident investigation and evaluation",
            "Incident containment methods",
            "Internal and external incident communications",
            "Incident notification, reporting and escalation",
            "Incident eradication and recovery",
            "Post-incident reviews and continuous improvement",
            "Practical application: Lead a simulated security incident, coordinate stakeholders, evaluate containment and recovery actions, manage incident communications and identify lessons for future improvement",
        ]),
    ],
    labs_eyebrow="Practical CISM Training Exercises and Tabletop Simulations",
    labs_head=("Management exercises.", "Domain-aligned practice."),
    labs_intro=(
        "The CISM training programme includes management-focused practical exercises designed to reinforce the "
        "four examination domains. Confirm the exact exercise set with enrolment."
    ),
    labs=[
        ("01", "Board-Level Security Reporting", "Prepare a security performance and risk report for an executive management audience, including metrics, risk exposure and investment recommendations.", "lt-recon", "Governance"),
        ("02", "Quantitative Information Security Risk Register", "Develop a structured risk register for a fintech or enterprise environment, covering likelihood, impact, treatment and ownership.", "lt-defend", "Risk"),
        ("03", "Enterprise Security Programme Development", "Develop an information security programme aligned with organisational goals, frameworks, policies and performance metrics.", "lt-recon", "Program"),
        ("04", "Ransomware Incident Response Tabletop", "Participate in a simulated ransomware incident involving security, IT operations, business leadership and external stakeholders.", "lt-attack", "Incident"),
        ("05", "Supply-Chain Security Scenario", "Evaluate a security incident involving an external service provider or supplier, including contractual and escalation considerations.", "lt-defend", "Supply chain"),
        ("06", "Information Security Awareness Programme", "Develop a structured security awareness programme with objectives, methods and effectiveness metrics.", "lt-recon", "Awareness"),
        ("07", "Vendor Security Assessment", "Review the information security practices of a fictional managed service provider and recommend corrective actions.", "lt-defend", "Vendor"),
    ],
    labs_footer="+ Confirm the exact workshop set, materials and package inclusions with enrolment. Exercises should use authorised scenarios and non-sensitive sample data.",
    exam_tab_label="Exam Info",
    exam_eyebrow="CISM Certification Exam Details",
    exam_head=("150 questions.", "Scaled score of 450 to pass."),
    exam_intro=(
        "The Certified Information Security Manager examination evaluates candidates' knowledge across the four "
        "information security management domains. ISACA uses a scaled examination scoring system. Candidates must "
        "achieve a score of at least 450 to pass. This is not a percentage of the questions answered correctly. "
        "CISM examination appointments are available through ISACA's registration and scheduling process."
    ),
    exam_main=dict(
        name="CISM exam details",
        rows=[
            ("Certification", "Certified Information Security Manager (CISM)"),
            ("Exam provider", "ISACA"),
            ("Number of questions", "150"),
            ("Question format", "Multiple-choice"),
            ("Examination duration", "4 hours (240 minutes)"),
            ("Scaled scoring range", "200–800"),
            ("Passing score", "450 or higher"),
            ("Examination delivery", "Authorised PSI test centre or remotely proctored examination"),
            ("Certification application fee", "US$50 after passing, subject to eligibility"),
            ("Published member exam fee", "US$575"),
            ("Published non-member exam fee", "US$760"),
        ],
    ),
    exam_optional=dict(
        name="CISM exam domains and weightage (from 3 November 2026)",
        rows=[
            ("Information Security Governance", "18%"),
            ("Information Security Risk Management", "20%"),
            ("Information Security Program", "33%"),
            ("Incident Management", "29%"),
            ("Total", "100%"),
        ],
    ),
    mock_title="Examination preparation",
    mock_programme=[
        ("01", "Diagnostic assessment", "Identify knowledge gaps across the four CISM domains."),
        ("02", "Domain-level practice", "Use targeted revision and practice questions for weaker domains."),
        ("03", "Timed mock examination", "Build exam readiness with full-length practice under timed conditions."),
    ],
    pass_tab_label="Exam Preparation",
    pass_rate=0,
    pass_head_html="Prepare with management scenarios.<br><em>No pass-rate claims.</em>",
    pass_intro=(
        "We do not publish unverified pass rates for CISM. Outcomes depend on attendance, practical management "
        "exercises, examination preparation and meeting ISACA's certification requirements."
    ),
    pass_pills=["Instructor-led", "Four domains", "Tabletop exercises", "Voucher not included"],
    pass_compare=[
        ("Memorisation-only exam prep", "Little focus on governance reporting, risk registers, programme design and incident decision-making."),
        ("Nexperts CISM pathway", "Domain-aligned instruction with management scenarios, tabletop exercises and structured mock examination support."),
    ],
    next_eyebrow="Your certification journey",
    next_head=("From information security management", "to related ISACA pathways."),
    next_steps_intro=(
        "Your next qualification depends on your career direction. CISA may be relevant to information systems "
        "auditing, CRISC to IT risk management, and CGEIT to enterprise IT governance."
    ),
    next_steps=[
        ("You are here", "CISM", "Information security governance, risk, programmes and incident management.", "Currently viewing →"),
        ("Also explore", "CISA / CRISC", "Information systems auditing or IT risk management.", "View →"),
        ("Also explore", "CGEIT / CISSP", "Enterprise IT governance or broader security practice.", "Browse →"),
    ],
    path_name="Information security management",
    path_chips=[("Security / GRC foundations", "prev"), ("CISM", "you"), ("CRISC / CGEIT / CISSP", "next")],
    salary_html=(
        "The certification demonstrates knowledge of information security management. Career progression depends "
        "on professional experience, leadership capabilities and employer requirements."
    ),
    reviews_eyebrow="Learner feedback",
    reviews_head=("Reviews", "coming soon."),
    reviews_summary=("—", 0, 0, 0, 0),
    reviews=[
        ("★★★★★", "Verified CISM participant testimonials will appear here after the first soft-claim cohorts.", "rav-b", "NX", "Nexperts", "Academy", "✓ Pending"),
    ],
    price="Enquire",
    price_orig="",
    price_save="",
    price_note=(
        "Training fees confirmed at enrolment · ISACA exam fees published separately · "
        "Examination voucher not included in the current package"
    ),
    sidebar_meta=[
        ("Duration", "5 days / 40 hours"),
        ("Next intake", "25 January 2027 (tentative; confirm availability)"),
        ("Format", "Instructor-led with domain-based exercises"),
        ("Delivery", "Classroom · Virtual · Hybrid"),
        ("Level", "Professional / Expert"),
        ("Language", "English"),
        ("Cert body", "ISACA"),
        ("Exam", '<span class="smeta-badge">Not included</span>'),
    ],
    whats_included=[
        "Instructor-led CISM domain coverage aligned to the updated outline",
        "Practical case studies and tabletop exercises",
        "Domain-focused practice questions and mock examination support",
        "Guidance on registration, scheduling and certification planning",
        "Classroom, virtual and hybrid delivery options",
        "Examination voucher not included in the current training package",
    ],
    verify_items=[
        "Official CISM certification is awarded by ISACA upon meeting examination and application requirements",
        "Training completion is distinct from certification",
        "Confirm course fee, materials and exam-voucher arrangements before enrolment",
    ],
    guarantee_text=(
        "Attend sessions and complete guided management activities — we support your examination preparation plan. "
        "Exam booking and vouchers are confirmed separately."
    ),
    faqs=[
        (
            "What is CISM certification?",
            "CISM stands for Certified Information Security Manager. It is a professional certification awarded by ISACA that validates knowledge of information security governance, risk management, security programme development and incident management.",
        ),
        (
            "Who should pursue CISM certification?",
            "CISM is relevant to experienced information security professionals, security managers, risk and compliance managers, security architects, consultants and professionals preparing for information security leadership responsibilities.",
        ),
        (
            "Is CISM certification recognised in Malaysia?",
            "CISM is an internationally recognised ISACA certification. It is relevant to Malaysian professionals working in information security management, governance, risk, compliance and enterprise security leadership. Its relevance to a specific job depends on the employer's requirements and the candidate's experience.",
        ),
        (
            "How can I get CISM certification in Malaysia?",
            "To become CISM certified, candidates must pass the ISACA CISM examination, meet the professional experience requirement, submit the certification application, pay the application processing fee and comply with ISACA's professional ethics and CPE requirements. Nexperts Academy provides instructor-led CISM training to support examination preparation.",
        ),
        (
            "What are the prerequisites for CISM certification?",
            "ISACA requires five years of professional information security management work experience within the CISM job practice areas to receive the certification. Experience waivers of up to two years may be available subject to ISACA's requirements. Candidates can take the examination before completing the experience requirement, but must meet the certification requirements before receiving the credential.",
        ),
        (
            "Can I take the CISM exam without five years of experience?",
            "Yes. The CISM examination is open to candidates who are interested in information security management. However, the five-year experience requirement must be met, including applicable waivers, before the candidate can receive the certification.",
        ),
        (
            "What are the four CISM examination domains?",
            "The four domains are Information Security Governance (18%), Information Security Risk Management (20%), Information Security Program (33%) and Incident Management (29%) under the examination outline effective 3 November 2026.",
        ),
        (
            "How many questions are in the CISM examination?",
            "The CISM examination contains 150 multiple-choice questions and has a time limit of four hours (240 minutes).",
        ),
        (
            "What is the passing score for CISM?",
            "The minimum passing score is 450 on ISACA's scaled scoring range of 200–800. It should not be interpreted as a percentage of correct answers.",
        ),
        (
            "How much does the CISM examination cost?",
            "ISACA's published examination registration fees are US$575 for members and US$760 for non-members. A separate US$50 certification application processing fee applies after passing, subject to the certification application process.",
        ),
        (
            "Is the CISM examination fee included in Nexperts Academy training?",
            "The current Nexperts Academy CISM training package does not include the ISACA examination voucher. Candidates must arrange examination registration separately.",
        ),
        (
            "How long does CISM training take?",
            "The Nexperts Academy CISM programme is scheduled for five days, covering 40 hours of instructor-led training.",
        ),
        (
            "Does CISM certification expire?",
            "CISM certification is maintained through ISACA's Continuing Professional Education policy. Holders must report at least 20 CPE hours annually and 120 CPE hours during each three-year reporting period, in addition to paying the annual maintenance fee.",
        ),
        (
            "What is the difference between CISM and CISSP?",
            "CISM focuses on information security governance, risk management, security programmes and incident management. CISSP covers a broader range of information security domains, including architecture, engineering, implementation and operations.",
        ),
        (
            "Is CISM suitable for CISO aspirants?",
            "Yes. CISM covers governance, information security strategy, enterprise risk, programme management and incident management, which are relevant to senior information security leadership responsibilities. The certification alone does not guarantee a CISO position.",
        ),
        (
            "What is the difference between CISM and CISA?",
            "CISM focuses on information security management and programme leadership. CISA focuses on information systems auditing, control assessment and assurance. Professionals may pursue both certifications depending on their responsibilities and career goals.",
        ),
        (
            "What changed in the CISM examination in November 2026?",
            "The updated examination became available on 3 November 2026. The four domains remain, but the weightings changed to 18%, 20%, 33% and 29%. The updated examination also places additional emphasis on enterprise architecture and information security architecture.",
        ),
    ],
    faq_head=("CISM", "FAQs."),
))
