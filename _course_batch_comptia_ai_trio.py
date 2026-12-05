# -*- coding: utf-8 -*-
"""CompTIA AI Essentials, AI for Sales Essentials, and AI Fundamentals."""
HERO_IMG = "../image/people-taking-part-high-protocol-event.jpg"


def _base(
    *,
    slug,
    seo_title,
    seo_description,
    seo_keywords,
    title,
    title_html,
    watermark,
    subtitle,
    badges,
    hero_meta,
    quick_wins,
    overview_eyebrow,
    overview_head,
    overview_p1,
    overview_p2,
    overview_quote,
    overview_p3,
    who_for,
    prereqs,
    prereqs_note,
    curriculum_head,
    curriculum_intro,
    modules,
    labs,
    labs_intro,
    exam_rows,
    next_steps_intro,
    next_steps,
    path_name,
    path_chips,
    salary_html,
    sidebar_meta,
    faqs,
    faq_head,
    duration_label,
    level_label,
):
    return dict(
        slug=slug,
        seo_title=seo_title,
        seo_description=seo_description,
        seo_keywords=seo_keywords,
        canonical_path=f"/courses/{slug}",
        title=title,
        title_html=title_html,
        hidden_course_title=f"{title} Training Malaysia",
        vendor_short="CompTIA",
        watermark=watermark,
        crumb_vendor="CompTIA",
        subtitle=subtitle,
        badges=badges,
        hero_meta=hero_meta,
        hero_img=HERO_IMG,
        quick_wins=quick_wins,
        overview_eyebrow=overview_eyebrow,
        overview_head=overview_head,
        overview_p1=overview_p1,
        overview_p2=overview_p2,
        overview_quote=overview_quote,
        overview_p3=overview_p3,
        who_for=who_for,
        prereqs=prereqs,
        prereqs_note=prereqs_note,
        curriculum_eyebrow="Course Curriculum",
        curriculum_head=curriculum_head,
        curriculum_intro=curriculum_intro,
        modules=modules,
        labs_eyebrow="Hands-On Labs",
        labs_head=("Build practical skills", "through guided scenarios."),
        labs_intro=labs_intro,
        labs=labs,
        labs_footer="+ Confirm tool access and assessment package details with enrolment. Exercises use authorised environments and non-sensitive data only.",
        exam_tab_label="Assessment Info",
        exam_eyebrow="Competency Assessment",
        exam_head=("Course-level assessment.", "Not a standalone IT exam."),
        exam_intro="Assessment emphasises practical application, accuracy, responsible use and human review. Official CompCert eligibility and access must be confirmed with the licensed package.",
        exam_main=dict(name="Assessment summary", rows=exam_rows),
        exam_optional=None,
        mock_title="Assessment preparation",
        mock_programme=[
            ("01", "Diagnostic assessment", "Identify knowledge gaps and establish learning goals."),
            ("02", "Guided practice", "Review the curriculum through applied scenarios and feedback."),
            ("03", "Final readiness", "Complete a practice task or assessment and review areas for improvement."),
        ],
        pass_tab_label="Assessment Preparation",
        pass_rate=0,
        pass_head_html="Practical competency<br><em>with instructor guidance.</em>",
        pass_intro="We do not publish unverified pass rates for this workshop. Outcomes depend on attendance, lab completion and the licensed CompTIA assessment package.",
        pass_pills=["Instructor-led", "Lab-driven", "CompTIA", "HRD enquire"],
        pass_compare=[
            ("Generic AI demos", "Little focus on verification, responsible use or workplace application."),
            ("Nexperts workshop", "Guided scenarios, human review habits and competency assessment preparation."),
        ],
        next_eyebrow="Your learning journey",
        next_head=("Build AI skills", "step by step."),
        next_steps_intro=next_steps_intro,
        next_steps=next_steps,
        path_name=path_name,
        path_chips=path_chips,
        salary_html=salary_html,
        reviews_eyebrow="Learner feedback",
        reviews_head=("Reviews", "coming soon."),
        reviews_summary=("—", 0, 0, 0, 0),
        reviews=[
            ("★★★★★", "Verified course-specific testimonials will appear here after the first cohorts.", "rav-b", "NX", "Nexperts", "Academy", "✓ Pending"),
        ],
        price="Contact us for pricing",
        price_orig="",
        price_save="",
        price_note="Confirm SST, courseware, CompCert access and corporate pricing",
        sidebar_meta=sidebar_meta,
        whats_included=[
            "Instructor-led training",
            "Guided exercises",
            "Relevant case studies",
            "Assessment preparation",
        ],
        verify_items=[
            "Confirm official CompTIA courseware and CompCert access with enrolment",
            "Course-level competency assessment — not a standalone professional certification exam",
            "Vendor learning offering from CompTIA",
        ],
        guarantee_text="Attend the workshop and complete guided activities — we support your competency assessment plan.",
        faqs=faqs,
        faq_head=faq_head,
    )


