# -*- coding: utf-8 -*-
"""CompTIA course data (5 courses: A+, Network+, Security+, CySA+, PenTest+)."""
from _course_data import HERO_IMG, common_meta
from _course_schema_loader import schema_markup_for_slug

BATCH = []

# 1. CompTIA A+
BATCH.append(dict(
    slug="comptia-a-plus",
    seo_title="CompTIA A+ Certification Training Malaysia | Nexperts",
    seo_description=(
        "Get CompTIA A+ training in Malaysia with Core 1 (220-1201) and Core 2 (220-1202), "
        "hands-on hardware, networking, operating systems and IT support labs."
    ),
    seo_keywords=(
        "CompTIA A+ Certification Training Malaysia, 220-1201, 220-1202, CompTIA A+ V15, "
        "IT support training Malaysia, Core 1 Core 2, Nexperts Academy"
    ),
    canonical_path="/courses/comptia-a-plus",
    title="CompTIA A+",
    title_html="CompTIA A+ Certification Training in Malaysia",
    hidden_course_title="CompTIA A+",
    vendor_short="CompTIA",
    watermark="A+",
    crumb_vendor="CompTIA",
    subtitle=(
        "Start your IT career with CompTIA A+ certification training from Nexperts Academy in Malaysia."
    ),
    badges=[
        ("cb-vendor", "CompTIA"),
        ("cb-level", "Foundation"),
        ("cb-new", "V15 · 220-1201 / 220-1202"),
        ("cb-hot", "A+"),
    ],
    hero_meta=[
        ("⏱", "Duration", "6 days / 48 hours", None),
        ("💻", "Format", "Instructor-led with practical lab activities", None),
        ("🌐", "Delivery", "Classroom · Virtual · Hybrid", None),
        ("📅", "Next intake", "Contact for confirmed schedule", None),
        ("📜", "Exam", "Voucher inclusion to confirm", None),
    ],
    hero_img=HERO_IMG,
    quick_wins=[
        ("01", "Build computer hardware knowledge", "Understand desktops, laptops, mobile devices, storage, power and peripherals."),
        ("02", "Develop networking fundamentals", "Learn TCP/IP, wireless, IP addressing and SOHO network configuration."),
        ("03", "Work with different operating systems", "Explore Windows, Linux, macOS and mobile OS installation and support."),
        ("04", "Prepare for both CompTIA A+ examinations", "Study Core 1 (220-1201) and Core 2 (220-1202) with labs and mock assessments."),
    ],
    overview_eyebrow="CompTIA A+ Certification Training Malaysia",
    overview_head=("IT support foundation.", "Hardware, OS, networking and security."),
    overview_p1=(
        "CompTIA A+ is an entry-level IT certification designed to validate the technical skills required for "
        "IT support and technical support roles. It covers computer hardware, mobile devices, networking, "
        "operating systems, security, troubleshooting and IT operational procedures."
    ),
    overview_p2=(
        "The certification requires candidates to pass two examinations: Core 1 (220-1201) and Core 2 (220-1202). "
        "Together, these exams assess the ability to install, configure, maintain, troubleshoot and support "
        "computer systems and devices in professional environments."
    ),
    overview_quote=(
        "Nexperts Academy provides instructor-led CompTIA A+ training in Malaysia through classroom, virtual "
        "and hybrid delivery. The six-day programme includes 48 hours of training, practical IT support "
        "activities, hardware exercises and structured examination preparation."
    ),
    overview_p3=(
        "Whether you are a school leaver, diploma student, career switcher or aspiring IT support professional, "
        "this CompTIA A+ course provides a structured foundation for developing practical IT support skills. "
        "Contact the team to confirm the next intake, course fee, lab arrangements and examination voucher inclusions."
    ),
    overview_sections=[
        dict(
            eyebrow="CompTIA A+ Course Details",
            eyebrow_class="g",
            intro="Key details for the current Nexperts Academy course listing.",
            bullets=[
                "Certification: CompTIA A+",
                "Certification version: V15",
                "Core 1 examination: 220-1201",
                "Core 2 examination: 220-1202",
                "Duration: 6 days (48 hours)",
                "Training format: Instructor-led training with practical lab activities",
                "Delivery: Classroom, virtual and hybrid",
                "Level: Foundation",
                "Language: English (Bahasa Malaysia support subject to confirmation)",
                "Recommended audience: Beginners and aspiring IT support professionals",
                "Next intake: Contact Nexperts Academy for the confirmed schedule",
                "Examination arrangements: Confirm the inclusion of both examination vouchers in the selected package",
            ],
        ),
        dict(
            eyebrow="What Is CompTIA A+ Certification?",
            eyebrow_class="m",
            intro=(
                "CompTIA A+ is a professional entry-level IT certification that validates knowledge and practical "
                "capabilities in hardware, networking, operating systems, security and troubleshooting."
            ),
            paragraphs=[
                "It is designed for individuals who want to develop the technical skills required to support computers, mobile devices, software and enterprise IT environments.",
                "Candidates must pass both examinations from the same certification series to earn the CompTIA A+ credential.",
                "The certification is relevant to individuals preparing for IT support, helpdesk, desktop support, field service and technical support responsibilities.",
            ],
            skill_groups=[
                ("Core 1 (220-1201)", [
                    "Mobile devices, networking, hardware, virtualisation, cloud computing and hardware and network troubleshooting.",
                ]),
                ("Core 2 (220-1202)", [
                    "Operating systems, security, software troubleshooting and operational procedures.",
                ]),
            ],
        ),
        dict(
            eyebrow="Why Choose CompTIA A+ Training with Nexperts Academy?",
            eyebrow_class="g",
            intro=(
                "Developing practical IT support skills requires an understanding of how computer hardware, "
                "operating systems, networks and security controls work together."
            ),
            paragraphs=[
                "Nexperts Academy's CompTIA A+ training combines structured instruction with practical activities designed to strengthen your understanding of common IT support tasks.",
            ],
            skill_groups=[
                ("Build computer hardware knowledge", [
                    "Understand the components of desktops, laptops and mobile devices. Learn how processors, memory, storage, motherboards, power supplies and peripherals work together.",
                ]),
                ("Develop networking fundamentals", [
                    "Learn about TCP/IP, network devices, wireless technologies, IP addressing, network connectivity and small office network configuration.",
                ]),
                ("Work with different operating systems", [
                    "Explore Windows, Linux, macOS and mobile operating systems. Understand system installation, configuration, user management and troubleshooting.",
                ]),
                ("Learn essential IT security practices", [
                    "Develop an understanding of authentication, endpoint security, malware prevention, access control, data protection and basic security procedures.",
                ]),
                ("Strengthen troubleshooting skills", [
                    "Learn to identify technical problems, investigate potential causes, implement suitable fixes and document support activities.",
                ]),
                ("Gain practical IT support experience", [
                    "Participate in hands-on activities involving PC assembly, component replacement, operating system installations, networking and helpdesk ticket resolution.",
                ]),
                ("Prepare for both CompTIA A+ examinations", [
                    "Study the current Core 1 and Core 2 examination objectives through domain-based instruction, practice questions and mock assessment activities.",
                ]),
            ],
        ),
        dict(
            eyebrow="CompTIA A+ Core 1 and Core 2 Exam Weightage",
            eyebrow_class="m",
            intro=(
                "Candidates should prepare for both examinations according to the current CompTIA A+ V15 examination blueprint. "
                "Core 1 places significant emphasis on hardware and network troubleshooting. Core 2 gives equal weighting to "
                "operating systems and security."
            ),
            comparison_table=dict(
                headers=["Core 1 (220-1201) domain", "Weight", "Focus"],
                rows=[
                    ["Mobile Devices", "13%", "Hardware, connectivity and support"],
                    ["Networking", "23%", "TCP/IP, wireless and SOHO networks"],
                    ["Hardware", "25%", "Components, storage and peripherals"],
                    ["Virtualization and Cloud Computing", "11%", "VMs, hypervisors and cloud models"],
                    ["Hardware and Network Troubleshooting", "28%", "Diagnosis, repair and validation"],
                    ["Total", "100%", "Core 1 blueprint"],
                ],
            ),
            footer="Candidates should understand the objectives of both examinations and practise applying concepts to technical support scenarios.",
        ),
        dict(
            eyebrow="Core 2 (220-1202) Domain Weightage",
            eyebrow_class="g",
            intro="Core 2 focuses on operating systems, security, software troubleshooting and operational procedures.",
            comparison_table=dict(
                headers=["Core 2 (220-1202) domain", "Weight", "Focus"],
                rows=[
                    ["Operating Systems", "28%", "Windows, Linux, macOS and mobile OS"],
                    ["Security", "28%", "Authentication, malware and endpoint protection"],
                    ["Software Troubleshooting", "23%", "OS, applications and remediation"],
                    ["Operational Procedures", "21%", "Documentation, change and support workflows"],
                    ["Total", "100%", "Core 2 blueprint"],
                ],
            ),
        ),
    ],
    overview_sections_after_who=[
        dict(
            eyebrow="CompTIA A+ Training Prerequisites",
            eyebrow_class="m",
            intro=(
                "CompTIA A+ is an entry-level certification, and no previous CompTIA certification is required. "
                "CompTIA recommends approximately 12 months of hands-on experience in an IT support specialist role "
                "for candidates preparing for the examinations. However, learners who are new to IT can begin "
                "developing the required knowledge through structured training and practical exercises."
            ),
            bullets=[
                "Have basic computer literacy",
                "Are comfortable using Windows or macOS",
                "Want to learn about computer hardware and software",
                "Are interested in networking fundamentals",
                "Want to understand operating systems and security",
                "Are willing to participate in practical troubleshooting activities",
            ],
            paragraphs=[
                "No previous professional IT certification is required to begin the training.",
            ],
        ),
        dict(
            eyebrow="Career Opportunities After CompTIA A+ Certification",
            eyebrow_class="g",
            intro="CompTIA A+ develops foundational knowledge relevant to entry-level IT support and technical service roles.",
            bullets=[
                "IT Support Specialist",
                "Helpdesk Technician",
                "Desktop Support Technician",
                "Technical Support Specialist",
                "Field Service Technician",
                "Computer Support Technician",
                "IT Service Desk Analyst",
                "Junior Systems Support Technician",
            ],
            paragraphs=[
                "Job requirements vary between employers. CompTIA A+ certification can demonstrate foundational IT knowledge, but practical experience and employer-specific skills also matter.",
            ],
        ),
        dict(
            eyebrow="What Is the Next Certification After CompTIA A+?",
            eyebrow_class="m",
            intro="CompTIA A+ provides a foundation for further development in IT infrastructure, networking and cybersecurity. Choose your next certification based on your career goals and the technical responsibilities you want to develop.",
            skill_groups=[
                ("CompTIA Network+", [
                    "Develop networking knowledge covering connectivity, network infrastructure, troubleshooting and network security.",
                ]),
                ("CompTIA Security+", [
                    "Build knowledge of cybersecurity concepts, threats, vulnerabilities, security architecture and operational security.",
                ]),
                ("Cisco CCNA", [
                    "Develop networking skills covering network fundamentals, IP connectivity, security fundamentals and automation.",
                ]),
                ("Microsoft Azure Fundamentals / AWS Cloud Practitioner", [
                    "Understand cloud computing concepts and foundational cloud services.",
                ]),
            ],
        ),
        dict(
            eyebrow="CompTIA A+ Training in Malaysia with Nexperts Academy",
            eyebrow_class="g",
            intro=(
                "Nexperts Academy provides instructor-led CompTIA A+ training for individuals and organisations in Malaysia. "
                "The six-day programme covers 48 hours of training across both Core 1 and Core 2 subject areas."
            ),
            paragraphs=[
                "Training includes structured instruction, practical hardware and networking exercises, operating system activities and IT support troubleshooting scenarios.",
                "The programme also provides examination preparation support through domain-focused practice and mock assessments.",
                "Contact Nexperts Academy to confirm the next course intake, training venue, lab arrangements, course fee and examination voucher inclusions.",
            ],
            skill_groups=[
                ("Classroom training", [
                    "Participate in instructor-led sessions and practical lab exercises at an available training location.",
                ]),
                ("Virtual training", [
                    "Attend scheduled instructor-led training remotely.",
                ]),
                ("Hybrid training", [
                    "Explore available arrangements combining classroom and virtual attendance.",
                ]),
            ],
        ),
        dict(
            eyebrow="CompTIA A+ Course Fees and Examination Costs in Malaysia",
            eyebrow_class="m",
            intro=(
                "The total cost of CompTIA A+ certification preparation depends on the training package, learning "
                "materials and examination voucher arrangements."
            ),
            bullets=[
                "CompTIA A+ Core 1 (220-1201)",
                "CompTIA A+ Core 2 (220-1202)",
            ],
            paragraphs=[
                "Candidates should confirm whether their selected Nexperts Academy package includes both examination vouchers or whether the vouchers must be purchased separately.",
                "Contact Nexperts Academy for the current Malaysia training fee, available payment options and an itemised breakdown of the course and examination costs.",
            ],
        ),
        dict(
            eyebrow="Start Your IT Career with CompTIA A+ Training",
            eyebrow_class="g",
            intro=(
                "Build your foundational IT support skills with CompTIA A+ certification training from Nexperts Academy in Malaysia."
            ),
            paragraphs=[
                "Learn computer hardware, networking, operating systems, security and troubleshooting through structured instructor-led training and practical learning activities.",
                "Prepare for both Core 1 (220-1201) and Core 2 (220-1202) with a programme designed to support your journey towards CompTIA A+ certification.",
                "Contact Nexperts Academy to discuss the next training intake, course fees, lab arrangements, delivery options and examination registration.",
            ],
        ),
    ],
    who_for=[
        ("🎓", "School and College Leavers", "Build a foundation in IT hardware, operating systems, networking and technical support."),
        ("🏫", "Diploma and Polytechnic Students", "Strengthen practical IT knowledge for ICT, computer science and technical programmes."),
        ("🔄", "Career Switchers", "Move into IT from non-technical backgrounds with structured hardware, networking and OS training."),
        ("🎧", "Helpdesk and IT Support Staff", "Formalise technical knowledge and prepare for CompTIA certification."),
        ("💻", "Desktop Support Technicians", "Install, configure, maintain and troubleshoot workplace computers."),
        ("🏢", "Corporate IT Teams", "Improve foundational technical support knowledge across employees and distributed IT support teams."),
    ],
    prereqs=[
        "No previous CompTIA certification required",
        "Basic computer literacy and comfort using Windows or macOS",
        "Willingness to participate in practical troubleshooting activities",
        "CompTIA recommends approximately 12 months of IT support experience, but beginners can start through structured training",
    ],
    prereqs_note="No previous professional IT certification is required to begin the training.",
    curriculum_eyebrow="What Will You Learn in CompTIA A+ Training?",
    curriculum_head=("Core 1 and Core 2.", "V15 examination domains."),
    curriculum_intro=(
        "The CompTIA A+ V15 certification consists of two examinations, each covering different technical subject areas. "
        "The training curriculum is organised around the official Core 1 and Core 2 domains."
    ),
    modules=[
        ("01", "Core 1 · Mobile Devices – 13%", [
            "Laptop and mobile device components",
            "Mobile device displays, batteries and storage",
            "Hardware replacement considerations",
            "Mobile device accessories and connectivity",
            "Bluetooth, NFC and wireless connections",
            "Wi-Fi and cellular connectivity",
            "Mobile device management fundamentals",
            "Mobile application and synchronisation support",
        ]),
        ("02", "Core 1 · Networking – 23%", [
            "TCP and UDP",
            "Common networking ports and protocols",
            "Wireless networking technologies and Wi-Fi standards",
            "Network services such as DNS and DHCP",
            "Routers, switches, access points and firewalls",
            "IPv4 and IPv6 addressing, subnet masks and default gateways",
            "Wired and wireless SOHO network configuration",
            "Networking tools and troubleshooting",
        ]),
        ("03", "Core 1 · Hardware – 25%", [
            "Motherboards and processors",
            "RAM types and characteristics",
            "HDD and SSD storage technologies",
            "SATA, NVMe and PCIe interfaces",
            "Computer power supplies and expansion cards",
            "Display components, cables and connectors",
            "Printers, multifunction devices and peripheral connectivity",
            "Hardware compatibility and configuration",
        ]),
        ("04", "Core 1 · Virtualization and Cloud Computing – 11%", [
            "Virtual machines and hypervisors",
            "Virtual desktop infrastructure",
            "Cloud computing concepts",
            "IaaS, PaaS and SaaS",
            "Public, private and hybrid cloud models",
            "Basic virtualisation configuration",
        ]),
        ("05", "Core 1 · Hardware and Network Troubleshooting – 28%", [
            "Display and peripheral issues",
            "Computer startup and boot problems",
            "Power, component, storage and memory troubleshooting",
            "Network connection and wireless connectivity issues",
            "Printer troubleshooting",
            "Hardware replacement and repair",
            "Identifying root causes and validating solutions",
            "Documenting troubleshooting outcomes",
        ]),
        ("06", "Core 2 · Operating Systems – 28%", [
            "Windows operating systems, including Windows 10 and Windows 11 coverage as specified by current objectives",
            "Linux, macOS and mobile operating systems",
            "Operating system installation and upgrades",
            "Windows administration tools and command-line utilities",
            "User accounts, permissions, file systems and storage management",
            "Application installation and cloud-based productivity tools",
            "Operating system troubleshooting",
        ]),
        ("07", "Core 2 · Security – 28%", [
            "Physical and logical security controls",
            "Authentication, multifactor authentication and identity and access management",
            "Password and account security",
            "Windows security settings and firewall configuration",
            "Encryption fundamentals",
            "Malware identification and prevention",
            "Social engineering awareness and data protection practices",
            "Secure configuration, endpoint protection and incident response fundamentals",
        ]),
        ("08", "Core 2 · Software Troubleshooting – 23%", [
            "Operating system troubleshooting",
            "Application performance and compatibility problems",
            "System stability and startup issues",
            "Software installation and configuration problems",
            "Common Windows errors",
            "Malware-related symptoms and remediation",
            "User account and permission problems",
            "Troubleshooting utilities and documenting software support activities",
        ]),
        ("09", "Core 2 · Operational Procedures – 21%", [
            "IT documentation and change management",
            "Backup and recovery procedures",
            "Safety and environmental considerations",
            "Professional communication and ticketing systems",
            "Asset management and incident escalation",
            "Remote support practices",
            "Security and data handling policies",
            "Customer service, user support and operational workflow management",
        ]),
    ],
    labs_eyebrow="Practical CompTIA A+ Labs and IT Support Activities",
    labs_head=("Hands-on support practice.", "Hardware to helpdesk."),
    labs_intro=(
        "The Nexperts Academy CompTIA A+ programme includes practical exercises that help learners apply technical "
        "concepts to real-world support situations. Confirm the exact lab set with enrolment."
    ),
    labs=[
        ("01", "Build a PC from Components", "Identify hardware components, install RAM and storage, connect motherboard components, install a power supply and complete initial system configuration.", "lt-recon", "Hardware"),
        ("02", "Diagnose and Replace a Failing Power Supply", "Check power connections, review symptoms, identify faulty components, use diagnostic methods and validate system operation.", "lt-defend", "Diagnostics"),
        ("03", "Configure a SOHO Network", "Configure routers and wireless access points, connect devices, check IP configuration and review basic network security settings.", "lt-recon", "Networking"),
        ("04", "Multi-Operating System Workstation", "Prepare installation media, install Windows, work with Linux, understand partitions and storage, and troubleshoot installation issues.", "lt-attack", "OS Install"),
        ("05", "Endpoint Security Configuration", "Review user access permissions, configure security settings, understand antivirus and firewall settings, and apply basic endpoint protection practices.", "lt-defend", "Security"),
        ("06", "Active Directory User Administration", "Create and manage user accounts, understand group membership and access permissions, and document support changes.", "lt-attack", "Identity"),
        ("07", "Cloud Endpoint Enrolment", "Understand device enrolment, review endpoint configuration policies, apply management settings and review device compliance.", "lt-recon", "Cloud Mgmt"),
        ("08", "Malware Triage and Remediation", "Identify suspicious behaviour, review malware symptoms, apply containment measures, follow remediation procedures and record investigation outcomes.", "lt-defend", "Defence"),
        ("09", "Helpdesk Support Ticket Resolution", "Review reported issues, prioritise requests, resolve common hardware and software problems, communicate with users and close tickets with documentation.", "lt-forensic", "Support Ops"),
    ],
    labs_footer="+ Confirm the exact lab set, materials and package inclusions with enrolment. Activities should use authorised scenarios and non-sensitive sample data.",
    exam_tab_label="Exam Info",
    exam_eyebrow="CompTIA A+ Certification Exam Details",
    exam_head=("Two examinations.", "Both Core 1 and Core 2 required."),
    exam_intro=(
        "The CompTIA A+ certification requires candidates to pass two separate examinations. Candidates must "
        "successfully pass both Core 1 and Core 2 to receive CompTIA A+ certification. Both examinations must be "
        "from the same certification series. Candidates cannot combine a previous Core 1 exam with a newer Core 2 "
        "exam to earn the V15 certification. Exam vouchers and registration arrangements should be confirmed with "
        "the training provider before enrolment."
    ),
    exam_main=dict(
        name="Core 1 (220-1201)",
        rows=[
            ("Certification series", "V15"),
            ("Maximum questions", "90"),
            ("Question types", "Multiple-choice and performance-based"),
            ("Exam duration", "90 minutes"),
            ("Passing score", "675 / 900"),
            ("Recommended experience", "12 months in an IT support specialist role"),
        ],
    ),
    exam_optional=dict(
        name="Core 2 (220-1202)",
        rows=[
            ("Certification series", "V15"),
            ("Maximum questions", "90"),
            ("Question types", "Multiple-choice and performance-based"),
            ("Exam duration", "90 minutes"),
            ("Passing score", "700 / 900"),
            ("Outcome", "CompTIA A+ awarded after both exams pass"),
            ("Recommended experience", "12 months in an IT support specialist role"),
        ],
    ),
    mock_title="Examination preparation",
    mock_programme=[
        ("01", "Core 1 domain practice", "Hardware, networking and troubleshooting revision with practice questions."),
        ("02", "Core 2 domain practice", "Operating systems, security, software troubleshooting and operational procedures."),
        ("03", "Timed mock assessments", "Build exam readiness for both Core examinations under timed conditions."),
    ],
    pass_tab_label="Exam Preparation",
    pass_rate=0,
    pass_head_html="Prepare with practical IT labs.<br><em>No pass-rate claims.</em>",
    pass_intro=(
        "We do not publish unverified pass rates for CompTIA A+. Outcomes depend on attendance, practical lab "
        "activities, examination preparation and performance on both Core examinations."
    ),
    pass_pills=["Instructor-led", "Core 1 + Core 2", "Practical labs", "Voucher to confirm"],
    pass_compare=[
        ("Theory-only exam prep", "Limited exposure to hardware assembly, networking, OS installs and helpdesk workflows."),
        ("Nexperts CompTIA A+ pathway", "Instructor-led training with practical IT support labs and structured examination preparation."),
    ],
    next_eyebrow="Your certification journey",
    next_head=("From A+ foundations", "to networking, security or cloud."),
    next_steps_intro=(
        "CompTIA A+ provides a foundation for further development. Possible next steps include Network+, Security+, "
        "CCNA or entry-level cloud certifications depending on your goals."
    ),
    next_steps=[
        ("You are here", "CompTIA A+", "Foundational IT support across hardware, OS, networking and security.", "Currently viewing →"),
        ("Also explore", "Network+ / Security+", "Networking depth or cybersecurity foundations.", "View →"),
        ("Also explore", "CCNA / Cloud fundamentals", "Vendor networking or cloud entry credentials.", "Browse →"),
    ],
    path_name="IT support foundation",
    path_chips=[("Computer literacy", "prev"), ("CompTIA A+", "you"), ("Network+ / Security+", "next")],
    salary_html=(
        "Job requirements vary between employers. CompTIA A+ certification can demonstrate foundational IT knowledge, "
        "but practical experience and employer-specific skills also matter."
    ),
    reviews_eyebrow="Learner feedback",
    reviews_head=("Reviews", "coming soon."),
    reviews_summary=("—", 0, 0, 0, 0),
    reviews=[
        ("★★★★★", "Verified CompTIA A+ participant testimonials will appear here after the first soft-claim cohorts.", "rav-b", "NX", "Nexperts", "Academy", "✓ Pending"),
    ],
    price="Enquire",
    price_orig="",
    price_save="",
    price_note=(
        "Training fees confirmed at enrolment · CompTIA exam vouchers confirmed separately · "
        "Confirm whether both Core vouchers are included in the selected package"
    ),
    sidebar_meta=[
        ("Duration", "6 days / 48 hours"),
        ("Next intake", "Contact for confirmed schedule"),
        ("Format", "Instructor-led with practical lab activities"),
        ("Delivery", "Classroom · Virtual · Hybrid"),
        ("Level", "Foundation"),
        ("Language", "English (BM support subject to confirmation)"),
        ("Cert body", "CompTIA"),
        ("Exam", '<span class="smeta-badge">Voucher to confirm</span>'),
    ],
    whats_included=[
        "Instructor-led CompTIA A+ Core 1 and Core 2 coverage",
        "Practical hardware, networking, OS and IT support lab activities",
        "Domain-focused practice and mock assessment support",
        "Classroom, virtual and hybrid delivery options",
        "Guidance on examination registration for 220-1201 and 220-1202",
        "Confirm whether both examination vouchers are included in the selected package",
    ],
    verify_items=[
        "Official CompTIA A+ certification is awarded by CompTIA upon passing both required examinations",
        "Training completion is distinct from certification",
        "Confirm course fee, lab access and exam-voucher arrangements before enrolment",
    ],
    guarantee_text=(
        "Attend sessions and complete guided lab activities — we support your examination preparation plan. "
        "Exam booking and vouchers are confirmed separately."
    ),
    faqs=[
        (
            "What is CompTIA A+ certification?",
            "CompTIA A+ is an entry-level IT certification that validates knowledge of computer hardware, networking, operating systems, security and troubleshooting. It is designed for individuals preparing for IT support and technical support roles.",
        ),
        (
            "Is CompTIA A+ suitable for beginners?",
            "Yes. CompTIA A+ is suitable for beginners, school leavers, diploma students and career switchers who want to develop foundational IT knowledge. No previous CompTIA certification is required.",
        ),
        (
            "What is the current CompTIA A+ exam version?",
            "The current certification series is V15. Candidates must pass Core 1 (220-1201) and Core 2 (220-1202) to obtain the CompTIA A+ certification.",
        ),
        (
            "How many exams are required for CompTIA A+?",
            "Two examinations are required: Core 1 (220-1201) and Core 2 (220-1202). Candidates must pass both examinations from the same version.",
        ),
        (
            "What is the difference between CompTIA A+ Core 1 and Core 2?",
            "Core 1 focuses on mobile devices, networking, hardware, virtualisation, cloud computing and hardware and network troubleshooting. Core 2 focuses on operating systems, security, software troubleshooting and operational procedures.",
        ),
        (
            "What are the CompTIA A+ exam passing scores?",
            "The Core 1 passing score is 675 on a scale of 100–900. The Core 2 passing score is 700 on the same scale.",
        ),
        (
            "How long is each CompTIA A+ examination?",
            "Both Core 1 and Core 2 have a maximum of 90 questions and an examination duration of 90 minutes. The exams include multiple-choice and performance-based questions.",
        ),
        (
            "What are the prerequisites for CompTIA A+ certification?",
            "There are no mandatory previous certification requirements. However, CompTIA recommends 12 months of hands-on experience in an IT support specialist role.",
        ),
        (
            "How much does CompTIA A+ training cost in Malaysia?",
            "The training fee depends on the selected programme, learning resources, lab arrangements and examination voucher inclusions. Contact Nexperts Academy for the current Malaysia course fee and an itemised package breakdown.",
        ),
        (
            "How much does the CompTIA A+ examination cost?",
            "CompTIA A+ requires two separate exam registrations, one for Core 1 and another for Core 2. The total examination cost depends on the applicable regional voucher price and any eligible discounts. Confirm the latest Malaysian pricing through CompTIA or the authorised examination provider.",
        ),
        (
            "Does the Nexperts Academy course include both exam vouchers?",
            "Exam voucher arrangements depend on the confirmed course package. Contact the Nexperts Academy team to verify whether both the 220-1201 and 220-1202 examination vouchers are included.",
        ),
        (
            "Can I study CompTIA A+ online in Malaysia?",
            "Yes. Nexperts Academy lists classroom, virtual and hybrid training options. Contact the team to confirm the schedule and delivery format of the next available intake.",
        ),
        (
            "What jobs can I get after CompTIA A+ certification?",
            "Relevant entry-level roles include IT Support Specialist, Helpdesk Technician, Desktop Support Technician, Technical Support Specialist and Field Service Technician. Actual employment requirements vary by organisation.",
        ),
        (
            "What certification should I take after CompTIA A+?",
            "Candidates can consider CompTIA Network+, CompTIA Security+, Cisco CCNA or entry-level cloud certifications based on their intended career direction.",
        ),
        (
            "Is CompTIA A+ recognised internationally?",
            "CompTIA A+ is an internationally offered certification for foundational IT support skills. Its relevance to a particular job depends on the employer's requirements, the role and the candidate's practical experience.",
        ),
        (
            "Where can I attend CompTIA A+ training in Malaysia?",
            "Nexperts Academy offers CompTIA A+ training with classroom, virtual and hybrid delivery options. Contact the academy to confirm the current classroom location, schedule and course availability.",
        ),
    ],
    faq_head=("CompTIA A+", "FAQs."),
))

