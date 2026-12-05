# -*- coding: utf-8 -*-
"""One-shot: wire DataAI + update CompTIA pricing/intakes + regional overrides."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def wire_dataai() -> None:
    np = ROOT / "_course_batch_new_pdfs_dec2026.py"
    txt = np.read_text(encoding="utf-8")
    if "from _course_batch_dataai import" in txt:
        print("DataAI already wired")
        return
    needle = (
        "from _course_batch_comptia_ai_trio import BATCH as _COMPTIA_AI_TRIO\n"
        "BATCH.extend(_COMPTIA_AI_TRIO)\n"
    )
    addition = (
        needle
        + "\nfrom _course_batch_dataai import DATAAI as _DATAAI\n"
        + "BATCH.append(_DATAAI)\n"
    )
    if needle not in txt:
        raise SystemExit("new_pdfs marker not found")
    np.write_text(txt.replace(needle, addition, 1), encoding="utf-8")
    print("wired DataAI into new_pdfs")


def update_securityx() -> None:
    path = ROOT / "_course_batch_securityx.py"
    s = path.read_text(encoding="utf-8")
    reps = [
        (
            '("📅", "Next intake", "Contact us", None),',
            '("📅", "Next intake", "18–22 Jan 2027 (tentative)", None),',
        ),
        ('price="Contact us for pricing",', 'price="RM 7,500",'),
        (
            'price_note="Confirm SST, courseware, voucher inclusion and corporate pricing",',
            'price_note="Excl. 8% SST · Training only · USA USD 2,195 · UAE AED 8,200 · UK GBP 1,795",',
        ),
        (
            '("Next intake", "Enquire for dates"),',
            '("Next intake", "18–22 Jan 2027 (tentative)"),',
        ),
        (
            'overview_p3="Course fee: contact us for pricing. Confirm official courseware, assessment or voucher inclusion, applicable SST, access validity and group pricing with our consultants. HRD Corp claim assistance is subject to employer eligibility, programme registration and applicable grant requirements.",',
            'overview_p3="Malaysia course fee: RM 7,500 per participant (excluding 8% SST). Training only — examination voucher confirmed separately. Regional training fees: USA USD 2,195 · UAE AED 8,200 · UK GBP 1,795. Tentative intakes: 18–22 Jan · 15–19 Feb · 22–26 Mar 2027. Live instructor-led, Mon–Fri, 9:00 AM–5:00 PM local time. Dates are tentative and subject to confirmation. Corporate and private group training available on request.",',
        ),
        (
            '("What is the course fee?", "Contact us for pricing. Confirm SST and package inclusions before booking."),',
            '("What is the course fee?", "RM 7,500 per participant in Malaysia (excluding 8% SST), for training only. Regional fees: USA USD 2,195 · UAE AED 8,200 · UK GBP 1,795. Confirm voucher inclusion separately."),',
        ),
        (
            '("What is the training duration?", "5 days / 40 hours (proposed). Confirm schedule details with our training consultants."),',
            '("What is the training duration?", "5 days / 40 hours. Live instructor-led training, typically Monday to Friday, 9:00 AM–5:00 PM local time."),',
        ),
    ]
    for old, new in reps:
        if old not in s:
            print("WARN SecurityX missing:", old[:80])
        else:
            s = s.replace(old, new, 1)
    path.write_text(s, encoding="utf-8")
    print("updated SecurityX")


def update_secai() -> None:
    path = ROOT / "_course_batch_secai.py"
    s = path.read_text(encoding="utf-8")
    reps = [
        (
            '("📅", "Next intake", "Contact us", None),',
            '("📅", "Next intake", "25–29 Jan 2027 (tentative)", None),',
        ),
        (
            'price_note="Per participant · Confirm SST, exam voucher inclusion and corporate pricing",',
            'price_note="Excl. 8% SST · Training only · USA USD 1,995 · UAE AED 7,500 · UK GBP 1,595",',
        ),
        (
            '("Next intake", "Enquire for upcoming dates"),',
            '("Next intake", "25–29 Jan 2027 (tentative)"),',
        ),
        (
            'overview_p3="Course fee: RM 7,350 per participant. Confirm examination vouchers, package inclusions, applicable SST, corporate group pricing and upcoming training dates with our consultants. HRD Corp claim assistance is available for eligible Malaysian employers, subject to programme and grant requirements.",',
            'overview_p3="Malaysia course fee: RM 7,350 per participant (excluding 8% SST). Training only — examination voucher confirmed separately. Regional training fees: USA USD 1,995 · UAE AED 7,500 · UK GBP 1,595. Tentative intakes: 25–29 Jan · 22–26 Feb · 15–19 Mar 2027. Live instructor-led, Mon–Fri, 9:00 AM–5:00 PM local time. Dates are tentative and subject to confirmation. Corporate and private group training available on request.",',
        ),
        (
            '("How much does CompTIA SecAI+ training cost in Malaysia?", "The Nexperts Academy CompTIA SecAI+ training programme is priced at RM 7,350 per participant. Contact our training consultants to confirm examination voucher inclusion, applicable SST and corporate pricing."),',
            '("How much does CompTIA SecAI+ training cost in Malaysia?", "RM 7,350 per participant (excluding 8% SST), for training only. Regional fees: USA USD 1,995 · UAE AED 7,500 · UK GBP 1,595. Confirm voucher inclusion separately."),',
        ),
    ]
    for old, new in reps:
        if old not in s:
            print("WARN SecAI missing:", old[:80])
        else:
            s = s.replace(old, new, 1)
    path.write_text(s, encoding="utf-8")
    print("updated SecAI+")


def update_trio() -> None:
    path = ROOT / "_course_batch_comptia_ai_trio.py"
    s = path.read_text(encoding="utf-8")

    # Extend _base to accept price/price_note/sidebar next intake overrides via kwargs already partly there
    # Simpler: mutate dicts after construction at bottom of file.
    marker = "BATCH = [AI_ESSENTIALS, AI_SALES, AI_FUNDAMENTALS]\n"
    patch = '''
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
'''
    if "_apply_offer(" in s:
        print("trio offer patch already present")
        return
    if marker not in s:
        raise SystemExit("trio BATCH marker not found")
    path.write_text(s.replace(marker, patch, 1), encoding="utf-8")
    print("updated AI trio offers")


def update_marketing() -> None:
    path = ROOT / "_course_batch_new_pdfs_dec2026.py"
    s = path.read_text(encoding="utf-8")
    reps = [
        (
            '("📅", "Next intake", "Contact us", None),\n    ],\n    hero_img=HERO_IMG,\n    quick_wins=[\n        ("01", "AI in marketing workflows"',
            '("📅", "Next intake", "14 Jan 2027 (tentative)", None),\n    ],\n    hero_img=HERO_IMG,\n    quick_wins=[\n        ("01", "AI in marketing workflows"',
        ),
        ('price="Contact for fee",', 'price="RM 1,200",'),
        (
            'price_note="Contact us for current pricing · Confirm SST and CompTIA package inclusions",',
            'price_note="Excl. 8% SST · Training only · USA USD 399 · UAE AED 1,495 · UK GBP 329",',
        ),
        (
            '("Next intake", "Contact us"),\n        ("Format", "Classroom · Virtual · Hybrid"),\n        ("Level", "Beginner"),\n        ("Language", "English"),\n        ("Provider", "CompTIA"),\n        ("Exam", \'<span class="smeta-badge">Competency / CompCert</span>\'),',
            '("Next intake", "14 Jan 2027 (tentative)"),\n        ("Format", "Live Instructor-Led"),\n        ("Level", "Beginner"),\n        ("Language", "English"),\n        ("Provider", "CompTIA"),\n        ("Exam", \'<span class="smeta-badge">Competency / CompCert</span>\'),',
        ),
        (
            '("What is the course fee?", "Contact us for pricing. Confirm SST and package inclusions before booking."),',
            '("What is the course fee?", "RM 1,200 per participant in Malaysia (excluding 8% SST), for training only. Regional fees: USA USD 399 · UAE AED 1,495 · UK GBP 329."),',
        ),
        (
            '("What is the training duration?", "1 day / 8 hours (proposed instructor-led workshop). Confirm delivery mode at enrolment."),',
            '("What is the training duration?", "1 day / 8 hours. Live instructor-led training, 9:00 AM–5:00 PM local time."),',
        ),
    ]
    # Also update overview to include pricing/intakes if still generic
    if "RM 1,200" not in s.split("comptia-ai-for-marketing-essentials", 1)[-1][:2500]:
        # inject into overview_p3 for marketing only - find unique string
        old_p3 = 'overview_p3="Official competency recognition depends on the applicable CompTIA course and assessment package. Confirm CompCert licensing, access and award conditions with your training consultant before enrolment.",'
        new_p3 = 'overview_p3="Malaysia course fee: RM 1,200 per participant (excluding 8% SST). Training only. Regional training fees: USA USD 399 · UAE AED 1,495 · UK GBP 329. Tentative intakes: 14 Jan · 18 Feb · 18 Mar 2027. Live instructor-led, 9:00 AM–5:00 PM local time. Dates are tentative and subject to confirmation. Corporate and private group training available on request. Confirm CompCert licensing with your training consultant before enrolment.",'
        reps.append((old_p3, new_p3))
    # Format hero
    reps.append(
        (
            '("💻", "Format", "Instructor-Led + Exercises", None),\n        ("🌐", "Delivery", "Classroom · Virtual · Hybrid", None),\n        ("📅", "Next intake", "14 Jan 2027 (tentative)", None),',
            '("💻", "Format", "Live Instructor-Led", None),\n        ("🌐", "Delivery", "Classroom · Virtual · Corporate Onsite", None),\n        ("📅", "Next intake", "14 Jan 2027 (tentative)", None),',
        )
    )
    for old, new in reps:
        if old not in s:
            print("WARN Marketing missing:", old[:90].replace("\n", " "))
        else:
            s = s.replace(old, new, 1)
    path.write_text(s, encoding="utf-8")
    print("updated Marketing Essentials")


def update_overrides() -> None:
    path = ROOT / "data" / "course-overrides.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    courses = data.setdefault("courses", {})
    regional = {
        "comptia-dataai": {"price_uk": "£1,595", "price_dubai": "AED 7,500"},
        "comptia-securityx": {"price_uk": "£1,795", "price_dubai": "AED 8,200"},
        "comptia-secai-plus": {"price_uk": "£1,595", "price_dubai": "AED 7,500"},
        "comptia-ai-essentials": {"price_uk": "£249", "price_dubai": "AED 1,095"},
        "comptia-ai-for-sales-essentials": {"price_uk": "£329", "price_dubai": "AED 1,495"},
        "comptia-ai-for-marketing-essentials": {"price_uk": "£329", "price_dubai": "AED 1,495"},
        "comptia-ai-fundamentals": {"price_uk": "£899", "price_dubai": "AED 3,995"},
    }
    for slug, fields in regional.items():
        ov = courses.setdefault(slug, {})
        ov.update(fields)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("updated course-overrides.json regional prices")


def main() -> None:
    wire_dataai()
    update_securityx()
    update_secai()
    update_trio()
    update_marketing()
    update_overrides()


if __name__ == "__main__":
    main()