AI_ESSENTIALS = _base(
    slug="comptia-ai-essentials",
    seo_title="CompTIA AI Essentials Training Malaysia",
    seo_description="CompTIA AI Essentials training in Malaysia. Use AI confidently in everyday work without needing programming experience. Enquire for course dates and corporate training.",
    seo_keywords="CompTIA AI Essentials Training Malaysia, CompTIA AI Essentials course Kuala Lumpur, CompTIA AI Essentials corporate training, Practical generative AI for every employee course Malaysia, Nexperts Academy",
    title="CompTIA AI Essentials",
    title_html="CompTIA AI Essentials<br><em>Practical Generative AI for Every Employee</em>",
    watermark="AI Ess",
    subtitle="Use AI confidently in everyday work without needing programming experience. Learn to draft, summarise, brainstorm, analyse information and improve routine tasks while checking accuracy and protecting sensitive business data.",
    badges=[
        ("cb-vendor", "CompTIA"),
        ("cb-level", "Beginner"),
        ("cb-new", "Workplace AI"),
        ("cb-hot", "1-Day Workshop"),
    ],
    hero_meta=[
        ("⏱", "Duration", "1 day / 8 hours", None),
        ("💻", "Format", "Instructor-led + practical exercises", None),
        ("🌐", "Delivery", "Classroom · Virtual · Corporate Onsite", None),
        ("📅", "Next intake", "Contact us", None),
    ],
    quick_wins=[
        ("01", "AI in everyday work", "Identify three suitable AI-assisted tasks and one unsuitable task."),
        ("02", "Prompting for useful outputs", "Improve a vague prompt into a structured workplace request."),
        ("03", "Writing and communication", "Create and revise a professional email from a fictional brief."),
        ("04", "Research and information handling", "Review an AI summary against a supplied source document."),
    ],
    overview_eyebrow="CompTIA AI Essentials Training Malaysia",
    overview_head=("Practical generative AI", "for every employee."),
    overview_p1="Employees are experimenting with AI independently, often without consistent prompting techniques, verification habits or data-handling rules. A shared foundation helps organisations improve productivity while reducing avoidable risks.",
    overview_p2="At Nexperts Academy, the training connects concepts with practical workplace scenarios. Participants work through guided examples, discuss trade-offs and develop reusable methods for applying the skills in their own organisations.",
    overview_quote="A CompTIA learning offering focused on practical generative AI for every employee. It develops applied skills rather than preparing learners for a standalone professional IT certification examination.",
    overview_p3="Course fee: contact us for pricing. Confirm official courseware, CompCert eligibility, applicable SST and group pricing with our consultants. HRD Corp claim assistance is subject to employer eligibility and programme approval.",
    who_for=[
        ("👥", "All employees", "Build shared AI habits for drafting, summarising and routine workplace tasks."),
        ("📋", "Administrative professionals", "Speed up agendas, correspondence and document organisation with human review."),
        ("🧑‍💼", "HR teams", "Draft communications and job descriptions using approved, non-sensitive information."),
        ("📊", "Finance and operations teams", "Summarise reports, draft procedures and clarify routine explanations."),
        ("🧭", "Managers", "Compare options and prepare briefing notes with verification checks."),
        ("🏢", "Business owners", "Introduce responsible AI use without requiring programming skills."),
    ],
    prereqs=[
        "No coding or prior AI experience required",
        "Basic computer and internet skills are helpful",
    ],
    prereqs_note="Contact Nexperts Academy for pre-training guidance and suitable foundational learning.",
    curriculum_head=("Six practical modules.", "Workshop-ready."),
    curriculum_intro="Proposed instructor-led curriculum. Module titles and labs are Nexperts Academy draft content, not verbatim official CompTIA courseware.",
    modules=[
        ("01", "AI in everyday work", [
            "AI versus traditional software; generative AI",
            "Common workplace applications and limitations",
            "Approved tools",
            "Lab: Identify three suitable AI-assisted tasks and one unsuitable task",
        ]),
        ("02", "Prompting for useful outputs", [
            "Context, task, audience and constraints",
            "Examples, iteration and output formats",
            "Lab: Improve a vague prompt into a structured workplace request",
        ]),
        ("03", "Writing and communication", [
            "Email drafts, meeting summaries and reports",
            "Tone adaptation, translations and clarity checks",
            "Lab: Create and revise a professional email from a fictional brief",
        ]),
        ("04", "Research and information handling", [
            "Summarising documents and comparing options",
            "Extracting key points, verifying sources and spotting hallucinations",
            "Lab: Review an AI summary against a supplied source document",
        ]),
        ("05", "Responsible AI and data protection", [
            "Confidentiality, personal data and approved tools",
            "Copyright, bias and human oversight",
            "Lab: Identify unsafe information in sample prompts and rewrite them safely",
        ]),
        ("06", "Workplace productivity and assessment", [
            "Task selection and reusable prompt libraries",
            "Review checklists and measurable productivity",
            "Competency practice",
            "Lab: Complete a simulated office workflow and evaluate quality",
        ]),
    ],
    labs_intro="Practical exercises use realistic, controlled scenarios. Proposed tools include approved generative AI tools such as ChatGPT, Microsoft Copilot or Gemini, subject to access and policy.",
    labs=[
        ("01", "AI in everyday work", "Identify three suitable AI-assisted tasks and one unsuitable task.", "lt-recon", "Workplace AI"),
        ("02", "Prompting for useful outputs", "Improve a vague prompt into a structured workplace request.", "lt-defend", "Prompting"),
        ("03", "Writing and communication", "Create and revise a professional email from a fictional brief.", "lt-attack", "Communication"),
        ("04", "Research and information handling", "Review an AI summary against a supplied source document.", "lt-recon", "Research"),
        ("05", "Responsible AI and data protection", "Identify unsafe information in sample prompts and rewrite them safely.", "lt-defend", "Responsible AI"),
        ("06", "Workplace productivity and assessment", "Complete a simulated office workflow and evaluate quality.", "lt-attack", "Capstone"),
    ],
    exam_rows=[
        ("Credential", "CompTIA AI Essentials"),
        ("Exam code", "Not applicable"),
        ("Format", "Course-level, problem-based competency assessment"),
        ("Experience", "No coding or prior AI experience required"),
        ("Voucher / access", "Confirm package with training consultant"),
        ("Passing", '<span class="pass-highlight">Competency assessment / CompCert (confirm package)</span>'),
    ],
    next_steps_intro="Recommended progression: AI Essentials → AI Prompting Essentials → role-specific AI training → AI workflow automation. Progression depends on existing skills and career objectives.",
    next_steps=[
        ("You are here", "AI Essentials", "Practical generative AI for everyday workplace tasks.", "Currently viewing →"),
        ("Also explore", "AI for Marketing / Sales Essentials", "Role-specific AI workshops.", "Browse →"),
        ("Also explore", "AI Workflow Automation", "No-code automation for teams.", "View →"),
    ],
    path_name="workplace AI",
    path_chips=[("AI Essentials", "you"), ("Role-specific Essentials", "next"), ("AI automation", "next")],
    salary_html="The course complements existing skills and experience. It does not guarantee employment or promotion.",
    sidebar_meta=[
        ("Duration", "1 day / 8 hours"),
        ("Next intake", "Enquire for dates"),
        ("Format", "Classroom · Virtual · Corporate Onsite"),
        ("Level", "Beginner"),
        ("Language", "English"),
        ("Provider", "CompTIA"),
        ("Assessment", '<span class="smeta-badge">Competency / CompCert</span>'),
    ],
    faqs=[
        ("What is CompTIA AI Essentials?", "Use AI confidently in everyday work without needing programming experience. Learn to draft, summarise, brainstorm, analyse information and improve routine tasks while checking accuracy and protecting sensitive business data."),
        ("Who should attend?", "All employees, administrative professionals, HR teams, finance and operations teams, managers and business owners."),
        ("What are the prerequisites?", "No coding or prior AI experience required. Basic computer and internet skills are helpful."),
        ("What is the training duration?", "1 day / 8 hours (proposed instructor-led workshop)."),
        ("What does the assessment involve?", "Course-level, problem-based competency assessment; no standalone professional certification exam. Official CompCert eligibility and access must be confirmed with the licensed package."),
        ("Are practical exercises included?", "Yes. Guided exercises use approved generative AI tools such as ChatGPT, Microsoft Copilot or Gemini, subject to access and policy."),
        ("Is online training available?", "Contact our consultants to confirm virtual and classroom availability."),
        ("Is HRD Corp claimable?", "Claim assistance is subject to employer and programme eligibility and approval."),
        ("What is the course fee?", "Contact us for pricing. Confirm SST and package inclusions before booking."),
        ("Can my company arrange private training?", "Contact our training team to discuss group delivery and requirements."),
        ("Do I need programming skills?", "No. The workshop focuses on practical everyday tasks."),
        ("Can we use company information?", "Only information permitted by your organisation and approved tool configuration; exercises use synthetic or non-sensitive data."),
        ("Is this the same as AI Fundamentals?", "No. Essentials is a shorter workplace-focused offering; Fundamentals is a longer education-oriented course."),
        ("Will this teach automation?", "It introduces reusable AI-assisted tasks, not production integration or autonomous agent engineering."),
    ],
    faq_head=("CompTIA AI Essentials", "FAQs."),
    duration_label="1 day / 8 hours",
    level_label="Beginner",
)