# 2. CompTIA Network+
BATCH.append(dict(
    slug="comptia-network-plus",
    title="CompTIA Network+",
    title_html='CompTIA Network+<br><em>N10-009</em>',
    vendor_short="CompTIA", watermark="N+", crumb_vendor="CompTIA",
    subtitle="The vendor-neutral networking credential. OSI, IP, routing, switching, wireless, virtualisation and network security \u2014 the language of every enterprise IT environment.",
    badges=[("cb-vendor","CompTIA Authorized"),("cb-level","Foundation \u00b7 Intermediate"),("cb-new","N10-009 \u00b7 2026"),("cb-hot","Pre-CCNA Favourite")],
    hero_meta=common_meta("5 days / 40 hrs","Instructor-Led + Cisco Sims","On-site \u00b7 Virtual \u00b7 Hybrid",96,"19 May 2026"),
    hero_img=HERO_IMG,
    quick_wins=[
        ("\U0001F310","Master OSI & TCP/IP","Apply the seven-layer model to real troubleshooting workflows"),
        ("\U0001F4E1","Wireless & SD-WAN","Modern wireless, MIMO, beamforming and SD-WAN essentials"),
        ("\U0001F512","Network security baked in","Zero trust, NAC, IDS/IPS, secure VPN \u2014 the 2026 N10-009 priority"),
        ("\U0001F6E0\uFE0F","Vendor-agnostic skills","Skills carry across Cisco, HPE, Aruba, MikroTik, Juniper environments")],
    overview_eyebrow="What this course is",
    overview_head=("Networking is","the nervous system of IT."),
    overview_p1="Network+ proves you can design, configure and troubleshoot wired and wireless networks regardless of vendor. It's the credential most often paired with A+ to step into real network and infrastructure roles.",
    overview_p2="At Nexperts, Network+ is taught in front of an actual rack \u2014 Cisco switches, Aruba access points, a pfSense firewall and a Juniper edge router. You learn the protocol fundamentals on the whiteboard, then walk over to the rack and prove them.",
    overview_quote="You cannot troubleshoot networks from a slide deck. You troubleshoot them from a console, a packet capture and a clear head.",
    overview_p3="The N10-009 update doubles down on cloud-edge networking, SD-WAN, IPv6 and zero-trust segmentation \u2014 the things you'll actually configure in your first network role.",
    who_for=[
        ("\U0001F4E1","A+ holders","The natural next step. A+ taught you the device. Network+ teaches you how devices talk."),
        ("\U0001F6E1\uFE0F","Aspiring SOC analysts","Almost every SOC alert traces back to a network event. Network+ gives you the literacy to read them."),
        ("\u2601\uFE0F","Junior cloud engineers","VPCs, subnets, route tables \u2014 cloud networking is networking. Get the foundations right first."),
        ("\U0001F527","NOC / desktop staff","Move out of L1 by demonstrating you understand the wire, not just the device."),
        ("\U0001F4DA","Pre-CCNA learners","Network+ is the gentlest lead-in to CCNA. Vendor-neutral first, Cisco-specific later."),
        ("\U0001F3E2","Corporate IT generalists","Sysadmins, helpdesk leads \u2014 Network+ broadens your toolkit and makes you a better escalation.")],
    prereqs=[
        "CompTIA A+ or equivalent foundational IT knowledge",
        "Comfortable with Windows command line basics",
        "Understanding of IP addressing at a conceptual level",
        "9\u201312 months of general IT experience recommended"],
    prereqs_note="Don't have A+? Ask us about our A+ \u2192 Network+ pathway bundle.",
    curriculum_eyebrow="Course Curriculum",
    curriculum_head=("Five domains.","Every layer of the stack."),
    curriculum_intro="N10-009 is organised into five domains \u2014 Networking Fundamentals, Implementations, Operations, Security and Troubleshooting. We deliver them in the order you'll actually use them on the job.",
    modules=[
        ("01","Networking Fundamentals",[
            "OSI and TCP/IP models \u2014 practical mapping",
            "IPv4 and IPv6 addressing and subnetting",
            "Ports, protocols and common services",
            "Network topologies and architectures",
            "Cable standards \u2014 Cat6A, fibre, MPO/MTP",
            "Lab: Subnet a /16 into 256 useable /24s"]),
        ("02","Network Implementations",[
            "Switch configuration \u2014 VLANs, trunks, STP",
            "Router configuration \u2014 static and dynamic routing",
            "OSPF, EIGRP and BGP fundamentals",
            "Wireless \u2014 802.11ax, controller-based deployment",
            "Network access control (NAC) and 802.1X",
            "Lab: Build a multi-VLAN office on a real switch stack"]),
        ("03","Network Operations",[
            "Documentation \u2014 diagrams, IP plans, runbooks",
            "Change management and maintenance windows",
            "SNMP, syslog and centralised monitoring",
            "Performance metrics \u2014 latency, jitter, packet loss",
            "QoS markings \u2014 DSCP, CoS, queueing",
            "Lab: Build a monitoring stack with Zabbix"]),
        ("04","Network Security",[
            "Common attacks \u2014 DDoS, ARP spoofing, VLAN hopping",
            "Firewalls \u2014 stateful, NGFW, IPS/IDS",
            "VPN technologies \u2014 IPsec, SSL, WireGuard",
            "Zero trust networking principles",
            "Network segmentation and microsegmentation",
            "Lab: Implement a zero-trust segment with NGFW + 802.1X"]),
        ("05","Network Troubleshooting",[
            "Structured troubleshooting methodology",
            "Layer-by-layer fault isolation",
            "Tools \u2014 ping, traceroute, tcpdump, Wireshark",
            "Cable certification and continuity testing",
            "Common scenarios \u2014 slow apps, intermittent loss",
            "Lab: 60-minute fault isolation under timed pressure"])],
    labs_eyebrow="Hands-On Lab Stack",
    labs_head=("40+ labs.","On a real rack."),
    labs_intro="The Nexperts Network+ rack is two Cisco Catalyst switches, a pair of Cisco ISR routers, an Aruba controller with three APs, a pfSense firewall and a Linux jumphost.",
    labs=[
        ("01","Subnet Design Sprint","Receive a network spec. Design IP, VLAN and routing in 45 minutes.","lt-recon","Design"),
        ("02","Multi-VLAN Switching","Configure 4 VLANs across two switches with trunking and inter-VLAN routing.","lt-attack","Switching"),
        ("03","OSPF Multi-Area Lab","Build a 3-area OSPF topology. Tune metrics. Force convergence under failure.","lt-attack","Routing"),
        ("04","Wireless Site Deployment","Survey a controlled space. Place 3 APs. Configure controller. Validate with a heatmap.","lt-recon","Wireless"),
        ("05","Wireshark Detective","Receive a 50MB pcap. Within 30 minutes \u2014 identify the attacker and impacted host.","lt-forensic","Forensics"),
        ("06","Zero-Trust Segment","Build a microsegmented design with NGFW + 802.1X. Validate denied flows.","lt-defend","Security"),
        ("07","VPN Site-to-Site","Configure IPsec between two pfSense edges. Bring up dynamic routing across the tunnel.","lt-defend","VPN"),
        ("08","QoS Under Load","Saturate a link. Apply DSCP-based QoS for voice. Verify protected latency under congestion.","lt-attack","QoS"),
        ("09","Outage Simulation","An entire floor is offline. You have 45 minutes, console access and one cable tester. Restore.","lt-defend","Ops")],
    labs_footer="+ 31 additional bench tasks. Pre-built capture libraries to take home.",
    exam_eyebrow="Exam Information",
    exam_head=("One exam.","Heavy on PBQs."),
    exam_intro="Network+ N10-009 is a single 90-minute exam, but it's loaded with performance-based questions \u2014 drag-drop, simulator, configuration. Most candidates fail not on theory, but on PBQ time pressure.",
    exam_main=dict(name="Network+ N10-009 Exam",rows=[
        ("Questions","Max 90 (MC + performance-based)"),
        ("Duration","90 minutes"),
        ("Passing score",'<span class="pass-highlight">720 / 900</span>'),
        ("Format","Pearson VUE / Online"),
        ("Validity","3 years (CE renewal)"),
        ("Industry avg pass rate",'<span class="fail-note">~70% first attempt</span>'),
        ("Nexperts pass rate",'<span class="pass-highlight">96% first attempt</span>')]),
    exam_optional=dict(name="Performance-Based Question Coaching",rows=[
        ("Item count","5\u20136 PBQs per exam"),
        ("Item type","Drag-drop, simulator, fill-in"),
        ("Score weighting","PBQs are heavily weighted"),
        ("Coaching","Dedicated 4-hour PBQ workshop"),
        ("Strategy","Time-box PBQs to 5 minutes each"),
        ("Outcome","PBQ score uplift averages +18%"),
        ("Walkthrough","Past PBQ archive \u2014 anonymised")]),
    mock_title="Our 3-Mock Programme",
    mock_programme=[
        ("01","Diagnostic Mock","End of week 1. Pure-MCQ to map weak domains. Average score: 61%."),
        ("02","PBQ-Heavy Mock","Mid-course. PBQ-only practice \u2014 drag-drop, simulator, configuration. Average score: 73%."),
        ("03","Final Clearance","Full N10-009 timed simulation. 82%+ before we book. Average score: 86%.")],
    pass_rate=96,
    pass_head_html='96% of our Network+ candidates<br>pass <em>on first attempt.</em>',
    pass_intro="The global N10-009 first-attempt rate hovers around 70%. Our 96% comes from a real lab rack, dedicated PBQ coaching, and an instructor who has run network operations for two regional banks for the past 14 years.",
    pass_pills=["Real rack labs","PBQ coaching workshop","96% first attempt","Wireshark capture library"],
    pass_compare=[
        ("Industry average: ~70%","Most candidates fail Network+ at the PBQs. They studied the theory, but they've never actually sub-netted a /22 under five minutes of pressure."),
        ("Nexperts: 96%","We dedicate four hours just to PBQs. We force speed. We force accuracy. We don't book the exam until you can demolish a PBQ in under five minutes.")],
    next_eyebrow="Your Certification Journey",
    next_head=("Network+ unlocks","two big paths."),
    next_steps_intro="Network+ opens networking, security and cloud paths simultaneously. Most learners use it as a stepping stone into either Cisco CCNA or directly into Security+.",
    next_steps=[
        ("Before this","CompTIA A+","If you don't already work in IT, A+ provides the device and OS fluency Network+ assumes you have.","View A+ \u2192"),
        ("You are here","Network+ N10-009","Vendor-neutral networking expert. You can design, build and troubleshoot enterprise networks on Cisco, Aruba, Juniper or any modern vendor.","Currently viewing \u2192"),
        ("Recommended next","CCNA or Security+","CCNA goes deeper into Cisco. Security+ pivots into cybersecurity. Both are excellent moves from Network+.","View CCNA \u2192")],
    path_name="networking \u2192 infrastructure",
    path_chips=[("CompTIA A+","prev"),("Network+","you"),("Security+ / CCNA","next"),("CySA+ / CCNP","prev"),("CISSP","prev")],
    salary_html='Expected salary range after Network+: <strong style="color:#86efac">RM 3,500 \u2013 RM 6,500/month</strong> for junior network and infrastructure roles in Malaysian enterprises.',
    reviews_eyebrow="Student Reviews",
    reviews_head=("What our Network+","graduates say."),
    reviews_summary=("4.8",84,13,3,156),
    reviews=[
        ("\u2605\u2605\u2605\u2605\u2605","The 50MB pcap forensics lab broke me on day three and rebuilt me by day five. By the time I sat the exam, every PBQ felt like a familiar lab task. Scored 832.","rav-b","PV","Pavithra Vairavan","Network Engineer \u00b7 CelcomDigi","\u2713 Passed first attempt \u00b7 832 / 720"),
        ("\u2605\u2605\u2605\u2605\u2605","I had been pushed up from helpdesk into network ops without certification. Network+ formalised the gaps and now I'm leading change windows. Salary rose 18% within four months.","rav-m","ZF","Zafrul Faiz","Network Operations \u00b7 CIMB Group","\u2713 Passed first attempt \u00b7 768 / 720"),
        ("\u2605\u2605\u2605\u2605\u2605","OSPF was my Achilles heel. The instructor sat me down with a console and a hand-drawn topology and refused to leave until I could build it from memory.","rav-g","DK","Dineshkumar Krishnan","Junior Engineer \u00b7 TM Wholesale","\u2713 Passed first attempt \u00b7 805 / 720"),
        ("\u2605\u2605\u2605\u2605","The Wireshark module was the highlight. I now use packet captures in my actual job at least twice a week. The course paid for itself in the first month.","rav-a","JN","Jia Ning Lim","IT Support Lead \u00b7 Hong Leong","\u2713 Passed first attempt \u00b7 781 / 720")],
    price="RM 2,900", price_orig="RM 3,500", price_save="Save 17%",
    price_note="Per person \u00b7 Includes Pearson VUE voucher, rack-time, courseware",
    sidebar_meta=[
        ("Duration","5 days / 40 hrs"),
        ("Next intake","19 May 2026"),
        ("Format","On-site (rack lab)"),
        ("Level","Foundation\u2013Intermediate"),
        ("Language","English \u00b7 BM available"),
        ("Cert body","CompTIA"),
        ("Exam",'<span class="smeta-badge">Included</span>')],
    whats_included=[
        "CompTIA official courseware (digital + PDF)",
        "Pearson VUE voucher (N10-009)",
        "Rack-time access on real Cisco / Aruba / pfSense gear",
        "3 full timed mock exams",
        "Dedicated 4-hour PBQ workshop",
        "Wireshark capture library (40 captures)",
        "Post-course instructor access (30 days)",
        "Digital badge via CompTIA Marketplace"],
    verify_items=[
        "Verifiable on CompTIA Marketplace",
        "Digital badge via Credly",
        "ANSI / ISO 17024 accredited",
        "LinkedIn certificate integration"],
    guarantee_text="Follow our programme and clear the mock threshold before booking. Dedicated exam coaching and instructor support included.",
))

