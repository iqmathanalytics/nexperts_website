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
    seo_title="CompTIA AI Essentials Training Malaysia | Nexperts Academy",
    seo_description="Learn practical AI and generative AI skills in one day with CompTIA AI Essentials training in Malaysia. Join our beginner-friendly, instructor-led workshop.",
    seo_keywords="CompTIA AI Essentials Training Malaysia, CompTIA AI Essentials course, CompTIA AI Essentials corporate training, generative AI workplace training Malaysia, Nexperts Academy",
    title="CompTIA AI Essentials",
    title_html="CompTIA AI Essentials Training in Malaysia<br><em>Practical Generative AI Skills for the Modern Workplace</em>",
    watermark="AI Ess",
    subtitle="Build confidence in using artificial intelligence tools to improve everyday workplace productivity. Learn practical AI, generative AI, prompting techniques and responsible AI practices in a beginner-friendly, instructor-led workshop.",
    badges=[
        ("cb-vendor", "CompTIA"),
        ("cb-level", "Beginner / Essentials"),
        ("cb-new", "Workplace AI"),
        ("cb-hot", "1 Day / 8 Hours"),
    ],
    hero_meta=[
        ("⏱", "Duration", "1 Day / 8 Hours", None),
        ("💻", "Format", "Live Instructor-Led Training", None),
        ("🌐", "Delivery", "Classroom · Virtual · Hybrid", None),
        ("📅", "Next intake", "12 January 2027 (Tentative)", None),
    ],
    quick_wins=[
        ("01", "Understand artificial intelligence", "Explore what AI is, how it works and how it is used across modern workplaces."),
        ("02", "Explore generative AI tools", "Use generative AI for writing, research, summarising and everyday productivity."),
        ("03", "Develop prompting skills", "Write clear, structured prompts with context, tasks and output requirements."),
        ("04", "Apply responsible AI", "Review accuracy, bias, privacy and human oversight when using AI at work."),
    ],
    overview_eyebrow="CompTIA AI Essentials Training Malaysia",
    overview_head=("Practical generative AI skills", "for the modern workplace."),
    overview_p1="Build confidence in using artificial intelligence (AI) tools to improve everyday workplace productivity. The CompTIA AI Essentials course introduces you to artificial intelligence, generative AI, effective prompting techniques and responsible AI practices.",
    overview_p2="Designed for beginners and professionals across different industries, this one-day instructor-led training helps you understand how AI works, identify practical business applications and use AI tools more effectively.",
    overview_quote="Learn how to draft professional emails, summarise documents, brainstorm ideas, research information and improve routine tasks while understanding AI limitations, data privacy and responsible usage.",
    overview_p3="Course details: Duration 1 Day / 8 Hours. Training format: live instructor-led. Delivery: classroom, virtual and hybrid. Skill level: beginner / essentials. Provider: CompTIA. Language: English. Location: Malaysia and online. Next intake: 12 January 2027 (tentative). Course fee: RM 899 per participant (excluding 8% SST).",
    who_for=[
        ("👥", "All employees", "Develop foundational AI knowledge and understand how generative AI can support everyday workplace responsibilities."),
        ("📋", "Administrative professionals", "Explore how AI can assist with email drafting, document summarisation, meeting notes and routine administrative tasks."),
        ("🧑‍💼", "HR professionals", "Understand how AI can support recruitment communications, job descriptions, employee documentation and workplace administration."),
        ("📊", "Finance and operations teams", "Explore AI applications for summarising reports, organising information and preparing routine business documentation."),
        ("🧭", "Managers and team leaders", "Develop an understanding of AI capabilities, limitations and responsible AI adoption within teams."),
        ("🏢", "Business owners and entrepreneurs", "Explore how AI tools can support business productivity, communication and everyday decision-making."),
    ],
    prereqs=[
        "Basic computer knowledge",
        "Familiarity with everyday digital applications",
        "Access to a computer and internet connection",
        "No programming or previous AI, machine learning or generative AI experience is required",
    ],
    prereqs_note="This beginner-friendly course has no formal AI or programming prerequisites.",
    curriculum_head=("Five core learning areas.", "Practical workplace AI."),
    curriculum_intro="The course covers five core learning areas designed to introduce artificial intelligence and its practical workplace applications.",
    modules=[
        ("01", "AI Unveiled", [
            "Introduction to artificial intelligence",
            "Understanding AI concepts and applications",
            "How AI is transforming industries",
            "Identifying opportunities for AI in everyday work",
        ]),
        ("02", "Generative AI Frontiers", [
            "Introduction to generative AI",
            "Understanding generative AI capabilities",
            "Exploring practical AI applications",
            "Identifying suitable AI tools for different tasks",
        ]),
        ("03", "Engineering Effective Prompts", [
            "Introduction to AI prompting",
            "Developing clear and structured prompts",
            "Improving AI-generated outputs",
            "Applying prompting techniques to workplace scenarios",
        ]),
        ("04", "Balancing Innovation and Privacy", [
            "Understanding responsible AI usage",
            "Identifying data privacy and security risks",
            "Recognising bias and inaccurate AI-generated information",
            "Understanding human oversight and AI limitations",
        ]),
        ("05", "Future Trends and Innovations in AI", [
            "Exploring emerging AI developments",
            "Understanding AI's impact on the workplace",
            "Identifying future AI applications",
            "Preparing for an AI-enabled working environment",
        ]),
    ],
    labs_intro="The training connects AI concepts with practical workplace scenarios. These activities help participants apply AI knowledge while reviewing the quality and accuracy of AI-generated outputs.",
    labs=[
        ("01", "AI in everyday work", "Identify suitable and unsuitable workplace tasks for AI assistance.", "lt-recon", "Workplace AI"),
        ("02", "Prompting exercise", "Transform a vague prompt into a structured workplace request.", "lt-defend", "Prompting"),
        ("03", "Writing and communication", "Create and improve a professional email using a fictional business scenario.", "lt-attack", "Communication"),
        ("04", "Research and information handling", "Compare an AI-generated summary against a supplied source document and identify inaccuracies.", "lt-recon", "Research"),
    ],
    exam_rows=[
        ("Credential", "CompTIA CompCert (Certificate of Competency)"),
        ("Pathway", "CompTIA Essentials learning series"),
        ("Professional exam", "Not a traditional CompTIA professional certification exam"),
        ("Experience", "No programming or previous AI experience required"),
        ("Assessment access", "Confirm competency assessment, CompCert access and credential eligibility before enrolment"),
        ("Focus", '<span class="pass-highlight">Foundational AI knowledge and practical workplace competencies</span>'),
    ],
    next_steps_intro="CompTIA AI Essentials introduces AI foundations, generative AI applications and responsible use. AI Prompting Essentials is a more focused pathway for communicating with AI tools. Progression depends on existing skills and career objectives.",
    next_steps=[
        ("You are here", "AI Essentials", "Beginner-friendly AI, generative AI, prompting and responsible workplace use.", "Currently viewing →"),
        ("Also explore", "AI Prompting Essentials", "A more focused pathway for prompting techniques.", "Enquire →"),
        ("Also explore", "AI for Marketing / Sales Essentials", "Role-specific AI workshops.", "Browse →"),
    ],
    path_name="workplace AI",
    path_chips=[("AI Essentials", "you"), ("AI Prompting Essentials", "next"), ("Role-specific Essentials", "next")],
    salary_html="The course develops foundational workplace AI skills. It does not guarantee employment or promotion.",
    sidebar_meta=[
        ("Duration", "1 Day / 8 Hours"),
        ("Next intake", "12 January 2027 (Tentative)"),
        ("Format", "Live Instructor-Led Training"),
        ("Delivery", "Classroom, Virtual and Hybrid"),
        ("Level", "Beginner / Essentials"),
        ("Language", "English"),
        ("Provider", "CompTIA"),
        ("Location", "Malaysia and online"),
        ("Assessment", '<span class="smeta-badge">CompCert / competency</span>'),
    ],
    faqs=[
        ("Is CompTIA AI Essentials free?", "CompTIA AI Essentials training at Nexperts Academy is a paid instructor-led training programme. The course fee in Malaysia is RM 899 per participant, excluding 8% SST. Contact our training team for the latest intake dates and enrolment details."),
        ("Is CompTIA AI Essentials a certification?", "CompTIA AI Essentials is part of the CompTIA Essentials learning series and is associated with a CompCert (Certificate of Competency). A CompCert is a competency-focused credential and is different from a traditional professional CompTIA certification that requires a separate proctored certification examination. Contact Nexperts Academy to confirm the applicable assessment and credential arrangements."),
        ("How much does CompTIA AI Essentials cost?", "The CompTIA AI Essentials training fee at Nexperts Academy is RM 899 per participant, excluding 8% SST. The fee covers training only. Contact our team to confirm the applicable course inclusions and payment arrangements."),
        ("How much is the CompTIA AI Essentials exam?", "CompTIA AI Essentials follows a CompCert competency pathway rather than a traditional professional certification examination pathway. There is no separate professional certification exam booking for this course. Contact Nexperts Academy to confirm whether competency assessment access is included in your selected training package."),
        ("Is CompTIA AI Essentials worth it?", "CompTIA AI Essentials can be useful for beginners, employees and business professionals who want to understand artificial intelligence and apply generative AI tools to everyday workplace tasks. It provides foundational knowledge of AI, prompting, productivity applications and responsible AI practices. It is particularly relevant for people who want practical workplace AI knowledge rather than advanced programming or machine learning training."),
        ("What are the prerequisites for CompTIA AI Essentials?", "There are no formal AI or programming prerequisites. Basic computer skills and familiarity with everyday digital applications are helpful. The course is designed for learners who are new to artificial intelligence."),
        ("How long does the CompTIA AI Essentials course take?", "CompTIA AI Essentials at Nexperts Academy is delivered as a one-day training programme covering approximately eight hours of instructor-led learning. The standard training schedule is 9:00 AM to 5:00 PM local time."),
        ("Does CompTIA AI Essentials include a practice test?", "The course includes guided practical activities and learning exercises to help participants understand the concepts covered in the training. For details about official CompTIA competency assessment preparation and practice resources, contact our training team."),
        ("Can I download a CompTIA AI Essentials PDF or study guide?", "Participants receive official courseware and class and study materials as part of the applicable training package. Please contact Nexperts Academy to confirm whether downloadable PDF resources or additional study guides are available."),
        ("Does CompTIA AI Essentials require coding?", "No. CompTIA AI Essentials is a beginner-friendly course that does not require programming knowledge. The training focuses on understanding AI concepts, using generative AI tools, creating prompts and applying AI responsibly in everyday work."),
        ("Is CompTIA AI Essentials suitable for corporate employees?", "Yes. The course is designed for employees across different departments, including administration, HR, finance, operations and management. Organisations can contact Nexperts Academy to discuss private group training and employee development requirements."),
        ("What is the difference between CompTIA AI Essentials and AI Prompting Essentials?", "CompTIA AI Essentials introduces the foundations of artificial intelligence, generative AI applications and responsible AI usage. AI Prompting Essentials provides a more focused learning pathway around communicating with AI tools and improving results through prompting techniques. Contact our training consultants for guidance on the most suitable learning pathway."),
        ("Is CompTIA AI Essentials available online in Malaysia?", "Yes. Nexperts Academy offers classroom, virtual and hybrid training options, subject to schedule availability. Contact our team to confirm upcoming virtual and classroom training sessions."),
        ("Can companies arrange private CompTIA AI Essentials training?", "Yes. Organisations can enquire about corporate and private group training. Contact Nexperts Academy to discuss employee headcount, preferred delivery mode and suitable training dates."),
    ],
    faq_head=("Frequently Asked Questions", "About CompTIA AI Essentials."),
    duration_label="1 Day / 8 Hours",
    level_label="Beginner / Essentials",
)
AI_ESSENTIALS["overview_sections"] = [
    dict(
        eyebrow="What is CompTIA AI Essentials?",
        eyebrow_class="g",
        intro="CompTIA AI Essentials is a beginner-friendly artificial intelligence training course that introduces the fundamentals of AI and its practical applications in everyday work.",
        paragraphs=[
            "As organisations increasingly explore generative AI tools, employees need to understand how to use these technologies effectively, evaluate AI-generated information and recognise potential risks.",
            "This CompTIA Artificial Intelligence AI Essentials course introduces learners to AI concepts, generative AI applications, prompt engineering fundamentals, data privacy and responsible AI usage.",
            "Through guided learning and practical workplace scenarios, participants explore how AI can support communication, research, creativity, productivity and business decision-making.",
            "The course is suitable for both technical and non-technical professionals who want to develop foundational AI skills without requiring programming experience.",
        ],
    ),
    dict(
        eyebrow="What will you learn in CompTIA AI Essentials?",
        eyebrow_class="m",
        intro="By completing the CompTIA AI Essentials training, you will develop an understanding of the following areas:",
        skill_groups=[
            ("1. Understand Artificial Intelligence", [
                "Explore what artificial intelligence is, how it works and how AI technologies are transforming modern workplaces",
                "Understand fundamental AI concepts, different AI applications and their practical uses across industries",
            ]),
            ("2. Explore Generative AI Tools", [
                "Understand how generative AI creates content, assists with research and supports everyday workplace activities",
                "Explore how AI tools can be used for writing, brainstorming, summarising information and improving productivity",
            ]),
            ("3. Develop Effective AI Prompting Skills", [
                "Learn how to communicate with generative AI tools through clear and structured prompts",
                "Understand how to provide context, define tasks, specify output requirements and improve AI-generated responses",
            ]),
            ("4. Understand Responsible AI and Data Privacy", [
                "Identify potential risks associated with AI-generated content, including inaccurate information, bias and privacy concerns",
                "Learn why human oversight, data protection and responsible AI usage are important when using AI tools at work",
            ]),
            ("5. Explore Future AI Applications", [
                "Understand how artificial intelligence is influencing business operations, workplace productivity and future technology developments",
                "Identify opportunities where AI can support your current responsibilities and organisational objectives",
            ]),
        ],
    ),
]
AI_ESSENTIALS["overview_sections_after_who"] = [
    dict(
        eyebrow="CompTIA AI Essentials certification and assessment",
        eyebrow_class="g",
        intro="Is CompTIA AI Essentials a certification?",
        paragraphs=[
            "CompTIA AI Essentials belongs to the CompTIA Essentials learning series and is associated with a CompTIA CompCert (Certificate of Competency).",
            "A CompCert is different from a traditional CompTIA professional certification such as CompTIA A+, Network+ or Security+, which follows a separate professional certification exam pathway.",
            "The course focuses on developing foundational AI knowledge and practical workplace competencies. Participants should confirm the applicable competency assessment requirements, CompCert access and credential eligibility with Nexperts Academy before enrolment.",
        ],
        bullets=[
            "Fundamental artificial intelligence concepts",
            "Generative AI applications",
            "Effective AI prompting techniques",
            "Responsible AI usage",
            "Data privacy and security awareness",
            "Practical workplace applications",
        ],
        footer="Contact our training team for details about assessment availability and the applicable CompTIA course package.",
    ),
    dict(
        eyebrow="Training fee and schedule in Malaysia",
        eyebrow_class="m",
        intro="Nexperts Academy offers instructor-led CompTIA AI Essentials training for individuals and organisations in Malaysia.",
        bullets=[
            "Course fee: RM 899 per participant (excluding 8% SST)",
            "Training duration: 1 Day / 8 Hours",
            "Training time: 9:00 AM – 5:00 PM local time",
            "Classroom training, virtual instructor-led training and hybrid training",
            "Upcoming tentative intakes: 12 January 2027, 16 February 2027 and 16 March 2027",
        ],
        paragraphs=[
            "Training dates are tentative and subject to confirmation. Contact our team to check the latest schedule and available delivery options.",
            "Organisations can arrange corporate or private group training for employees who want to develop foundational AI skills. Contact Nexperts Academy to discuss group requirements, training arrangements and suitable schedules.",
        ],
    ),
    dict(
        eyebrow="What is included in the CompTIA AI Essentials training?",
        eyebrow_class="g",
        intro="Participants receive the following training resources, subject to the applicable course package:",
        bullets=[
            "Official CompTIA courseware",
            "Class and study materials",
            "Downloadable class recording",
            "Software access, where applicable",
            "Instructor-led learning and guided activities",
            "Information about applicable competency assessment and CompCert access",
        ],
        footer="Contact our training consultants for confirmation of the specific materials and assessment access included with your registration.",
    ),
    dict(
        eyebrow="Start learning practical AI skills",
        eyebrow_class="m",
        paragraphs=[
            "Artificial intelligence is becoming an important part of modern workplace activities. Understanding how to use AI tools effectively can help professionals improve productivity, organise information and approach everyday tasks more efficiently.",
            "With CompTIA AI Essentials training at Nexperts Academy, you can develop foundational AI knowledge, explore generative AI applications and understand responsible AI practices through instructor-led learning and practical activities.",
            "Whether you are an individual learner or an organisation planning employee training, take the next step towards building practical AI skills. Enquire now to join CompTIA AI Essentials training in Malaysia.",
        ],
    ),
]
AI_ESSENTIALS["labs_eyebrow"] = "Practical AI Learning Activities"
AI_ESSENTIALS["labs_head"] = ("Connect AI concepts", "with workplace scenarios.")
AI_ESSENTIALS["exam_eyebrow"] = "Certification and Assessment"
AI_ESSENTIALS["exam_head"] = ("CompCert competency pathway.", "Not a professional certification exam.")
AI_ESSENTIALS["exam_intro"] = "CompTIA AI Essentials belongs to the CompTIA Essentials learning series and is associated with a CompCert (Certificate of Competency). Confirm assessment requirements, CompCert access and credential eligibility before enrolment."
AI_ESSENTIALS["verify_items"] = [
    "Confirm official CompTIA courseware, recording and CompCert access with enrolment",
    "CompCert is a competency credential, not a traditional professional CompTIA certification exam",
    "Training fee covers training only; confirm package inclusions before booking",
]
AI_ESSENTIALS["guarantee_text"] = "Attend the instructor-led workshop and complete guided activities. Confirm competency assessment and CompCert access with enrolment."