AI_SALES = _base(
    slug="comptia-ai-for-sales-essentials",
    seo_title="CompTIA AI for Sales Essentials Training Malaysia",
    seo_description="CompTIA AI for Sales Essentials training in Malaysia. Use generative AI throughout the sales cycle to research accounts, prepare relevant outreach, plan discovery conversations, draft proposals and review pipeline information. Enquire for course dates and corporate training.",
    seo_keywords="CompTIA AI for Sales Essentials Training Malaysia, CompTIA AI for Sales Essentials course Kuala Lumpur, CompTIA AI for Sales Essentials corporate training, AI-assisted selling prospect research customer engagement course Malaysia, Nexperts Academy",
    title="CompTIA AI for Sales Essentials",
    title_html="CompTIA AI for Sales Essentials<br><em>AI-Assisted Selling and Customer Engagement</em>",
    watermark="AI Sale",
    subtitle="Use generative AI throughout the sales cycle to research accounts, prepare relevant outreach, plan discovery conversations, draft proposals and review pipeline information. Keep sales professionals in control of customer relationships and final decisions.",
    badges=[
        ("cb-vendor", "CompTIA"),
        ("cb-level", "Beginner"),
        ("cb-new", "Sales AI"),
        ("cb-hot", "1-Day Workshop"),
    ],
    hero_meta=[
        ("⏱", "Duration", "1 day / 8 hours", None),
        ("💻", "Format", "Instructor-led + practical exercises", None),
        ("🌐", "Delivery", "Classroom · Virtual · Corporate Onsite", None),
        ("📅", "Next intake", "Contact us", None),
    ],
    quick_wins=[
        ("01", "AI across the sales cycle", "Map routine sales activities to suitable AI-assisted tasks."),
        ("02", "Prospect and account research", "Build an account brief from supplied fictional company information."),
        ("03", "Personalised outreach and messaging", "Draft a tailored outreach sequence for a simulated prospect."),
        ("04", "Discovery and objection handling", "Prepare and practise a discovery conversation with a simulated buyer."),
    ],
    overview_eyebrow="CompTIA AI for Sales Essentials Training Malaysia",
    overview_head=("AI-assisted selling,", "prospect research and engagement."),
    overview_p1="Sales teams spend valuable time researching accounts, preparing repetitive communications and updating pipeline information. Generic AI-generated messages can make engagement worse unless teams use accurate context, thoughtful personalisation and human review.",
    overview_p2="At Nexperts Academy, the training connects concepts with practical workplace scenarios. Participants work through guided examples, discuss trade-offs and develop reusable methods for applying the skills in their own organisations.",
    overview_quote="A CompTIA learning offering focused on AI-assisted selling, prospect research and customer engagement. It develops applied skills rather than preparing learners for a standalone professional IT certification examination.",
    overview_p3="Course fee: contact us for pricing. Confirm official courseware, CompCert eligibility, applicable SST and group pricing with our consultants. HRD Corp claim assistance is subject to employer eligibility and programme approval.",
    who_for=[
        ("💼", "Sales executives", "Use AI to research accounts and prepare outreach with human approval."),
        ("📈", "Business development teams", "Accelerate prospect research and relevant personalisation."),
        ("🤝", "Account managers", "Prepare discovery questions, follow-ups and opportunity notes."),
        ("🧭", "Sales managers", "Coach teams on responsible AI-assisted selling workflows."),
        ("🧩", "Presales consultants", "Support discovery and proposal outlines with verified context."),
        ("🚀", "Entrepreneurs", "Improve sales preparation without live CRM automation promises."),
    ],
    prereqs=[
        "No coding required",
        "Familiarity with basic sales processes and CRM concepts is useful",
    ],
    prereqs_note="Contact Nexperts Academy for pre-training guidance and suitable foundational learning.",
    curriculum_head=("Six practical modules.", "Sales-ready scenarios."),
    curriculum_intro="Proposed instructor-led curriculum. Module titles and labs are Nexperts Academy draft content, not verbatim official CompTIA courseware.",
    modules=[
        ("01", "AI across the sales cycle", [
            "Sales stages, use-case selection and productivity metrics",
            "AI limitations and human approval",
            "Lab: Map routine sales activities to suitable AI-assisted tasks",
        ]),
        ("02", "Prospect and account research", [
            "Ideal customer profile and account context",
            "Public business research, verification and buyer needs",
            "Lab: Build an account brief from supplied fictional company information",
        ]),
        ("03", "Personalised outreach and messaging", [
            "Value propositions, email drafts and relevant personalisation",
            "Follow-ups, tone, consent and privacy",
            "Lab: Draft a tailored outreach sequence for a simulated prospect",
        ]),
        ("04", "Discovery and objection handling", [
            "Discovery questions and stakeholder mapping",
            "Meeting preparation, objections and role-play",
            "Lab: Prepare and practise a discovery conversation with a simulated buyer",
        ]),
        ("05", "Proposals and pipeline support", [
            "Proposal outlines and meeting action items",
            "CRM note drafts, opportunity risk and forecasting limitations",
            "Lab: Summarise a fictional sales meeting and prepare next actions",
        ]),
        ("06", "Responsible AI and sales capstone", [
            "Customer confidentiality, data accuracy and anti-spam considerations",
            "Human approval and performance review",
            "Lab: Produce a reviewed account plan and outreach package for a fictional opportunity",
        ]),
    ],
    labs_intro="Practical exercises use realistic, controlled scenarios. Proposed tools include approved generative AI tools, fictional CRM records and spreadsheet-based pipeline examples; no live CRM integration is promised.",
    labs=[
        ("01", "AI across the sales cycle", "Map routine sales activities to suitable AI-assisted tasks.", "lt-recon", "Sales AI"),
        ("02", "Prospect and account research", "Build an account brief from supplied fictional company information.", "lt-defend", "Research"),
        ("03", "Personalised outreach and messaging", "Draft a tailored outreach sequence for a simulated prospect.", "lt-attack", "Outreach"),
        ("04", "Discovery and objection handling", "Prepare and practise a discovery conversation with a simulated buyer.", "lt-recon", "Discovery"),
        ("05", "Proposals and pipeline support", "Summarise a fictional sales meeting and prepare next actions.", "lt-defend", "Pipeline"),
        ("06", "Responsible AI and sales capstone", "Produce a reviewed account plan and outreach package for a fictional opportunity.", "lt-attack", "Capstone"),
    ],
    exam_rows=[
        ("Credential", "CompTIA AI for Sales Essentials"),
        ("Exam code", "Not applicable"),
        ("Format", "Course-level, problem-based competency assessment"),
        ("Experience", "No coding required; basic sales/CRM familiarity useful"),
        ("Voucher / access", "Confirm package with training consultant"),
        ("Passing", '<span class="pass-highlight">Competency assessment / CompCert (confirm package)</span>'),
    ],
    next_steps_intro="Recommended progression: AI Essentials → AI for Sales Essentials → CRM productivity and AI workflow automation. Progression depends on existing skills and career objectives.",
    next_steps=[
        ("Before this", "AI Essentials", "Shared workplace AI foundations.", "View →"),
        ("You are here", "AI for Sales Essentials", "AI-assisted selling and customer engagement.", "Currently viewing →"),
        ("Also explore", "AI Workflow Automation", "No-code automation for teams.", "Browse →"),
    ],
    path_name="sales AI",
    path_chips=[("AI Essentials", "prev"), ("AI for Sales", "you"), ("CRM / automation", "next")],
    salary_html="The course complements existing skills and experience. It does not guarantee employment or promotion.",
    sidebar_meta=[
        ("Duration", "1 day / 8 hours"),
        ("Next intake", "Enquire for dates"),
        ("Format", "Classroom · Virtual · Corporate Onsite"),
        ("Level", "Beginner"),
        ("Language", "English"),
        ("Provider", "CompTIA"),
        ("Assessment", '<span class="smeta-badge">Competency / CompCert</span>'),
    ],
    faqs=[
        ("What is CompTIA AI for Sales Essentials?", "Use generative AI throughout the sales cycle to research accounts, prepare relevant outreach, plan discovery conversations, draft proposals and review pipeline information while keeping sales professionals in control of customer relationships and final decisions."),
        ("Who should attend?", "Sales executives, business development teams, account managers, sales managers, presales consultants and entrepreneurs."),
        ("What are the prerequisites?", "No coding required. Familiarity with basic sales processes and CRM concepts is useful."),
        ("What is the training duration?", "1 day / 8 hours (proposed instructor-led workshop)."),
        ("What does the assessment involve?", "Course-level, problem-based competency assessment; no standalone professional certification exam. Official CompCert eligibility and access must be confirmed with the licensed package."),
        ("Are practical exercises included?", "Yes. Guided exercises use approved generative AI tools, fictional CRM records and spreadsheet-based pipeline examples; no live CRM integration is promised."),
        ("Is online training available?", "Contact our consultants to confirm virtual and classroom availability."),
        ("Is HRD Corp claimable?", "Claim assistance is subject to employer and programme eligibility and approval."),
        ("What is the course fee?", "Contact us for pricing. Confirm SST and package inclusions before booking."),
        ("Can my company arrange private training?", "Contact our training team to discuss group delivery and requirements."),
        ("Can AI generate leads automatically?", "AI can assist with research and prioritisation, but this workshop does not promise automated lead acquisition or verified contact databases."),
        ("Does this integrate with Zoho or Salesforce?", "Exercises use CRM-style records; live integrations require separate configuration and authorisation."),
        ("Can AI write cold emails?", "Yes, as drafts for human review, subject to applicable privacy and marketing rules."),
        ("Will AI replace salespeople?", "The focus is assisting research and preparation; relationship building, negotiation and accountability remain human responsibilities."),
    ],
    faq_head=("CompTIA AI for Sales Essentials", "FAQs."),
    duration_label="1 day / 8 hours",
    level_label="Beginner",
)