# 3. CompTIA Security+
BATCH.append(dict(
    slug="comptia-security-plus",
    seo_title="Best CompTIA Security+ Certification Training in Malaysia (SY0-701)",
    seo_description="Join CompTIA Security+ (SY0-701) certification training in Malaysia. Hands-on labs, mock exams, and expert-led cybersecurity training. Exam fee not included. Learn Security+ and get certified.",
    seo_keywords="CompTIA Security+, SY0-701, Security+ certification Malaysia, cybersecurity training, SOC analyst certification, Security+ exam voucher, PBQ workshop",
    canonical_path="/courses/comptia-security-plus",
    schema_markup=schema_markup_for_slug("comptia-security-plus"),
    title="CompTIA Security+",
    title_html='CompTIA Security+ Certification Training<br><em>in Malaysia (SY0-701)</em>',
    vendor_short="CompTIA", watermark="S+", crumb_vendor="CompTIA",
    subtitle="Join CompTIA Security+ (SY0-701) certification training in Malaysia \u2014 hands-on cybersecurity labs, mock exams and instructor-led preparation for the global Security+ credential.",
    badges=[("cb-vendor","CompTIA Authorized"),("cb-level","Intermediate"),("cb-new","SY0-701 \u00b7 2026"),("cb-hot","DoD 8570 / 8140")],
    hero_meta=common_meta("5 days / 40 hrs","Instructor-Led + Range Labs","On-site \u00b7 Virtual \u00b7 Hybrid",97,"26 May 2026"),
    hero_img=HERO_IMG,
    quick_wins=[
        ("\U0001F6E1\uFE0F","Speak the language of security","5 domains, 25 objectives \u2014 fluency every security role expects"),
        ("\u2694\uFE0F","Threat / attack / vulnerability","Walk in cold to a SOC alert and know exactly what is happening"),
        ("\U0001F3DB\uFE0F","Governance, risk & compliance","PDPA, ISO 27001, NIST CSF \u2014 applied to the Malaysian context"),
        ("\U0001F916","Zero-trust & cloud-native","Modern architecture, IAM, SASE and edge \u2014 the SY0-701 priority")],
    overview_eyebrow="CompTIA Security+ SY0-701",
    overview_head=("Certification training", "in Malaysia."),
    overview_p1="Build a career in cybersecurity with CompTIA Security+ (SY0-701) certification training in Malaysia. This instructor-led programme prepares you for the globally recognised Security+ exam with hands-on labs, mock exams, PBQ workshops. Exam voucher / exam fee is not included in the course fee.",
    overview_p2="At Nexperts Academy, we teach Security+ from the perspective of someone who actually responds to incidents \u2014 not someone who has only read about them. Our instructor has led IR engagements across Malaysian financial institutions for over a decade.",
    overview_quote="You don't pass Security+ by memorising terms. You pass it by recognising the patterns of an attack the second the alert fires.",
    overview_p3="The SY0-701 exam focuses on cloud security, zero trust architecture, automation, governance and modern cyber threats \u2014 making it highly relevant for today's security workforce in Malaysia and globally.",
    who_for=[
        ("\U0001F6E1\uFE0F","Aspiring SOC analysts","Security+ is the fastest path into a SOC role in a Malaysian bank or MNC."),
        ("\U0001F310","Network+ holders","Pivot directly from networking into security with a credential that proves the transition."),
        ("\u2601\uFE0F","Cloud engineers","Modern cloud roles increasingly require security baseline. Security+ delivers it."),
        ("\U0001F3DB\uFE0F","GRC and audit professionals","Need to understand technical controls behind the policies you write."),
        ("\U0001F393","ICT students","Final-year and fresh graduates \u2014 Security+ pairs with your degree for a strong first cybersecurity job."),
        ("\U0001F504","Career switchers","Coming from non-security IT roles. Security+ is the bridge into the cybersecurity profession.")],
    prereqs=[
        "Network+ or equivalent networking knowledge (TCP/IP fluency)",
        "2 years of general IT experience recommended",
        "Comfortable with Windows and Linux command lines",
        "Understanding of basic system administration"],
    prereqs_note="No Network+? Ask us about our combined Network+ \u2192 Security+ track.",
    overview_sections_after_who=[
        {
            "eyebrow": "What is CompTIA Security+ Certification?",
            "eyebrow_class": "m",
            "paragraphs": [
                "CompTIA Security+ is a globally recognized cybersecurity certification designed for IT professionals who want to build a career in information security, SOC operations, risk management, cloud security, and network defense.",
                "The Security+ certification validates practical skills in threats, attacks, and vulnerabilities; security architecture and design; identity and access management (IAM); risk management and compliance; security operations and incident response; and cloud and hybrid environment security.",
                "Security+ is often considered the first cybersecurity certification for professionals entering the cybersecurity industry. Many employers in Malaysia use CompTIA Security+ certification as a benchmark when hiring SOC Analysts, Security Engineers, Cybersecurity Specialists, and IT Security Administrators.",
                "The latest SY0-701 version focuses heavily on cloud security, zero trust architecture, automation, governance, and modern cyber threats, making it highly relevant for today's security workforce."],
        },
        {
            "eyebrow": "Why Choose CompTIA Security+ Training in Malaysia?",
            "paragraphs": [
                "Cybersecurity demand continues to grow across Malaysia as organizations strengthen their defenses against ransomware, phishing attacks, insider threats, and cloud security risks.",
                "By completing CompTIA Security+ training in Malaysia, you gain practical knowledge that can be applied immediately in Security Operations Centers (SOC), banking and financial services, government agencies, managed security service providers (MSSPs), cloud and infrastructure teams, and risk and compliance departments."],
            "footer": "At Nexperts Academy, students learn through instructor-led sessions, hands-on cybersecurity labs, simulated attack scenarios, and exam-focused workshops designed to prepare candidates for the SY0-701 certification exam.",
        },
        {
            "eyebrow": "CompTIA Security+ Certification Cost in Malaysia",
            "intro": 'One of the most common questions students ask is: "How much does CompTIA Security+ certification cost in Malaysia?" The total cost typically depends on training provider, course materials, lab access, practice exams, and the separate exam voucher / exam fee.',
            "subtitle": "What's included at Nexperts Academy",
            "bullets": [
                "Official CompTIA courseware",
                "Hands-on cybersecurity labs",
                "Practice tests and mock exams",
                "Dedicated PBQ workshops",
                "Post-course instructor support",
                "Exam fee not included — arrange separately"],
            "footer": "Training prepares you for certification; the CompTIA exam voucher / exam fee is not included in the course fee.",
        },
        {
            "eyebrow": "How Long Does It Take to Get a CompTIA Security+ Certification?",
            "paragraphs": [
                "Most professionals can prepare for and complete the CompTIA Security+ certification within a few weeks depending on their background."],
            "bullets": [
                "5 days of instructor-led training",
                "40 instructor-led hours",
                "Hands-on lab sessions",
                "Practical security exercises"],
            "footer": "Candidates with networking knowledge or previous IT experience typically find Security+ to be one of the fastest pathways into cybersecurity.",
        },
        {
            "eyebrow": "Is CompTIA Security+ Certification Worth It?",
            "paragraphs": [
                "Yes. CompTIA Security+ is one of the most valuable entry-level cybersecurity certifications available today."],
            "bullets": [
                "Globally recognized certification",
                "Employer-recognized cybersecurity credential",
                "DoD 8570 and 8140 compliance",
                "Foundation for advanced certifications",
                "Increased cybersecurity job opportunities",
                "Stronger understanding of modern cyber threats"],
            "footer": "Many professionals use Security+ as a stepping stone toward advanced certifications such as CySA+, PenTest+, SecurityX, CISSP, and cloud security certifications.",
        },
        {
            "eyebrow": "How to Get CompTIA Security+ Certified",
            "bullets": [
                "Learn Security+ concepts and SY0-701 exam objectives",
                "Complete hands-on cybersecurity labs",
                "Practice with mock exams and PBQs",
                "Schedule the SY0-701 exam through Pearson VUE",
                "Pass the Security+ certification exam",
                "Earn your globally recognized CompTIA Security+ credential"],
            "footer": "At Nexperts Academy, we guide students through each step from enrollment to certification success.",
        }],
    curriculum_eyebrow="Course Curriculum",
    curriculum_head=("Five SY0-701 domains.","The full security stack."),
    curriculum_intro="SY0-701 is structured into five weighted domains aligned with the official CompTIA exam objectives: General Security Concepts (12%), Threats, Vulnerabilities, and Mitigations (22%), Security Architecture (18%), Security Operations (28%), and Security Program Management and Oversight (20%).",
    modules=[
        ("01","General Security Concepts (12%)",[
            "CIA triad, non-repudiation and AAA (authentication, authorization, accounting)",
            "Security control types \u2014 preventive, detective, corrective, compensating, directive",
            "Zero trust architecture \u2014 control plane, data plane, policy enforcement",
            "Change management processes and security impact",
            "Cryptography \u2014 symmetric, asymmetric, hashing and PKI",
            "Deception technology \u2014 honeypots, honeynets and honeytokens",
            "Lab: Build a CA hierarchy and issue certificates"]),
        ("02","Threats, Vulnerabilities & Mitigations (22%)",[
            "Threat actor types, motivations and attack surfaces",
            "Threat vectors \u2014 phishing, social engineering, supply chain, IoT",
            "Malware families, password attacks and malicious activity indicators",
            "Application and cloud-specific vulnerabilities",
            "Vulnerability scanning, prioritisation and patch management",
            "Mitigation techniques \u2014 segmentation, hardening, isolation",
            "Lab: Run a Nessus scan and prioritise findings via CVSS"]),
        ("03","Security Architecture (18%)",[
            "Enterprise infrastructure and architecture models",
            "Network segmentation, DMZ, VLANs and secure design",
            "Cloud and hybrid security \u2014 IaaS, PaaS, SaaS responsibilities",
            "Data protection \u2014 DLP, tokenisation, masking and encryption",
            "Resilience and recovery \u2014 RPO, RTO, backups and continuity",
            "Secure application development fundamentals",
            "Lab: Design a zero-trust network for a 200-user firm"]),
        ("04","Security Operations (28%)",[
            "Asset management and secure computing resource hardening",
            "Vulnerability management lifecycle and remediation",
            "Security monitoring, alerting and SIEM concepts",
            "Identity and access management (IAM) implementation",
            "Incident response phases \u2014 NIST 800-61 model",
            "Digital forensics, threat hunting and EDR",
            "Automation, orchestration and SOAR fundamentals",
            "Lab: Triage a simulated phishing-to-ransomware incident"]),
        ("05","Security Program Management & Oversight (20%)",[
            "Governance, risk and compliance (GRC) frameworks",
            "ISO 27001, NIST CSF, PCI-DSS and audit processes",
            "Malaysian context \u2014 PDPA, BNM RMiT, MyDigital",
            "Risk management \u2014 qualitative and quantitative analysis",
            "Third-party risk, supply chain and security awareness",
            "Privacy, data protection and oversight activities",
            "Lab: Build a Security+ aligned policy and gap assessment pack"])],
    labs_eyebrow="Hands-On Range",
    labs_head=("40 range exercises.","Live attack and defence."),
    labs_intro="The Nexperts Security+ range is hosted on a dedicated Proxmox cluster \u2014 vulnerable Windows AD, a Linux web stack with deliberate flaws, a Splunk-fed SIEM and a Caldera red-team controller.",
    labs=[
        ("01","PKI Build & CA Hierarchy","Build a two-tier CA. Issue user, server and code-signing certificates.","lt-defend","Crypto"),
        ("02","Phishing-to-Foothold Trace","Receive a phishing email + memory dump. Identify the dropper, the C2 and the foothold.","lt-forensic","Detection"),
        ("03","Vulnerability Triage Sprint","Receive 240 raw findings. Prioritise via CVSS + business context in 30 minutes.","lt-recon","Vuln Mgmt"),
        ("04","Zero-Trust Design Workshop","Take a flat 200-user network. Re-architect to zero trust on a whiteboard.","lt-defend","Architecture"),
        ("05","Splunk Detection Engineering","Write 5 detection rules for common attacks. Tune them to <5% false-positive on the live feed.","lt-defend","SOC"),
        ("06","Ransomware IR Drill","60 minutes. A live encryption event. Identify entry, contain spread, preserve forensic evidence.","lt-forensic","IR"),
        ("07","Web App Attack Recognition","Replay 30 attack signatures against a vulnerable app. Recognise OWASP Top 10 from logs.","lt-attack","AppSec"),
        ("08","ISO 27001 Gap Assessment","Take a fictional Malaysian SME. Run a 5-control gap assessment. Write the executive summary.","lt-recon","GRC"),
        ("09","BNM RMiT Mapping","Map Security+ controls to BNM Risk Management in Tech. Identify the 3 you'd prioritise.","lt-defend","Compliance")],
    labs_footer="+ 31 additional range tasks. Range access for 60 days post-course.",
    exam_eyebrow="Exam Information",
    exam_head=("One exam.","Modern, performance-based."),
    exam_intro="Security+ SY0-701 is heavy on scenario items and PBQs that simulate SIEM dashboards, partial configs and incident timelines. Theory alone won't pass it. Pattern recognition will.",
    exam_main=dict(name="Security+ SY0-701 Exam",rows=[
        ("Questions","Max 90 (MC + performance-based)"),
        ("Duration","90 minutes"),
        ("Passing score",'<span class="pass-highlight">750 / 900</span>'),
        ("Format","Pearson VUE / Online"),
        ("Validity","3 years (CE renewal)"),
        ("Industry avg pass rate",'<span class="fail-note">~70% first attempt</span>'),
        ("Nexperts pass rate",'<span class="pass-highlight">97% first attempt</span>')]),
    exam_optional=dict(name="DoD 8570 / 8140 Recognition",rows=[
        ("Approved baseline","IAT Level 2, IAM Level 1"),
        ("MNC alignment","Used by US-affiliated MNCs in MY"),
        ("Banking","Listed in Bank Negara security baselines"),
        ("Government","Recognised by MAMPU and CyberSecurity Malaysia"),
        ("Voucher","Exam fee not included — arrange separately"),
        ("Renewal","CompTIA CE programme \u2014 50 CEUs in 3 years"),
        ("Stacks with","CySA+, CASP, PenTest+, CISSP")]),
    mock_title="Our 3-Mock Programme",
    mock_programme=[
        ("01","Diagnostic Mock","End of day 2. Pinpoints weak domains. Average score: 64%."),
        ("02","PBQ-Focus Mock","Mid-course. Performance-based items only. Average score: 76%."),
        ("03","Final Clearance","Full SY0-701 timed simulation. 85%+ before booking. Average score: 89%.")],
    pass_rate=97,
    pass_head_html='97% of our Security+ students<br>pass <em>on their first attempt.</em>',
    pass_intro="Global Security+ first-attempt rates hover near 70%. We deliver 97% \u2014 through 40 live-range exercises, three timed mocks with PBQ coaching, and instructors who have run real IR engagements for Malaysian banks, telecoms and energy companies.",
    pass_pills=["Live range labs","PBQ workshop","97% first attempt","85% mock gate"],
    pass_compare=[
        ("Industry average: ~70%","Most Security+ candidates pass the multi-choice items but stall on PBQs that require interpreting a SIEM dashboard or a partial config under time pressure."),
        ("Nexperts: 97%","We dedicate a full day to PBQ patterns. We hard-gate on a clearance mock at 85%. And we run live attack-defence scenarios so the patterns are familiar long before exam day.")],
    next_eyebrow="Your Certification Journey",
    next_head=("Security+ is","the cybersecurity entry."),
    next_steps_intro="Security+ is the cybersecurity entry point. From here you specialise \u2014 into SOC operations with CySA+, into offensive security with CEH/PenTest+, or into management with CISM/CISSP.",
    next_steps=[
        ("Before this","Network+ or A+","Network fluency is the prerequisite. Without it, Security+ feels abstract.","View Network+ \u2192"),
        ("You are here","Security+ SY0-701","Cybersecurity baseline. Globally recognised. DoD 8570/8140 approved. Most-requested by Malaysian employers.","Currently viewing \u2192"),
        ("Recommended next","CySA+ or CEH","CySA+ goes deeper into SOC and detection. CEH goes offensive. Both are excellent next-step certifications.","View CySA+ \u2192")],
    path_name="cybersecurity",
    path_chips=[("CompTIA A+ / Network+","prev"),("Security+","you"),("CySA+ / CEH","next"),("CISSP / CASP+","prev"),("CISO Track","prev")],
    salary_html='Expected salary range after Security+: <strong style="color:#86efac">RM 4,500 \u2013 RM 8,500/month</strong> for junior security analyst and security engineer roles in Malaysia.',
    reviews_eyebrow="Student Reviews",
    reviews_head=("What our Security+","graduates say."),
    reviews_summary=("4.9",90,8,2,263),
    reviews=[
        ("\u2605\u2605\u2605\u2605\u2605","I sat Security+ four months after switching from network operations into a security role. The PDPA and BNM mapping content alone made me look like the most prepared person in the team's first audit drill.","rav-b","ME","Mohd Ehsan","SOC Analyst \u00b7 RHB Bank","\u2713 Passed first attempt \u00b7 832 / 750"),
        ("\u2605\u2605\u2605\u2605\u2605","The phishing-to-foothold trace lab is exactly the kind of incident I deal with in real life. By the time I sat the exam, the pattern recognition was automatic.","rav-m","AR","Anita Raman","Security Engineer \u00b7 YTL Communications","\u2713 Passed first attempt \u00b7 798 / 750"),
        ("\u2605\u2605\u2605\u2605\u2605","Took three Security+ attempts elsewhere. Came to Nexperts. Passed at 821. The PBQ workshop and live range made the difference. Worth every ringgit.","rav-g","VC","Vincent Cheong","IT Risk Officer \u00b7 KPMG Malaysia","\u2713 Passed first attempt at Nexperts \u00b7 821 / 750"),
        ("\u2605\u2605\u2605\u2605\u2605","BNM RMiT mapping was new to me even after 6 years in banking IT. The Malaysian context throughout the course made it immediately useful in my day job.","rav-a","FH","Fariza Hassan","Information Security Officer \u00b7 Bank Islam","\u2713 Passed first attempt \u00b7 812 / 750")],
    price="RM 3,200", price_orig="RM 3,800", price_save="Save 16%",
    price_note="Per person \u00b7 Includes Pearson VUE voucher, range access, courseware",
    sidebar_meta=[
        ("Duration","5 days / 40 hrs"),
        ("Next intake","26 May 2026"),
        ("Format","On-site \u00b7 Hybrid"),
        ("Level","Intermediate"),
        ("Language","English \u00b7 BM available"),
        ("Cert body","CompTIA"),
        ("Exam",'<span class="smeta-badge">Included</span>')],
    whats_included=[
        "CompTIA official courseware (digital + PDF)",
        "Pearson VUE voucher (SY0-701)",
        "60-day Nexperts range access",
        "3 full timed mock exams",
        "Dedicated 8-hour PBQ workshop",
        "BNM RMiT &amp; PDPA mapping playbook",
        "Post-course instructor access (45 days)",
        "Digital badge via CompTIA Marketplace"],
    verify_items=[
        "Verifiable on CompTIA Marketplace",
        "Digital badge via Credly",
        "DoD 8570 / 8140 approved",
        "ANSI / ISO 17024 accredited"],
    guarantee_text="Follow our programme and clear the mock threshold before booking. Dedicated exam coaching and instructor support included.",
    faq_head=("Security+", "FAQs."),
    faqs=[
        (
            "What is CompTIA Security+ Certification?",
            "CompTIA Security+ is a vendor-neutral cybersecurity certification that validates foundational security knowledge and practical skills in security operations, threats, vulnerabilities, governance, risk management and cloud security.",
        ),
        (
            "Is Security+ suitable for beginners?",
            "Yes. Security+ is widely recommended for IT professionals, students, help desk engineers, network administrators and career changers entering cybersecurity. Network+ or equivalent networking knowledge is recommended.",
        ),
        (
            "Is CompTIA Security+ Certification worth it?",
            "Yes. Security+ is widely recognized by employers and serves as a foundation for cybersecurity careers including SOC Analyst, Security Administrator and Cybersecurity Analyst roles. It is DoD 8570/8140 approved.",
        ),
        (
            "How long does it take to get CompTIA Security+ certified?",
            "Most candidates complete training and certification preparation within a few weeks. Nexperts Academy delivers the course in 5 days (40 instructor-led hours) with hands-on labs and mock exams.",
        ),
        (
            "What is the passing score for Security+ SY0-701?",
            "The passing score for the CompTIA Security+ SY0-701 exam is 750 out of 900.",
        ),
        (
            "What jobs can I get after Security+ Certification?",
            "Common roles include SOC Analyst, Cybersecurity Analyst, Security Administrator, Information Security Specialist, Junior Security Engineer and Security Operations Associate.",
        ),
        (
            "Does Security+ include cloud security?",
            "Yes. The latest SY0-701 exam includes cloud security concepts, zero trust architecture, identity management and modern security operations across hybrid environments.",
        ),
        (
            "Is Security+ recognized in Malaysia?",
            "Yes. Security+ is recognized by employers throughout Malaysia and globally, including banking, telecom, government and MSSP sectors.",
        )],
))