AI_SALES = _base(
    slug="comptia-ai-for-sales-essentials",
    seo_title="CompTIA AI for Sales Essentials Training Malaysia | Nexperts Academy",
    seo_description="Learn how to apply generative AI across the sales cycle with CompTIA AI for Sales Essentials training in Malaysia. Join our beginner-friendly, instructor-led AI sales workshop.",
    seo_keywords="CompTIA AI for Sales Essentials Training Malaysia, CompTIA AI for Sales Essentials course, AI-assisted selling Malaysia, prospect research generative AI sales training, Nexperts Academy",
    title="CompTIA AI for Sales Essentials",
    title_html="CompTIA AI for Sales Essentials Training in Malaysia<br><em>AI-Assisted Selling, Prospect Research and Customer Engagement</em>",
    watermark="AI Sale",
    subtitle="Learn how to apply generative AI across the sales cycle. Develop practical skills in AI-powered prospect research, personalised sales outreach, buyer engagement, meeting preparation, proposal development and sales performance analysis.",
    badges=[
        ("cb-vendor", "CompTIA"),
        ("cb-level", "Beginner"),
        ("cb-new", "Sales AI"),
        ("cb-hot", "1 Day / 8 Hours"),
    ],
    hero_meta=[
        ("⏱", "Duration", "1 Day / 8 Hours", None),
        ("💻", "Format", "Live Instructor-Led Training", None),
        ("🌐", "Delivery", "Classroom · Virtual · Hybrid", None),
        ("📅", "Next intake", "13 January 2027 (Tentative)", None),
    ],
    quick_wins=[
        ("01", "Prospect and account research", "Research companies, buyers and publicly available industry information with AI assistance."),
        ("02", "Personalised sales outreach", "Prepare tailored emails, follow-ups and prospecting messages for human review."),
        ("03", "Meetings and discovery", "Prepare meeting briefs, discovery questions and post-meeting follow-ups."),
        ("04", "Proposals and account growth", "Draft proposal outlines, objection responses and reviewed account growth plans."),
    ],
    overview_eyebrow="CompTIA AI for Sales Essentials Training Malaysia",
    overview_head=("Improve sales productivity", "with practical generative AI skills."),
    overview_p1="Sales professionals spend considerable time researching prospects, understanding customer requirements, preparing outreach messages, organising meetings and developing proposals.",
    overview_p2="Generative AI can support these activities by helping sales teams organise information, generate relevant content, explore customer insights and prepare for conversations more efficiently.",
    overview_quote="Using AI effectively requires more than generating automated messages. Sales professionals need to understand how to provide the right context, evaluate AI-generated information, protect customer data and maintain meaningful customer relationships.",
    overview_p3="Course fee in Malaysia: RM 1,200 per participant (excluding 8% SST). Regional training fees: USA USD 399 · UAE AED 1,495 · UK GBP 329. Duration: 1 Day / 8 Hours. Format: live instructor-led training. Delivery: classroom, virtual and hybrid. Skill level: beginner. Provider: CompTIA. Language: English. Next intake: 13 January 2027 (tentative). Training dates are tentative and subject to confirmation.",
    who_for=[
        ("💼", "Sales executives and representatives", "Improve prospect research, prepare personalised communication and organise customer follow-ups using AI-assisted workflows."),
        ("📈", "Business development representatives", "Explore AI-powered company research, buyer insights, lead prioritisation and prospecting activities."),
        ("🤝", "Account managers", "Prepare customer meetings, understand account requirements and develop relevant follow-up and account growth plans."),
        ("🧭", "Sales managers and team leaders", "Understand practical AI applications in sales operations, team productivity and sales performance coaching."),
        ("🧩", "Presales consultants", "Use AI to organise customer requirements, prepare solution outlines and support proposal development."),
        ("📊", "Sales operations professionals", "Explore AI applications for organising sales information, preparing reports and supporting pipeline-related activities."),
        ("💬", "Customer success professionals", "Understand how AI-assisted research and communication can support customer engagement and account development."),
        ("🚀", "Entrepreneurs and business owners", "Explore practical AI applications for sales preparation, customer communication and business development without requiring programming experience."),
    ],
    prereqs=[
        "Basic computer and internet skills",
        "Familiarity with sales activities and customer communication",
        "Basic understanding of sales processes",
        "Familiarity with CRM concepts, which is helpful but not mandatory",
        "No coding experience is required",
    ],
    prereqs_note="Contact Nexperts Academy for guidance on suitable foundational learning before the training.",
    curriculum_head=("Six practical modules.", "AI-assisted selling workflows."),
    curriculum_intro="The following is Nexperts Academy's proposed instructor-led workshop structure, designed around the practical application areas of the CompTIA learning offering. Module headings and guided labs are the academy's delivery outline, not verbatim official CompTIA courseware.",
    modules=[
        ("01", "AI Foundations for Sales Professionals", [
            "Introduction to artificial intelligence and generative AI",
            "AI applications in modern sales environments",
            "Effective prompting techniques",
            "Responsible and secure AI usage",
            "Verification of AI-generated information",
            "Practical lab: Identify suitable AI-assisted sales activities and improve a basic sales-related prompt",
        ]),
        ("02", "AI-Powered Buyer and Account Research", [
            "Researching buyers and companies",
            "Understanding customer needs and pain points",
            "Developing buyer personas and account insights",
            "Analysing publicly available market information",
            "Practical lab: Create an account research brief using fictional company and buyer information",
        ]),
        ("03", "AI for Prospecting and Sales Outreach", [
            "AI-assisted prospecting workflows",
            "Personalised email and message generation",
            "Sales communication and follow-up planning",
            "Lead prioritisation and prospect engagement",
            "Practical lab: Prepare a personalized sales outreach sequence for a simulated prospect",
        ]),
        ("04", "AI for Meeting Preparation and Discovery", [
            "Preparing customer meeting briefs",
            "Developing discovery questions",
            "Understanding customer requirements",
            "Analysing meeting information and action items",
            "Preparing post-meeting follow-ups",
            "Practical lab: Prepare a discovery conversation and meeting summary using a fictional customer scenario",
        ]),
        ("05", "AI for Proposals and Negotiation", [
            "Developing customer-focused proposals",
            "AI-assisted solution planning",
            "Preparing ROI analysis",
            "Practising objection handling",
            "Improving sales communication",
            "Practical lab: Create a structured proposal outline and practise responding to a simulated customer objection",
        ]),
        ("06", "AI Sales Coaching and Account Growth", [
            "AI-assisted sales performance analysis",
            "Sales coaching and improvement opportunities",
            "Account development strategies",
            "Upselling and cross-selling opportunities",
            "Responsible AI applications in customer relationships",
            "Practical lab: Prepare a reviewed account growth plan and sales follow-up recommendations using a fictional business scenario",
        ]),
    ],
    labs_intro="The training connects AI concepts with practical sales situations through guided activities. Practical activities use controlled scenarios, approved AI tools and non-sensitive information. Live CRM integrations are not included in the training unless separately agreed.",
    labs=[
        ("01", "AI across the sales cycle", "Identify sales activities where generative AI can help improve research, communication and preparation.", "lt-recon", "Sales cycle"),
        ("02", "Prospect and account research", "Build an account summary using supplied fictional business information and identify relevant customer requirements.", "lt-defend", "Research"),
        ("03", "Personalised sales outreach", "Create a tailored outreach message and follow-up sequence for a simulated prospect.", "lt-attack", "Outreach"),
        ("04", "Sales meeting preparation", "Prepare discovery questions, meeting briefs and customer follow-up recommendations.", "lt-recon", "Discovery"),
        ("05", "Proposal development", "Develop a structured proposal outline based on a simulated customer requirement.", "lt-defend", "Proposals"),
        ("06", "Responsible AI application", "Review AI-generated sales recommendations, identify potential inaccuracies and prepare a final output with human approval.", "lt-attack", "Responsible AI"),
    ],
    exam_rows=[
        ("Credential", "CompTIA CompCert (Certificate of Competency)"),
        ("Pathway", "Course-level competency assessment"),
        ("Professional exam", "Not a traditional CompTIA professional certification exam"),
        ("Experience", "No programming or previous AI experience required"),
        ("Assessment access", "Confirm competency assessment, CompCert access and credential eligibility before enrolment"),
        ("Focus", '<span class="pass-highlight">Practical generative AI applications in sales workflows</span>'),
    ],
    next_steps_intro="CompTIA AI Essentials introduces foundational generative AI knowledge for everyday workplace activities. CompTIA AI for Sales Essentials focuses on applying generative AI to sales workflows. Progression depends on existing skills and learning requirements.",
    next_steps=[
        ("Before this", "AI Essentials", "Foundational generative AI knowledge for everyday workplace activities.", "View →"),
        ("You are here", "AI for Sales Essentials", "AI-assisted selling, prospect research and customer engagement.", "Currently viewing →"),
        ("Also explore", "AI for Marketing Essentials", "Campaign planning, audience research, content and marketing analysis.", "Browse →"),
    ],
    path_name="sales AI",
    path_chips=[("AI Essentials", "prev"), ("AI for Sales", "you"), ("AI for Marketing", "next")],
    salary_html="The course focuses on developing practical AI skills rather than promising guaranteed sales conversions, automated lead generation or specific revenue improvements.",
    sidebar_meta=[
        ("Duration", "1 Day / 8 Hours"),
        ("Next intake", "13 January 2027 (Tentative)"),
        ("Format", "Live Instructor-Led Training"),
        ("Delivery", "Classroom, Virtual and Hybrid"),
        ("Level", "Beginner"),
        ("Language", "English"),
        ("Provider", "CompTIA"),
        ("Assessment", '<span class="smeta-badge">CompCert / competency</span>'),
    ],
    faqs=[
        ("What is CompTIA AI for Sales Essentials?", "CompTIA AI for Sales Essentials is a beginner-friendly learning offering that teaches sales professionals how to apply generative AI across the sales cycle. It covers practical applications such as buyer research, prospecting, personalised outreach, meeting preparation, proposal development, sales coaching and account growth."),
        ("Is CompTIA AI for Sales Essentials a certification?", "CompTIA AI for Sales Essentials is associated with the CompTIA CompCert Certificate of Competency pathway. It is different from a traditional CompTIA professional certification examination. Contact Nexperts Academy to confirm the assessment and CompCert arrangements included with your course package."),
        ("Is CompTIA AI for Sales Essentials worth it?", "The course can be valuable for sales professionals who want to develop practical generative AI skills for everyday selling activities. It is particularly relevant to people who want to improve their approach to prospect research, sales communication, meeting preparation and proposal development. The training is focused on practical application rather than advanced AI programming or machine learning."),
        ("What are the prerequisites for CompTIA AI for Sales Essentials?", "There are no coding or previous AI experience requirements. Basic computer knowledge and familiarity with sales processes are helpful. An understanding of CRM concepts is useful but not mandatory."),
        ("How long does the CompTIA AI for Sales Essentials course take?", "The Nexperts Academy instructor-led training is delivered over one day, covering eight hours of training. The standard schedule is 9:00 AM to 5:00 PM local time."),
        ("What topics are covered in AI for Sales Essentials?", "The training explores generative AI fundamentals and prompting, buyer and account research, AI-assisted prospecting, personalised sales communication, sales meeting preparation, proposal development and negotiation, AI sales coaching, account growth and responsible AI usage."),
        ("Can AI help with sales prospecting?", "Yes. Generative AI tools can support prospect research, buyer persona development, lead prioritisation and personalised outreach preparation. However, sales professionals must verify the information and review communication before contacting customers. The course does not promise automated lead acquisition or verified contact databases."),
        ("Can AI generate personalised sales emails?", "Generative AI can help prepare personalised email drafts based on relevant customer and business information. The training explores how to provide context, improve messages and review AI-generated communication before sending it."),
        ("Does CompTIA AI for Sales Essentials teach CRM automation?", "The training introduces practical applications involving CRM-style information and sales workflows. Live CRM integrations or automated connections to platforms such as Salesforce and Zoho are not included unless separately configured and agreed."),
        ("Is CompTIA AI for Sales Essentials suitable for beginners?", "Yes. The course is designed for professionals who are new to AI and want to explore its practical applications in sales. No programming or advanced technical knowledge is required."),
        ("What is the difference between CompTIA AI Essentials and CompTIA AI for Sales Essentials?", "CompTIA AI Essentials introduces foundational generative AI knowledge and its applications across everyday workplace activities. CompTIA AI for Sales Essentials focuses on applying generative AI to specific sales workflows, including buyer research, prospecting, outreach, customer meetings and proposal development. Professionals can explore the general AI foundations first and then progress to sales-specific applications depending on their learning requirements."),
        ("What is the difference between CompTIA AI for Sales Essentials and CompTIA AI for Marketing Essentials?", "CompTIA AI for Sales Essentials focuses on sales activities such as prospect research, personalised outreach, customer meetings, proposals and account growth. CompTIA AI for Marketing Essentials focuses on applying generative AI to marketing activities such as campaign planning, audience research, content creation and marketing analysis. Both courses address different business functions and are suitable for professionals with different responsibilities."),
        ("Is online CompTIA AI for Sales Essentials training available in Malaysia?", "Yes. Nexperts Academy offers classroom, virtual and hybrid delivery options, subject to availability and confirmation of the training schedule."),
        ("Can organisations arrange private CompTIA AI for Sales Essentials training?", "Yes. Organisations can enquire about corporate and private group training arrangements. Contact the Nexperts Academy training team to discuss employee requirements, preferred training delivery and available schedules."),
        ("Does CompTIA AI for Sales Essentials include study materials?", "The training package includes official courseware and class and study materials. Additional resources, software access and assessment arrangements should be confirmed with the training team during enrolment."),
    ],
    faq_head=("Frequently Asked Questions", "About CompTIA AI for Sales Essentials."),
    duration_label="1 Day / 8 Hours",
    level_label="Beginner",
)
AI_SALES["overview_sections"] = [
    dict(
        eyebrow="AI across the sales cycle",
        eyebrow_class="g",
        paragraphs=[
            "CompTIA AI for Sales Essentials introduces practical applications of artificial intelligence across the sales cycle.",
            "At Nexperts Academy, participants explore instructor-led learning and guided workplace scenarios covering prospect research, personalised outreach, sales meetings, proposal development and responsible AI use.",
            "The training focuses on applying generative AI to real sales activities while keeping sales professionals responsible for customer relationships, communication and final business decisions.",
        ],
    ),
    dict(
        eyebrow="What will you learn in CompTIA AI for Sales Essentials?",
        eyebrow_class="m",
        intro="The CompTIA AI for Sales Essentials course develops practical skills for using artificial intelligence throughout everyday sales activities.",
        skill_groups=[
            ("1. AI Fundamentals and Effective Prompting", [
                "Understand generative AI and its business applications",
                "Communicate with AI chatbots effectively",
                "Develop structured prompts for sales activities",
                "Provide relevant context for better AI-generated responses",
                "Identify inaccurate or misleading AI outputs",
                "Apply responsible AI practices when handling customer information",
            ]),
            ("2. AI-Powered Prospect and Account Research", [
                "Research companies and potential buyers",
                "Identify customer needs and business challenges",
                "Develop buyer personas and ideal customer profiles",
                "Analyse publicly available company and industry information",
                "Prepare account summaries and prospect research briefs",
                "Identify relevant insights for sales conversations",
            ]),
            ("3. AI for Prospecting and Personalised Outreach", [
                "Develop personalised sales emails and outreach messages",
                "Create relevant follow-up communication",
                "Generate sales messaging based on customer context",
                "Explore AI-assisted lead prioritisation",
                "Organise prospecting activities and follow-ups",
                "Maintain an authentic sales communication style",
            ]),
            ("4. AI for Sales Meetings and Customer Discovery", [
                "Prepare meeting briefs and customer research summaries",
                "Develop relevant discovery questions",
                "Identify customer pain points and business requirements",
                "Explore AI-assisted meeting summaries and call analysis",
                "Organise meeting notes and action items",
                "Prepare follow-up communication and next steps",
            ]),
            ("5. AI for Sales Proposals and Negotiations", [
                "Develop structured sales proposal outlines",
                "Translate product features into customer-focused value propositions",
                "Explore AI-assisted ROI analysis",
                "Prepare responses to common customer objections",
                "Practise negotiation scenarios using AI",
                "Improve proposal communication and presentation",
            ]),
            ("6. AI for Sales Coaching and Account Growth", [
                "Analyse sales conversations and identify improvement opportunities",
                "Explore AI-assisted sales coaching",
                "Develop account growth and expansion strategies",
                "Identify potential upselling and cross-selling opportunities",
                "Repurpose successful sales content",
                "Review AI-generated recommendations before applying them to customer relationships",
            ]),
        ],
    ),
]
AI_SALES["overview_sections_after_who"] = [
    dict(
        eyebrow="CompTIA AI for Sales Essentials assessment and CompCert",
        eyebrow_class="g",
        intro="Does CompTIA AI for Sales Essentials include a certification?",
        paragraphs=[
            "CompTIA AI for Sales Essentials is associated with the CompTIA CompCert (Certificate of Competency) pathway.",
            "A CompCert is a competency-focused credential and should not be confused with a traditional CompTIA professional certification that requires a separate certification examination.",
            "The course focuses on practical applications of generative AI in sales workflows, including research, prospecting, communication, meetings and proposal development.",
            "The applicable course-level competency assessment and CompCert access depend on the licensed course package.",
        ],
        bullets=[
            "Effective use of generative AI tools",
            "Buyer and company research",
            "Personalised sales communication",
            "Prospecting and lead management",
            "Sales meeting preparation",
            "Proposal development",
            "Responsible AI use and verification",
        ],
        footer="Contact Nexperts Academy before enrolment to confirm the assessment arrangements, credential eligibility and access included with your registration. There is no separate standalone professional CompTIA certification examination associated with this workshop.",
    ),
    dict(
        eyebrow="Benefits of learning AI for sales",
        eyebrow_class="m",
        intro="Generative AI is changing how sales professionals research customers, communicate with prospects and prepare for business conversations.",
        paragraphs=[
            "Learning how to use these technologies responsibly can help sales teams spend less time on repetitive research and drafting, develop more relevant sales communication, prepare for customer meetings more effectively, organise follow-ups and sales information, explore customer requirements and business opportunities, improve proposal preparation and presentation, and apply human judgement when reviewing AI-generated recommendations.",
        ],
        footer="The course focuses on developing practical AI skills rather than promising guaranteed sales conversions, automated lead generation or specific revenue improvements.",
    ),
    dict(
        eyebrow="Corporate AI sales training in Malaysia",
        eyebrow_class="g",
        intro="Develop practical AI skills across your sales team.",
        paragraphs=[
            "Organisations can introduce CompTIA AI for Sales Essentials training to help employees understand how generative AI can support everyday sales activities.",
            "Nexperts Academy offers corporate and private group training arrangements for organisations interested in developing AI capabilities across their sales teams.",
        ],
        bullets=[
            "Business development",
            "Sales and account management",
            "Customer engagement",
            "Sales operations",
            "Presales and solution consulting",
            "Customer success",
        ],
        footer="Corporate training enquiries can include preferred delivery arrangements, employee headcount and schedule requirements. Contact our training team to discuss corporate training options and group pricing.",
    ),
    dict(
        eyebrow="Training fee and schedule",
        eyebrow_class="m",
        intro="Nexperts Academy offers live instructor-led training for individuals and organisations in Malaysia.",
        bullets=[
            "Malaysia training fee: RM 1,200 per participant (excluding 8% SST)",
            "Duration: 1 Day / 8 Hours",
            "Training time: 9:00 AM – 5:00 PM local time",
            "Classroom training, virtual instructor-led training and hybrid training",
            "January 2027 intake: 13 January 2027",
            "February 2027 intake: 17 February 2027",
            "March 2027 intake: 17 March 2027",
        ],
        paragraphs=[
            "All dates are tentative and subject to confirmation. Contact Nexperts Academy to verify availability, training locations and the latest schedule.",
        ],
    ),
    dict(
        eyebrow="What's included in CompTIA AI for Sales Essentials training?",
        eyebrow_class="g",
        intro="The applicable training package includes:",
        bullets=[
            "Official CompTIA courseware",
            "Class and study materials",
            "Downloadable class recording",
            "Software access, where applicable",
            "Instructor-led training and guided activities",
            "Information about the applicable competency assessment and CompCert access",
        ],
        footer="Please confirm the precise course materials, software access and credential arrangements with the training team before registration.",
    ),
    dict(
        eyebrow="Start developing practical AI skills for sales",
        eyebrow_class="m",
        paragraphs=[
            "Artificial intelligence is becoming an important tool for modern sales teams. From researching potential customers to preparing sales proposals, generative AI can support different activities throughout the sales cycle.",
            "Successful AI adoption requires the ability to use these tools appropriately, verify information and maintain meaningful customer relationships.",
            "With CompTIA AI for Sales Essentials training at Nexperts Academy, you can explore practical applications of generative AI and develop skills that support your everyday sales responsibilities.",
            "Whether you are an individual sales professional or an organisation looking to develop AI capabilities across your team, take the next step towards AI-assisted selling. Enquire now about CompTIA AI for Sales Essentials training in Malaysia.",
        ],
    ),
]
AI_SALES["labs_eyebrow"] = "Hands-On AI Sales Training Activities"
AI_SALES["labs_head"] = ("Connect AI concepts", "with practical sales situations.")
AI_SALES["exam_eyebrow"] = "Assessment and CompCert"
AI_SALES["exam_head"] = ("CompCert competency pathway.", "Not a professional certification exam.")
AI_SALES["exam_intro"] = "CompTIA AI for Sales Essentials is associated with the CompTIA CompCert (Certificate of Competency) pathway. Confirm assessment arrangements, credential eligibility and access before enrolment."
AI_SALES["verify_items"] = [
    "Confirm official CompTIA courseware, recording and CompCert access with enrolment",
    "CompCert is a competency credential, not a traditional professional CompTIA certification exam",
    "Training fee covers training only; confirm package inclusions before booking",
]
AI_SALES["guarantee_text"] = "Attend the instructor-led workshop and complete guided activities. Confirm competency assessment and CompCert access with enrolment."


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
        if faq_fee and q in ("What is the course fee?", "How much does CompTIA AI Essentials cost?"):
            a = faq_fee
        if faq_duration and q in (
            "What is the training duration?",
            "How long does the CompTIA AI Essentials course take?",
            "How long does the CompTIA AI for Sales Essentials course take?",
        ):
            a = faq_duration
        faqs.append((q, a))
    course["faqs"] = faqs
    return course