AI_FUNDAMENTALS = _base(
    slug="comptia-ai-fundamentals",
    seo_title="CompTIA AI Fundamentals Training Malaysia",
    seo_description="CompTIA AI Fundamentals training in Malaysia. Build a structured understanding of artificial intelligence and develop practical skills for using AI safely, effectively and responsibly. Enquire for course dates and corporate training.",
    seo_keywords="CompTIA AI Fundamentals Training Malaysia, CompTIA AI Fundamentals course Kuala Lumpur, CompTIA AI Fundamentals corporate training, Foundational AI literacy and responsible practical application course Malaysia, Nexperts Academy",
    title="CompTIA AI Fundamentals",
    title_html="CompTIA AI Fundamentals<br><em>Foundational AI Literacy and Responsible Practice</em>",
    watermark="AI Fund",
    subtitle="Build a structured understanding of artificial intelligence and develop practical skills for using AI safely, effectively and responsibly. Explore AI concepts, prompting, output evaluation, information literacy and real-world applications through progressively challenging tasks.",
    badges=[
        ("cb-vendor", "CompTIA"),
        ("cb-level", "Foundational"),
        ("cb-new", "AI Literacy"),
        ("cb-hot", "50–56 Hours"),
    ],
    hero_meta=[
        ("⏱", "Duration", "Approx. 50–56 learning hours", None),
        ("💻", "Format", "Instructor-led + practical exercises", None),
        ("🌐", "Delivery", "Classroom · Virtual · Corporate Onsite", None),
        ("📅", "Next intake", "Contact us", None),
    ],
    quick_wins=[
        ("01", "Introduction to AI and its evolution", "Classify familiar technologies by AI application and discuss their limits."),
        ("02", "Data and how AI learns", "Explore a simple labelled dataset and discuss how examples affect predictions."),
        ("03", "Generative AI and language models", "Compare generated explanations against a trusted reference."),
        ("04", "Effective prompting", "Build a prompt portfolio for research, writing and problem solving."),
    ],
    overview_eyebrow="CompTIA AI Fundamentals Training Malaysia",
    overview_head=("Foundational AI literacy", "and responsible application."),
    overview_p1="Students and non-technical professionals increasingly encounter AI in education and work, yet many lack a structured understanding of model limitations, verification, privacy and ethical use. Foundational AI literacy helps them make informed decisions rather than rely blindly on generated outputs.",
    overview_p2="At Nexperts Academy, the training connects concepts with practical workplace scenarios. Participants work through guided examples, discuss trade-offs and develop reusable methods for applying the skills in their own organisations.",
    overview_quote="A CompTIA learning offering focused on foundational AI literacy and responsible practical application. It develops applied skills rather than preparing learners for a standalone professional IT certification examination.",
    overview_p3="Course fee: contact us for pricing. Confirm official courseware, CompCert eligibility, institutional licensing, applicable SST and group pricing with our consultants. HRD Corp claim assistance is subject to employer eligibility and programme approval.",
    who_for=[
        ("🎓", "Students in secondary or higher education", "Build AI literacy, verification habits and responsible academic use."),
        ("📚", "Educators", "Support learning while evaluating AI outputs critically."),
        ("🌱", "Career starters", "Develop baseline AI skills for workplace readiness."),
        ("🧑‍💼", "Non-technical professionals", "Use AI safely for drafting, planning and information handling."),
        ("🛠", "Workforce development participants", "Build AI literacy for career transitions."),
        ("🧑‍🏫", "Training and learning teams", "Introduce structured AI foundations across learner groups."),
    ],
    prereqs=[
        "No prior AI or coding experience required",
        "Basic digital literacy is recommended",
        "Confirm institutional access and learner eligibility",
    ],
    prereqs_note="Contact Nexperts Academy for pre-training guidance and suitable foundational learning.",
    curriculum_head=("Eight practical modules.", "Progressive competency."),
    curriculum_intro="Proposed instructor-led curriculum. Module titles and labs are Nexperts Academy draft content, not verbatim official CompTIA courseware.",
    modules=[
        ("01", "Introduction to AI and its evolution", [
            "AI terminology and everyday examples",
            "Rule-based systems, machine learning and generative AI",
            "Capabilities and limitations",
            "Lab: Classify familiar technologies by AI application and discuss their limits",
        ]),
        ("02", "Data and how AI learns", [
            "Training data, patterns, supervised and unsupervised learning concepts",
            "Model training, inference and data quality",
            "Lab: Explore a simple labelled dataset and discuss how examples affect predictions",
        ]),
        ("03", "Generative AI and language models", [
            "Text generation and multimodal AI",
            "Tokens, context, hallucinations and model limitations",
            "Lab: Compare generated explanations against a trusted reference",
        ]),
        ("04", "Effective prompting", [
            "Context, goal, constraints and examples",
            "Structured outputs and iterative refinement",
            "Lab: Build a prompt portfolio for research, writing and problem solving",
        ]),
        ("05", "Information literacy and output evaluation", [
            "Source verification, evidence and fact checking",
            "Bias detection, uncertainty and reasoning limitations",
            "Lab: Audit an AI-generated response using supplied sources and a rubric",
        ]),
        ("06", "Responsible AI and academic integrity", [
            "Privacy, security, consent and intellectual property",
            "Fairness, disclosure and acceptable-use rules",
            "Lab: Evaluate scenarios involving academic and workplace AI use",
        ]),
        ("07", "Applied AI in education and work", [
            "Learning support, brainstorming, communication and planning",
            "Data interpretation, task selection and human oversight",
            "Lab: Complete a multi-step project using AI with documented human review",
        ]),
        ("08", "Capstone and competency readiness", [
            "Project planning, evaluation criteria and reflection",
            "Evidence portfolio and competency assessment preparation",
            "Lab: Present a practical AI project with prompts, checks, results and limitations",
        ]),
    ],
    labs_intro="Practical exercises use realistic, controlled scenarios. Proposed tools include approved generative AI tools, supplied datasets, source documents and evaluation rubrics; coding is not a prerequisite.",
    labs=[
        ("01", "Introduction to AI and its evolution", "Classify familiar technologies by AI application and discuss their limits.", "lt-recon", "Concepts"),
        ("02", "Data and how AI learns", "Explore a simple labelled dataset and discuss how examples affect predictions.", "lt-defend", "Data"),
        ("03", "Generative AI and language models", "Compare generated explanations against a trusted reference.", "lt-attack", "GenAI"),
        ("04", "Effective prompting", "Build a prompt portfolio for research, writing and problem solving.", "lt-recon", "Prompting"),
        ("05", "Information literacy and output evaluation", "Audit an AI-generated response using supplied sources and a rubric.", "lt-defend", "Evaluation"),
        ("06", "Responsible AI and academic integrity", "Evaluate scenarios involving academic and workplace AI use.", "lt-attack", "Responsible AI"),
        ("07", "Applied AI in education and work", "Complete a multi-step project using AI with documented human review.", "lt-recon", "Applied AI"),
        ("08", "Capstone and competency readiness", "Present a practical AI project with prompts, checks, results and limitations.", "lt-defend", "Capstone"),
    ],
    exam_rows=[
        ("Credential", "CompTIA AI Fundamentals"),
        ("Exam code", "Not applicable"),
        ("Format", "CompCert competency assessment opportunity (confirm licensing)"),
        ("Experience", "No prior AI or coding experience; basic digital literacy recommended"),
        ("Voucher / access", "Confirm package with training consultant"),
        ("Passing", '<span class="pass-highlight">Competency assessment / CompCert (confirm package)</span>'),
    ],
    next_steps_intro="Recommended progression: AI Fundamentals → AI Prompting or role-specific AI Essentials → technical AI / data learning where appropriate. Progression depends on existing skills and career objectives.",
    next_steps=[
        ("You are here", "AI Fundamentals", "Foundational AI literacy and responsible practice.", "Currently viewing →"),
        ("Also explore", "AI Essentials", "Shorter workplace AI workshop.", "View →"),
        ("Also explore", "Role-specific AI Essentials", "Marketing, sales and other applied tracks.", "Browse →"),
    ],
    path_name="AI literacy",
    path_chips=[("AI Fundamentals", "you"), ("AI Essentials", "next"), ("Role-specific AI", "next")],
    salary_html="The course complements existing skills and experience. It does not guarantee employment or promotion.",
    sidebar_meta=[
        ("Duration", "Approx. 50–56 learning hours"),
        ("Next intake", "Enquire for dates"),
        ("Format", "Classroom · Virtual · Corporate Onsite"),
        ("Level", "Foundational"),
        ("Language", "English"),
        ("Provider", "CompTIA"),
        ("Assessment", '<span class="smeta-badge">Competency / CompCert</span>'),
    ],
    faqs=[
        ("What is CompTIA AI Fundamentals?", "Build a structured understanding of artificial intelligence and develop practical skills for using AI safely, effectively and responsibly. Explore AI concepts, prompting, output evaluation, information literacy and real-world applications through progressively challenging tasks."),
        ("Who should attend?", "Students in secondary or higher education, educators, career starters, non-technical professionals, workforce development participants, and training and learning teams."),
        ("What are the prerequisites?", "No prior AI or coding experience required. Basic digital literacy is recommended. Confirm institutional access and learner eligibility."),
        ("What is the training duration?", "Approximately 50–56 learning hours (provider-described education programme; delivery schedule to confirm)."),
        ("What does the assessment involve?", "The education programme offers an opportunity to demonstrate competency through a CompCert assessment. Confirm institutional licensing, assessment conditions and credential availability before publication."),
        ("Are practical exercises included?", "Yes. Guided exercises use approved generative AI tools, supplied datasets, source documents and evaluation rubrics; coding is not a prerequisite."),
        ("Is online training available?", "Contact our consultants to confirm virtual and classroom availability."),
        ("Is HRD Corp claimable?", "Claim assistance is subject to employer and programme eligibility and approval."),
        ("What is the course fee?", "Contact us for pricing. Confirm SST and package inclusions before booking."),
        ("Can my company arrange private training?", "Contact our training team to discuss group delivery and requirements."),
        ("Is AI Fundamentals a professional certification?", "No standalone professional certification exam is identified in the referenced education offering. A CompCert competency credential may be available."),
        ("How is it different from AI Essentials?", "AI Fundamentals is a longer education-oriented course, whereas Essentials is a short workplace skills offering."),
        ("Can companies enrol employees?", "Ask about licensing and delivery eligibility; the referenced programme is designed for education institutions."),
        ("Does it teach AI model development?", "It introduces how models learn conceptually; it is not a machine learning engineering bootcamp."),
    ],
    faq_head=("CompTIA AI Fundamentals", "FAQs."),
    duration_label="Approx. 50–56 learning hours",
    level_label="Foundational",
)