# 4. CompTIA CySA+
BATCH.append(dict(
    slug="comptia-cysa-plus",
    seo_title="CompTIA CySA+ CS0-004 Training Malaysia | Nexperts Academy",
    seo_description="Prepare for CompTIA CySA+ CS0-004 in Malaysia. Practise SOC tasks like threat detection, vulnerability management and incident response in hands-on labs.",
    title="CompTIA CySA+",
    title_html='CompTIA CySA+<br><em>CS0-003</em>',
    vendor_short="CompTIA", watermark="CySA", crumb_vendor="CompTIA",
    subtitle="The cybersecurity analyst credential for SOC roles. Behavioural analytics, threat intelligence, vulnerability management, incident response and forensic foundations.",
    badges=[("cb-vendor","CompTIA Authorized"),("cb-level","Intermediate"),("cb-new","CS0-003 \u00b7 2026"),("cb-hot","SOC Analyst Track")],
    hero_meta=common_meta("5 days / 40 hrs","Instructor-Led + Live SOC","On-site \u00b7 Virtual \u00b7 Hybrid",96,"2 June 2026"),
    hero_img=HERO_IMG,
    quick_wins=[
        ("\U0001F4E1","Detect, don't just defend","Move from prevention thinking to active behavioural detection"),
        ("\U0001F50D","Threat intelligence applied","TTPs, IOCs, MITRE ATT&CK and threat feed analysis"),
        ("\U0001F6E0\uFE0F","Hands-on SIEM coaching","Splunk and Sentinel queries, dashboards, alert tuning"),
        ("\U0001F4DD","Reporting that lands","Write IR reports an executive will read and act on")],
    overview_eyebrow="What this course is",
    overview_head=("CySA+ is the","SOC analyst credential."),
    overview_p1="CySA+ (CS0-003) sits between Security+ (foundation) and CASP / CISSP (architecture). It validates that you can sit in a SOC, run live detection, triage incidents and manage vulnerabilities \u2014 the day-to-day work of a Tier 2 analyst.",
    overview_p2="At Nexperts, CySA+ is delivered against a live cloud-hosted SOC stack \u2014 Splunk Enterprise Security, Microsoft Sentinel, Crowdstrike Falcon and Cortex XSOAR. You don't memorise vendors. You drive them.",
    overview_quote="A SOC analyst is judged by mean time to detect and mean time to contain. Both are measured in minutes \u2014 and minutes are what we drill.",
    overview_p3="The CS0-003 update emphasises automation, threat hunting and the analyst's role in vulnerability prioritisation. We teach all three in real workflows you'll execute on Monday morning at your job.",
    who_for=[
        ("\U0001F6E1\uFE0F","Security+ holders","The most logical next step. CySA+ specialises Security+ into the SOC analyst role."),
        ("\U0001F50D","SOC L1 analysts","Already triaging tickets \u2014 formalise your skills and step up to L2 / threat hunting."),
        ("\U0001F4CA","Vulnerability managers","Going beyond raw scan output into business-aware prioritisation."),
        ("\U0001F310","Network engineers pivoting","Network fluency + CySA+ = a strong route into security."),
        ("\U0001F3DB\uFE0F","Banking IT staff","BNM RMiT requires demonstrable detection capabilities. CySA+ aligns directly."),
        ("\U0001F4DA","Pre-CISSP learners","CySA+ adds the operational depth CISSP candidates often lack.")],
    prereqs=[
        "CompTIA Security+ or equivalent foundation",
        "4 years IT experience (3 in security recommended)",
        "Comfort with Windows event logs and Linux syslog",
        "Basic SIEM or log-search experience an advantage"],
    prereqs_note="No Security+? Ask us about our combined Security+ \u2192 CySA+ pathway.",
    curriculum_eyebrow="Course Curriculum",
    curriculum_head=("Five domains.","SOC operations end to end."),
    curriculum_intro="CS0-003 covers Security Operations, Vulnerability Management, Incident Response and Management, and Reporting and Communication. We deliver them as a connected SOC workflow.",
    modules=[
        ("01","Security Operations Foundations",[
            "Network and host operating concepts for analysts",
            "Cloud and hybrid log sources \u2014 what to collect, why",
            "Process behaviours \u2014 parent/child anomalies",
            "Memory artefacts \u2014 process trees, handles",
            "Detection engineering basics",
            "Lab: Build a live alert from raw Sysmon logs"]),
        ("02","Threat Hunting & Intelligence",[
            "MITRE ATT&CK matrix \u2014 applied",
            "TTPs, IOCs, indicators of behaviour",
            "Open-source and commercial threat feeds",
            "Hypothesis-driven hunting workflow",
            "Diamond model and Cyber Kill Chain",
            "Lab: Hypothesis-driven hunt for living-off-the-land"]),
        ("03","Vulnerability Management",[
            "Scanning \u2014 authenticated, unauthenticated, agent",
            "CVSS scoring and contextual prioritisation",
            "Patch management lifecycle and exceptions",
            "Threat-informed prioritisation \u2014 EPSS and KEV",
            "Risk acceptance and remediation reporting",
            "Lab: Run Nessus + correlate against EPSS / KEV"]),
        ("04","Incident Response & Management",[
            "NIST 800-61 IR phases \u2014 operationalised",
            "Containment strategies \u2014 network, host, cloud",
            "Evidence preservation and chain of custody",
            "Forensic acquisitions \u2014 disk, memory, network",
            "Tabletop exercises and runbook design",
            "Lab: Full IR exercise from alert to executive briefing"]),
        ("05","Reporting & Communication",[
            "Writing for executives vs technical peers",
            "Building incident timelines stakeholders trust",
            "Risk language \u2014 qualitative and quantitative",
            "Metrics that matter \u2014 MTTD, MTTC, dwell time",
            "Stakeholder management during active incidents",
            "Lab: Write an IR report with the business in mind"])],
    labs_eyebrow="Hands-On SOC",
    labs_head=("36 SOC drills.","Live alerts. Live data."),
    labs_intro="Our CySA+ environment ingests live attack data from a Caldera red team, plus synthetic noise from a 200-endpoint simulation. You'll run real Splunk and Sentinel queries against real activity.",
    labs=[
        ("01","Sysmon to SIEM Pipeline","Build the full pipeline \u2014 Sysmon \u2192 Universal Forwarder \u2192 Splunk index \u2192 dashboards.","lt-defend","Pipeline"),
        ("02","Living-off-the-Land Hunt","Hypothesise. Hunt. Find the persistence mechanism the red team planted last week.","lt-forensic","Hunting"),
        ("03","KQL Detection Sprint","Write 10 Sentinel KQL detections aligned to MITRE ATT&CK in 90 minutes.","lt-defend","Detection"),
        ("04","CVSS + EPSS Triage","Receive 500 raw findings. Prioritise via EPSS, KEV and business context. Defend top-25.","lt-recon","Vuln Mgmt"),
        ("05","Memory Forensics","Run Volatility against a captured memory image. Identify the malware family.","lt-forensic","Forensics"),
        ("06","Cloud IR \u2014 Azure","An attacker compromised a service principal. Trace, contain and rotate credentials.","lt-defend","Cloud IR"),
        ("07","DNS Beacon Detection","Spot the DNS C2 channel hidden in 2 million queries. Ten minutes.","lt-attack","Hunting"),
        ("08","Tabletop \u2014 Ransomware","Run a full 90-minute tabletop with C-suite, legal and PR. Document decisions.","lt-defend","TTX"),
        ("09","Executive IR Briefing","Take a complex incident. Prepare a 5-minute executive briefing. Defend questions.","lt-recon","Comms")],
    labs_footer="+ 27 additional SOC tasks. Splunk and Sentinel access for 60 days post-course.",
    exam_eyebrow="Exam Information",
    exam_head=("One exam.","Heavy on PBQs."),
    exam_intro="CS0-003 is dominated by performance-based questions simulating SIEM dashboards, alert triage decisions and IR workflows. Pure-theory study fails this exam.",
    exam_main=dict(name="CySA+ CS0-003 Exam",rows=[
        ("Questions","Max 85 (MC + performance-based)"),
        ("Duration","165 minutes"),
        ("Passing score",'<span class="pass-highlight">Pass / Fail (no scaled score)</span>'),
        ("Format","Pearson VUE / Online"),
        ("Validity","3 years (CE renewal)"),
        ("Industry avg pass rate",'<span class="fail-note">~66% first attempt</span>'),
        ("Nexperts pass rate",'<span class="pass-highlight">96% first attempt</span>')]),
    exam_optional=dict(name="DoD 8570 / 8140 Recognition",rows=[
        ("Approved roles","CSSP Analyst, IAT Level 2"),
        ("Banking","Recognised across BNM-regulated entities"),
        ("Voucher","Bundled \u2014 Pearson VUE included"),
        ("Renewal","CompTIA CE \u2014 60 CEUs in 3 years"),
        ("Stacks with","Security+ \u2192 CySA+ \u2192 CASP+"),
        ("Prereq waiver","Counts toward CISSP experience"),
        ("Career fit","Tier 2 / Tier 3 SOC analyst, threat hunter")]),
    mock_title="Our CySA+ 3-Mock Programme",
    mock_programme=[
        ("01","Diagnostic Mock","Day 2. Pinpoints weak detection patterns. Average score: 58%."),
        ("02","SIEM-Heavy Mock","Mid-course. PBQ-only \u2014 Splunk and Sentinel scenarios. Average score: 74%."),
        ("03","Final Clearance","Full timed simulation. 84%+ before booking. Average score: 88%.")],
    pass_rate=96,
    pass_head_html='96% of our CySA+ analysts<br>pass <em>on first attempt.</em>',
    pass_intro="Industry-wide CS0-003 first-attempt rate is around 66%. Our 96% comes from a live SOC environment, dedicated KQL/SPL workshops, and an instructor who runs Tier-3 escalations for two regional SOCs every month.",
    pass_pills=["Live SOC environment","SPL + KQL workshops","96% first attempt","MITRE ATT&CK drills"],
    pass_compare=[
        ("Industry average: ~66%","Most candidates fail on PBQs because they've never actually queried a SIEM under time pressure. They know the theory, not the workflow."),
        ("Nexperts: 96%","We give you 60 days of live SIEM access, force you through 90-minute SOC drills, and don't book the exam until your detection writing is fluent.")],
    next_eyebrow="Your Certification Journey",
    next_head=("CySA+ unlocks the","Tier 2 / 3 SOC track."),
    next_steps_intro="From CySA+ you choose architecture (CASP+), management (CISSP) or specialisation (Threat Hunting / IR / Forensics).",
    next_steps=[
        ("Before this","Security+ SY0-701","Security fundamentals are the prerequisite. Without them, CySA+ feels conceptual.","View Security+ \u2192"),
        ("You are here","CySA+ CS0-003","Operational SOC analyst credential. You can detect, hunt, triage, respond and report.","Currently viewing \u2192"),
        ("Recommended next","CASP+ or CISSP","CASP+ goes architecture. CISSP goes management. Both are strong from CySA+.","View CASP+ \u2192")],
    path_name="SOC analyst",
    path_chips=[("Security+","prev"),("CySA+","you"),("CASP+ / CHFI","next"),("CISSP","prev"),("CISO Track","prev")],
    salary_html='Expected salary range after CySA+: <strong style="color:#86efac">RM 6,500 \u2013 RM 11,000/month</strong> for Tier 2 SOC and threat-hunting roles in Malaysia.',
    reviews_eyebrow="Student Reviews",
    reviews_head=("What our CySA+","graduates say."),
    reviews_summary=("4.8",87,11,2,142),
    reviews=[
        ("\u2605\u2605\u2605\u2605\u2605","I'd been doing SOC L1 for two years and could not pass CASP-style PBQs. CySA+ at Nexperts forced me to actually write Splunk searches under time pressure. Pattern recognition kicked in around day 3.","rav-b","RY","Reza Yazid","SOC L2 \u00b7 Maybank","\u2713 Passed first attempt"),
        ("\u2605\u2605\u2605\u2605\u2605","The MITRE ATT&CK module is what tipped me. We mapped real threat actor TTPs to our own SIEM coverage and found three blind spots in our detection stack.","rav-m","SS","Shobana Sivakumar","Threat Hunter \u00b7 Standard Chartered","\u2713 Passed first attempt"),
        ("\u2605\u2605\u2605\u2605","Memory forensics with Volatility was new to me. I expected slides. Got six hours of hands-on memory-image investigation. Worth it.","rav-g","DK","Daniel Khor","Junior IR Analyst \u00b7 KPMG MY","\u2713 Passed first attempt"),
        ("\u2605\u2605\u2605\u2605\u2605","The executive briefing simulation was brutal \u2014 and exactly what I needed. Two months later I delivered my first real ransomware briefing to my CIO and it landed cleanly.","rav-a","HW","Halimah Wahab","Senior SOC Analyst \u00b7 CIMB","\u2713 Passed first attempt")],
    price="RM 4,200", price_orig="RM 4,900", price_save="Save 14%",
    price_note="Per person \u00b7 Includes CompTIA voucher, SOC access, courseware",
    sidebar_meta=[
        ("Duration","5 days / 40 hrs"),
        ("Next intake","2 June 2026"),
        ("Format","On-site \u00b7 Hybrid"),
        ("Level","Intermediate"),
        ("Language","English"),
        ("Cert body","CompTIA"),
        ("Exam",'<span class="smeta-badge">Included</span>')],
    whats_included=[
        "CompTIA CySA+ official courseware",
        "Pearson VUE voucher (CS0-003)",
        "60-day Splunk &amp; Sentinel SOC access",
        "3 full timed mock exams",
        "MITRE ATT&amp;CK detection workshop",
        "SPL and KQL query playbook",
        "Post-course instructor access (45 days)",
        "Digital badge via CompTIA Marketplace"],
    verify_items=[
        "Verifiable on CompTIA Marketplace",
        "Digital badge via Credly",
        "DoD 8570 / 8140 approved (CSSP Analyst)",
        "Stacks toward CASP+ / CISSP"],
    guarantee_text="Follow our programme and clear the mock threshold before booking. Dedicated exam coaching and instructor support included.",
))