_apply_offer(
    AI_ESSENTIALS,
    price="RM 899",
    price_note="Excl. 8% SST · Training only · USA USD 299 · UAE AED 1,095 · UK GBP 249",
    next_intake="12 January 2027 (Tentative)",
    overview_p3="Course fee: RM 899 per participant (excluding 8% SST). Duration: 1 Day / 8 Hours. Training format: live instructor-led. Delivery: classroom, virtual and hybrid. Skill level: beginner / essentials. Provider: CompTIA. Language: English. Location: Malaysia and online. Next intake: 12 January 2027 (tentative). Training only. Regional training fees: USA USD 299 · UAE AED 1,095 · UK GBP 249. Tentative intakes: 12 January · 16 February · 16 March 2027. Training time: 9:00 AM – 5:00 PM local time. Dates are tentative and subject to confirmation. Enquire about CompTIA AI Essentials training.",
    faq_fee="The CompTIA AI Essentials training fee at Nexperts Academy is RM 899 per participant, excluding 8% SST. The fee covers training only. Regional training fees: USA USD 299 · UAE AED 1,095 · UK GBP 249. Contact our team to confirm the applicable course inclusions and payment arrangements.",
    faq_duration="CompTIA AI Essentials at Nexperts Academy is delivered as a one-day training programme covering approximately eight hours of instructor-led learning. The standard training schedule is 9:00 AM to 5:00 PM local time.",
)
_apply_offer(
    AI_SALES,
    price="RM 1,200",
    price_note="Excl. 8% SST · Training only · USA USD 399 · UAE AED 1,495 · UK GBP 329",
    next_intake="13 January 2027 (Tentative)",
    overview_p3="Course fee in Malaysia: RM 1,200 per participant (excluding 8% SST). Regional training fees: USA USD 399 · UAE AED 1,495 · UK GBP 329. Upcoming tentative intakes: 13 January 2027, 17 February 2027 and 17 March 2027. Training takes place from 9:00 AM to 5:00 PM local time. Classroom, virtual and hybrid options are available subject to schedule confirmation. Training dates are tentative and subject to confirmation. Corporate and private group training can be arranged on request.",
    faq_fee="RM 1,200 per participant in Malaysia (excluding 8% SST), for training only. Regional fees: USA USD 399 · UAE AED 1,495 · UK GBP 329.",
    faq_duration="The Nexperts Academy instructor-led training is delivered over one day, covering eight hours of training. The standard schedule is 9:00 AM to 5:00 PM local time.",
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