def _apply_offer(course, *, price, price_note, next_intake, duration=None, overview_p3=None, faq_fee=None, faq_duration=None):
    course["price"] = price
    course["price_note"] = price_note
    # hero meta
    hm = []
    for icon, label, value, color in course["hero_meta"]:
        if label == "Next intake":
            value = next_intake
        if duration and label == "Duration":
            value = duration
        if label == "Format":
            value = "Live Instructor-Led"
        hm.append((icon, label, value, color))
    course["hero_meta"] = hm
    # sidebar
    sm = []
    for label, value in course["sidebar_meta"]:
        if label == "Next intake":
            value = next_intake
        if duration and label == "Duration":
            value = duration
        sm.append((label, value))
    course["sidebar_meta"] = sm
    if overview_p3:
        course["overview_p3"] = overview_p3
    faqs = []
    for q, a in course["faqs"]:
        if faq_fee and q in ("What is the course fee?",):
            a = faq_fee
        if faq_duration and q in ("What is the training duration?",):
            a = faq_duration
        faqs.append((q, a))
    course["faqs"] = faqs
    return course


_apply_offer(
    AI_ESSENTIALS,
    price="RM 899",
    price_note="Excl. 8% SST · Training only · USA USD 299 · UAE AED 1,095 · UK GBP 249",
    next_intake="12 Jan 2027 (tentative)",
    overview_p3="Malaysia course fee: RM 899 per participant (excluding 8% SST). Training only. Regional training fees: USA USD 299 · UAE AED 1,095 · UK GBP 249. Tentative intakes: 12 Jan · 16 Feb · 16 Mar 2027. Live instructor-led, 9:00 AM–5:00 PM local time. Dates are tentative and subject to confirmation. Corporate and private group training available on request.",
    faq_fee="RM 899 per participant in Malaysia (excluding 8% SST), for training only. Regional fees: USA USD 299 · UAE AED 1,095 · UK GBP 249.",
    faq_duration="1 day / 8 hours. Live instructor-led training, 9:00 AM–5:00 PM local time.",
)
_apply_offer(
    AI_SALES,
    price="RM 1,200",
    price_note="Excl. 8% SST · Training only · USA USD 399 · UAE AED 1,495 · UK GBP 329",
    next_intake="13 Jan 2027 (tentative)",
    overview_p3="Malaysia course fee: RM 1,200 per participant (excluding 8% SST). Training only. Regional training fees: USA USD 399 · UAE AED 1,495 · UK GBP 329. Tentative intakes: 13 Jan · 17 Feb · 17 Mar 2027. Live instructor-led, 9:00 AM–5:00 PM local time. Dates are tentative and subject to confirmation. Corporate and private group training available on request.",
    faq_fee="RM 1,200 per participant in Malaysia (excluding 8% SST), for training only. Regional fees: USA USD 399 · UAE AED 1,495 · UK GBP 329.",
    faq_duration="1 day / 8 hours. Live instructor-led training, 9:00 AM–5:00 PM local time.",
)
_apply_offer(
    AI_FUNDAMENTALS,
    price="RM 3,500",
    price_note="Excl. 8% SST · Training only · USA USD 1,095 · UAE AED 3,995 · UK GBP 899",
    next_intake="18–26 Jan 2027 (tentative)",
    duration="7 days / 56 hours",
    overview_p3="Malaysia course fee: RM 3,500 per participant (excluding 8% SST). Training only. Regional training fees: USA USD 1,095 · UAE AED 3,995 · UK GBP 899. Tentative intakes: 18–26 Jan · 15–23 Feb · 15–23 Mar 2027. Live instructor-led, Mon–Fri, 9:00 AM–5:00 PM local time. Duration: 7 days / 56 hours. Dates are tentative and subject to confirmation. Corporate and private group training available on request.",
    faq_fee="RM 3,500 per participant in Malaysia (excluding 8% SST), for training only. Regional fees: USA USD 1,095 · UAE AED 3,995 · UK GBP 899.",
    faq_duration="7 days / 56 hours. Live instructor-led training, typically Monday to Friday, 9:00 AM–5:00 PM local time.",
)
AI_FUNDAMENTALS["badges"] = [
    ("cb-vendor", "CompTIA"),
    ("cb-level", "Foundational"),
    ("cb-new", "AI Literacy"),
    ("cb-hot", "7 Days / 56 Hours"),
]

BATCH = [AI_ESSENTIALS, AI_SALES, AI_FUNDAMENTALS]