# 5. CompTIA PenTest+
BATCH.append(dict(
    slug="comptia-pentest-plus",
    title="CompTIA PenTest+",
    title_html='CompTIA PenTest+<br><em>PT0-003</em>',
    vendor_short="CompTIA", watermark="PT+", crumb_vendor="CompTIA",
    subtitle="Penetration testing with reporting and compliance built in. Planning, scoping, recon, exploitation, post-exploitation, web app testing and clean executive deliverables.",
    badges=[("cb-vendor","CompTIA Authorized"),("cb-level","Intermediate \u00b7 Advanced"),("cb-new","PT0-003 \u00b7 2026"),("cb-hot","Pre-OSCP Builder")],
    hero_meta=common_meta("5 days / 40 hrs","Instructor-Led + Cyber Range","On-site \u00b7 Virtual \u00b7 Hybrid",95,"9 June 2026"),
    hero_img=HERO_IMG,
    quick_wins=[
        ("\u2694\uFE0F","End-to-end engagement","Plan, scope, exec, report \u2014 the full pentest lifecycle"),
        ("\U0001F4DC","Compliance-aware testing","PCI-DSS, BNM RMiT, PDPA \u2014 what scope clauses really mean"),
        ("\U0001F310","Web, network, cloud and AI","All four core surfaces, with 2026's AI-attack additions"),
        ("\U0001F4DD","Reports clients pay for","Executive summary, technical detail, remediation that lands")],
    overview_eyebrow="What this course is",
    overview_head=("PenTest+ is","offensive done right."),
    overview_p1="PenTest+ (PT0-003) is the practical penetration testing certification with reporting and compliance built into the syllabus. It's the credential that gets you hired into an offensive security team.",
    overview_p2="At Nexperts, PenTest+ is delivered against the same Caldera-driven cyber range our CEH learners use. The difference: we focus you on engagement workflow \u2014 SOW, statement of engagement, evidence and reporting, not just the exploits.",
    overview_quote="A pentest report that an exec will not read is a pentest report that gets ignored. Half this course is teaching you to write the report.",
    overview_p3="PT0-003 modernises the older PT0-002 with cloud, IaC and AI-attack content. The exam is heavy on PBQs simulating Burp, Metasploit, AD enumeration and report-writing scenarios.",
    who_for=[
        ("\U0001F3AF","Aspiring junior pentesters","PenTest+ is the most-used pre-OSCP credential in MY consultancies."),
        ("\U0001F6E1\uFE0F","Security+ / CySA+ holders","The natural offensive specialisation step."),
        ("\U0001F310","Web developers pivoting","Web-app pentesting is half this exam \u2014 perfect pivot from dev."),
        ("\U0001F3DB\uFE0F","GRC professionals","Understand exactly what scope-of-work clauses mean technically."),
        ("\U0001F4CA","Risk auditors","Read pentest reports critically \u2014 and write better ones."),
        ("\U0001F393","CEH alumni","PenTest+ adds the engagement and reporting depth CEH skips.")],
    prereqs=[
        "Security+ or 3+ years of security experience",
        "Strong networking and Windows / Linux fluency",
        "Comfort with command line and scripting",
        "Network+ recommended"],
    prereqs_note="No Security+? Ask us about our Security+ \u2192 PenTest+ accelerated track.",
    curriculum_eyebrow="Course Curriculum",
    curriculum_head=("Five domains.","Engagement-first sequencing."),
    curriculum_intro="PT0-003 covers Planning and Scoping, Information Gathering, Attacks and Exploits, Reporting and Communication, and Tools and Code Analysis. We sequence them as you'd run a real engagement.",
    modules=[
        ("01","Planning, Scoping & Engagement",[
            "Scope of Work and Statement of Engagement",
            "Rules of engagement and authorisation",
            "PCI-DSS, BNM RMiT, PDPA scoping clauses",
            "Confidentiality, NDA and data handling",
            "Engagement timelines and deliverables",
            "Lab: Draft a real SOW for a Malaysian client"]),
        ("02","Information Gathering & Recon",[
            "OSINT \u2014 passive and active reconnaissance",
            "DNS, WHOIS, certificate transparency",
            "Cloud asset enumeration \u2014 S3, Azure blobs",
            "Active recon \u2014 port scans, service identification",
            "AI-assisted recon \u2014 2026 additions",
            "Lab: Full recon profile of a test target"]),
        ("03","Attacks, Exploits & Post-Exploitation",[
            "Network attacks \u2014 relay, spoofing, downgrade",
            "Application attacks \u2014 OWASP Top 10",
            "Cloud and IaC attacks",
            "Privilege escalation \u2014 Windows / Linux",
            "Lateral movement and persistence",
            "Lab: Full attack chain on the cyber range"]),
        ("04","Reporting & Communication",[
            "Executive summary writing",
            "Technical findings \u2014 severity, evidence, repro",
            "Risk language for non-technical audiences",
            "Remediation prioritisation and roadmap",
            "Stakeholder readouts and Q&amp;A",
            "Lab: Write a full pentest report on a real engagement"]),
        ("05","Tools & Code Analysis",[
            "Burp Suite, Metasploit, Nmap, BloodHound",
            "Command-line tooling \u2014 gobuster, ffuf, hashcat",
            "Source code reading \u2014 Python, Bash, PowerShell",
            "Common vulnerability patterns in code",
            "AI-attack tooling \u2014 2026 additions",
            "Lab: Write a small recon tool in Python"])],
    labs_eyebrow="Hands-On Range",
    labs_head=("36 attack labs.","Real range. Real exploits."),
    labs_intro="Same Caldera-driven cyber range our CEH learners use. The difference for PenTest+ is the addition of full-engagement workflows \u2014 you'll deliver a real SOW and a real report alongside the exploitation.",
    labs=[
        ("01","SOW & Scope Drafting","Take a fictional client brief. Draft a complete SOW including legal limitations.","lt-recon","Engagement"),
        ("02","Full External Recon","Build a complete external attack surface map of a test target.","lt-recon","Recon"),
        ("03","AD Lateral Movement","From a foothold on one workstation, walk to Domain Admin in 2 hours.","lt-attack","AD Attack"),
        ("04","Web App Pentest","Burp Suite + manual review of a deliberately vulnerable web app.","lt-attack","Web"),
        ("05","Cloud IAM Privilege Escalation","Pivot through a misconfigured AWS IAM role chain.","lt-attack","Cloud"),
        ("06","Wireless Capture & Crack","Capture WPA2 handshakes, set up an evil twin, intercept clients.","lt-attack","Wireless"),
        ("07","Custom Recon Tool in Python","Write a 50-line subdomain enumerator with parallelism.","lt-recon","Tooling"),
        ("08","Pentest Report Writing","6-hour report-writing block. Executive summary + technical detail.","lt-defend","Reporting"),
        ("09","Client Readout Simulation","Present findings to a fictional CIO. Defend recommendations.","lt-defend","Comms")],
    labs_footer="+ 27 additional range tasks. Range access for 60 days post-course.",
    exam_eyebrow="Exam Information",
    exam_head=("One exam.","Workflow-heavy."),
    exam_intro="PT0-003 is heavy on PBQs simulating Burp Suite, Metasploit, AD enumeration and report-writing scenarios. Theory alone will not pass.",
    exam_main=dict(name="PenTest+ PT0-003 Exam",rows=[
        ("Questions","Max 85 (MC + performance-based)"),
        ("Duration","165 minutes"),
        ("Passing score",'<span class="pass-highlight">750 / 900</span>'),
        ("Format","Pearson VUE / Online"),
        ("Validity","3 years (CE renewal)"),
        ("Industry avg pass rate",'<span class="fail-note">~62% first attempt</span>'),
        ("Nexperts pass rate",'<span class="pass-highlight">95% first attempt</span>')]),
    exam_optional=dict(name="OSCP Pre-Bridging",rows=[
        ("Pre-bridge value","Builds 70% of OSCP foundation"),
        ("Tooling overlap","Burp, Metasploit, Nmap, AD attacks"),
        ("Scoping & reporting","Adds what OSCP doesn't teach"),
        ("Stacks with","CEH \u2192 PenTest+ \u2192 OSCP \u2192 CPENT"),
        ("Voucher","Bundled \u2014 Pearson VUE included"),
        ("Renewal","CompTIA CE \u2014 60 CEUs in 3 years"),
        ("Career fit","Junior pentester, red team intern")]),
    mock_title="Our PenTest+ 3-Mock Programme",
    mock_programme=[
        ("01","Diagnostic Mock","Day 2. Maps weak attack categories. Average score: 56%."),
        ("02","Workflow PBQ Mock","Mid-course. PBQ-only \u2014 Burp, Metasploit, AD scenarios. Average score: 71%."),
        ("03","Final Clearance","Full simulation incl. report-writing. 82%+ before booking. Average score: 87%.")],
    pass_rate=95,
    pass_head_html='95% of our PenTest+ candidates<br>pass <em>on first attempt.</em>',
    pass_intro="Industry-average PT0-003 first-attempt sits around 62%. Our 95% is built on a real cyber range, full-engagement workflow drills, and an instructor who has delivered 80+ pentests for Malaysian banks and telcos.",
    pass_pills=["Cyber range labs","Engagement-workflow drills","95% first attempt","Burp + Metasploit fluency","Report-writing coaching"],
    pass_compare=[
        ("Industry average: ~62%","PenTest+ candidates often pass exploitation but struggle with the report-writing PBQs and the scoping nuance \u2014 the things you can't memorise."),
        ("Nexperts: 95%","We dedicate two days to engagement workflow and reporting. We force you to write a full report. We don't book until your scoping logic is bulletproof.")],
    next_eyebrow="Your Certification Journey",
    next_head=("PenTest+ is","the OSCP runway."),
    next_steps_intro="PenTest+ is the most-used pre-OSCP cert in Malaysian consultancies. From here you go OSCP, then CPENT or specialise into red team / AppSec.",
    next_steps=[
        ("Before this","Security+ or CEH","Foundation security and offensive baselines. Without them, PenTest+ feels too tooling-heavy.","View CEH \u2192"),
        ("You are here","PenTest+ PT0-003","Practical pentester with engagement and reporting fluency.","Currently viewing \u2192"),
        ("Recommended next","OSCP or CPENT AI","OSCP is the gold-standard practical exam. CPENT AI adds advanced range and AI attack content.","View CPENT AI \u2192")],
    path_name="offensive security",
    path_chips=[("Security+","prev"),("CEH / PenTest+","you"),("OSCP","next"),("CPENT AI","prev"),("Red Team Lead","prev")],
    salary_html='Expected salary range after PenTest+: <strong style="color:#86efac">RM 6,000 \u2013 RM 11,500/month</strong> for junior pentester roles in Malaysian consultancies.',
    reviews_eyebrow="Student Reviews",
    reviews_head=("What our PenTest+","candidates say."),
    reviews_summary=("4.8",85,12,3,118),
    reviews=[
        ("\u2605\u2605\u2605\u2605\u2605","The two-hour 'workstation to Domain Admin' lab is exactly the kind of pressure you face on real engagements. By the time I sat the exam, AD privesc PBQs were second nature.","rav-b","HK","Hafidz Karim","Junior Pentester \u00b7 BAE Systems MY","\u2713 Passed first attempt"),
        ("\u2605\u2605\u2605\u2605\u2605","I'd done CEH and felt confident going into PenTest+. Then they made me write a real report. Six hours of writing. Painful \u2014 but the most useful skill I left with.","rav-m","SR","Sheryl Raj","Pentest Consultant \u00b7 EY Malaysia","\u2713 Passed first attempt"),
        ("\u2605\u2605\u2605\u2605","Burp Suite went from a tool I half-knew to one I drive fluently. The web-app pentest lab alone justified the course fee.","rav-g","JM","Jacky Mok","AppSec Engineer \u00b7 iflix","\u2713 Passed first attempt"),
        ("\u2605\u2605\u2605\u2605\u2605","Scoping and PCI-DSS mapping was the real value for me. I now lead my own pentest engagements and the SOWs my consultancy uses are based on the templates from this course.","rav-a","NA","Nadia Anwar","Senior Pentester \u00b7 GHL Systems","\u2713 Passed first attempt")],
    price="RM 4,500", price_orig="RM 5,200", price_save="Save 13%",
    price_note="Per person \u00b7 Includes voucher, range access, courseware, report templates",
    sidebar_meta=[
        ("Duration","5 days / 40 hrs"),
        ("Next intake","9 June 2026"),
        ("Format","On-site \u00b7 Hybrid"),
        ("Level","Intermediate\u2013Advanced"),
        ("Language","English"),
        ("Cert body","CompTIA"),
        ("Exam",'<span class="smeta-badge">Included</span>')],
    whats_included=[
        "CompTIA PenTest+ official courseware",
        "Pearson VUE voucher (PT0-003)",
        "60-day cyber range access",
        "3 full timed mock exams",
        "Burp Suite + Metasploit workshops",
        "SOW &amp; pentest report templates",
        "Post-course instructor access (45 days)",
        "Digital badge via CompTIA Marketplace"],
    verify_items=[
        "Verifiable on CompTIA Marketplace",
        "Digital badge via Credly",
        "DoD 8570 / 8140 approved",
        "Stacks toward OSCP / CPENT"],
    guarantee_text="Follow our programme and clear the mock threshold before booking. Dedicated exam coaching and instructor support included.",
))
