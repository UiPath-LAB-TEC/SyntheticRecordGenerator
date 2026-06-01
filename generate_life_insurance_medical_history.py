#!/usr/bin/env python3
"""
Generate a synthetic medical history packet for life insurance underwriting demos.

All record content is fictional and labeled as synthetic throughout the output.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

from generate_synthetic_patient_pdf import (
    Canvas,
    MARGIN,
    PAGE_H,
    PAGE_W,
    PDFDocument,
    draw_kv_grid,
    draw_line_chart,
    draw_section_header,
    draw_signature_block,
    draw_table,
)


CONTENT_W = PAGE_W - 2 * MARGIN


def make_record() -> Dict[str, object]:
    return {
        "document": {
            "title": "Synthetic Medical History Packet - Life Insurance Underwriting",
            "document_id": "LI-SYN-MH-0001",
            "generated_on": "2026-05-27",
            "purpose": "Demo underwriting risk-evaluation document for synthetic data workflows.",
            "synthetic_notice": "Synthetic record for testing/demo only. Not for clinical care, legal use, or actual underwriting.",
        },
        "applicant": {
            "name": "Jordan Ellis",
            "dob": "1974-09-18",
            "age": "51",
            "sex": "Male",
            "application_id": "LI-SYN-2026-001",
            "mrn": "SYN-LIFE-0001",
            "address": "4428 Orchard Glen Ave, Dayton, OH 45429",
            "occupation": "Regional logistics supervisor",
            "requested_coverage": "$750,000 / 20-year term",
            "primary_care": "Riverside Family Medicine",
            "last_exam": "2026-05-15",
        },
        "risk_summary": {
            "demo_risk_band": "Moderate to elevated",
            "risk_drivers": [
                "Type 2 diabetes mellitus with improving but above-goal A1c.",
                "Class II obesity with body mass index above 35 kg/m2.",
                "Controlled hypertension and hyperlipidemia on medication.",
                "Stable chronic kidney disease stage 3a with albuminuria.",
                "Severe obstructive sleep apnea with documented CPAP adherence.",
                "Former tobacco use with negative nicotine screen in 2026.",
                "Premature coronary artery disease in father.",
            ],
            "protective_factors": [
                "No documented myocardial infarction, stroke, heart failure, cancer, or chronic liver disease.",
                "Stress echocardiogram in 2025 showed normal ejection fraction and no inducible ischemia.",
                "LDL cholesterol controlled on statin therapy.",
                "Regular primary-care follow-up with medication adherence documented.",
            ],
            "underwriter_flags": [
                "Verify tobacco abstinence duration with carrier-specific rules.",
                "Review diabetes control trend and kidney markers at next renewal interval.",
                "Confirm CPAP adherence and absence of excessive daytime sleepiness.",
            ],
        },
        "conditions": [
            {
                "condition": "Type 2 diabetes mellitus",
                "onset": "2018",
                "status": "Active, improving control",
                "details": "A1c improved from 8.9% to 7.6% over 18 months on metformin and semaglutide. Mild albuminuria noted.",
            },
            {
                "condition": "Hypertension",
                "onset": "2016",
                "status": "Controlled",
                "details": "Recent office blood pressures generally 126-132/76-82 on losartan/HCTZ.",
            },
            {
                "condition": "Hyperlipidemia",
                "onset": "2017",
                "status": "Controlled",
                "details": "LDL 74 mg/dL on atorvastatin 40 mg nightly.",
            },
            {
                "condition": "Class II obesity",
                "onset": "Longstanding",
                "status": "Active, modest weight loss",
                "details": "Weight decreased from 268 lb to 252 lb since 2024. Height 5 ft 11 in.",
            },
            {
                "condition": "Obstructive sleep apnea",
                "onset": "2022",
                "status": "Treated",
                "details": "Baseline AHI 31/hr; CPAP download shows 83% nights over 4 hours.",
            },
            {
                "condition": "Chronic kidney disease stage 3a",
                "onset": "2025",
                "status": "Stable",
                "details": "Creatinine 1.42 mg/dL, eGFR 58 mL/min/1.73m2, urine albumin/creatinine ratio 74 mg/g.",
            },
            {
                "condition": "Depression, recurrent mild",
                "onset": "2020",
                "status": "Stable",
                "details": "Stable on sertraline; no psychiatric hospitalization or self-harm history documented.",
            },
        ],
        "medications": [
            ("Metformin ER", "1,000 mg", "Twice daily", "Diabetes"),
            ("Semaglutide", "1 mg", "Weekly", "Diabetes/weight"),
            ("Losartan/HCTZ", "100/12.5 mg", "Daily", "Blood pressure"),
            ("Atorvastatin", "40 mg", "Nightly", "Cholesterol"),
            ("Sertraline", "50 mg", "Daily", "Depression"),
            ("Omeprazole", "20 mg", "Daily as needed", "GERD"),
            ("Albuterol inhaler", "90 mcg", "As needed", "Mild intermittent wheeze"),
        ],
        "allergies": [
            ("Penicillin", "Rash in childhood; no anaphylaxis documented"),
            ("Lisinopril", "Cough"),
        ],
        "vitals": [
            ("2024-10-09", "142/88", "268 lb", "37.4", "Initial obesity medicine consult"),
            ("2025-05-13", "132/82", "261 lb", "36.4", "Lifestyle plan reinforced"),
            ("2025-12-02", "128/78", "256 lb", "35.7", "Semaglutide dose stable"),
            ("2026-05-15", "126/76", "252 lb", "35.1", "Annual exam"),
        ],
        "labs": [
            ("A1c", "2024-10-09", "8.9%", "Above goal"),
            ("A1c", "2025-05-13", "8.2%", "Improving"),
            ("A1c", "2026-05-15", "7.6%", "Improving; still above goal"),
            ("LDL-C", "2026-05-15", "74 mg/dL", "Controlled on statin"),
            ("Creatinine", "2026-05-15", "1.42 mg/dL", "Stable CKD 3a range"),
            ("eGFR", "2026-05-15", "58 mL/min/1.73m2", "Stable"),
            ("Urine ACR", "2026-05-15", "74 mg/g", "Moderately increased albuminuria"),
            ("Nicotine/cotinine", "2026-05-15", "Negative", "Supports abstinence"),
            ("PSA", "2026-05-15", "1.1 ng/mL", "Within expected range"),
        ],
        "diagnostics": [
            {
                "date": "2025-11-02",
                "study": "Stress echocardiogram",
                "result": "LVEF 61%, no inducible ischemia, normal wall motion.",
            },
            {
                "date": "2025-11-02",
                "study": "Emergency department ECG/troponins",
                "result": "Normal sinus rhythm; serial troponins negative during chest-pain evaluation.",
            },
            {
                "date": "2022-08-21",
                "study": "Sleep study",
                "result": "Severe obstructive sleep apnea, AHI 31/hr, oxygen nadir 84%; CPAP prescribed.",
            },
            {
                "date": "2024-04-18",
                "study": "Colonoscopy",
                "result": "One 6 mm tubular adenoma removed; repeat recommended in 2029.",
            },
        ],
        "encounters": [
            {
                "date": "2026-05-15",
                "type": "Annual primary-care exam",
                "summary": "No chest pain, dyspnea, syncope, or neurologic deficits. Medication adherence documented. Foot exam normal.",
            },
            {
                "date": "2025-11-02",
                "type": "Emergency department observation",
                "summary": "Atypical chest pain after heavy meal. Cardiac workup negative; discharged with outpatient follow-up.",
            },
            {
                "date": "2023-06-18",
                "type": "Inpatient admission",
                "summary": "Community-acquired pneumonia treated with ceftriaxone/azithromycin; discharged after two midnights without oxygen.",
            },
            {
                "date": "2022-04-11",
                "type": "Outpatient procedure",
                "summary": "Right knee arthroscopy for meniscal tear. Uneventful anesthesia recovery.",
            },
        ],
        "social_history": {
            "tobacco": "Former smoker, approximately 23 pack-years. Quit 2024-08-01. Nicotine/cotinine negative 2026-05-15.",
            "alcohol": "3-4 standard drinks per week; no binge pattern documented.",
            "substances": "Denies non-prescribed opioid, stimulant, or injection drug use.",
            "exercise": "Walks 25-30 minutes four days per week; no exertional chest pain reported.",
            "driving": "No DUI, syncope while driving, or seizure history documented.",
        },
        "family_history": [
            ("Father", "Myocardial infarction at 54; died at 61 from coronary disease"),
            ("Mother", "Breast cancer survivor, hypertension"),
            ("Brother", "Type 2 diabetes mellitus, obesity"),
        ],
        "preventive_care": [
            ("Immunizations", "Influenza 2025, COVID booster 2025, pneumococcal 2024"),
            ("Cancer screening", "Colonoscopy 2024 with small adenoma removed; PSA 1.1 in 2026"),
            ("Diabetes surveillance", "Retinal exam 2025 negative for retinopathy; foot exam normal 2026"),
        ],
        "aps": {
            "physician": "Maya Iyer, MD",
            "practice": "Riverside Family Medicine",
            "records_reviewed": "Primary-care notes, ED observation report, lab trend, medication list, sleep-study summary.",
            "statement": [
                "Applicant is followed regularly for diabetes, hypertension, hyperlipidemia, obesity, obstructive sleep apnea, and stable CKD 3a.",
                "No documented history of myocardial infarction, stroke, heart failure, cancer, chronic liver disease, seizure disorder, or disabling pulmonary disease.",
                "Current clinical stability is fair, with risk concentrated in cardiometabolic disease burden and prior tobacco exposure.",
            ],
            "signed_at": "2026-05-20 15:42",
        },
    }


def draw_header(c: Canvas, title: str, page_num: int, applicant: Dict[str, str]) -> None:
    c.set_fill(0.95, 0.95, 0.95)
    c.rect(MARGIN, PAGE_H - 70, CONTENT_W, 52, fill=True, stroke=False)
    c.set_stroke(0.12, 0.12, 0.12)
    c.set_line_width(1)
    c.rect(MARGIN, PAGE_H - 70, CONTENT_W, 52, fill=False, stroke=True)
    c.text(MARGIN + 8, PAGE_H - 35, "RIVERSIDE FAMILY MEDICINE", font="F2", size=11, color=(0.06, 0.06, 0.06))
    c.text(PAGE_W - MARGIN - 64, PAGE_H - 35, f"PAGE {page_num}", font="F2", size=9, color=(0.06, 0.06, 0.06))
    c.text(MARGIN + 8, PAGE_H - 53, title.upper(), font="F2", size=10.5, color=(0.06, 0.06, 0.06))
    c.text(
        PAGE_W - MARGIN - 210,
        PAGE_H - 64,
        f"{applicant['name']} | MRN {applicant['mrn']}",
        font="F1",
        size=8.2,
        color=(0.06, 0.06, 0.06),
    )
    c.set_stroke(0.2, 0.2, 0.2)
    c.line(MARGIN, PAGE_H - 76, PAGE_W - MARGIN, PAGE_H - 76)
    c.set_fill(0.96, 0.96, 0.96)
    c.rect(0, 0, PAGE_W, 24, fill=True, stroke=False)
    c.set_stroke(0.2, 0.2, 0.2)
    c.line(0, 24, PAGE_W, 24)
    c.text(
        MARGIN,
        8,
        "Synthetic record for testing/demo only. Not for clinical care, legal use, or actual underwriting.",
        font="F2",
        size=7.4,
        color=(0.05, 0.05, 0.05),
    )


def bullet_list(
    c: Canvas,
    x: float,
    y: float,
    items: Sequence[str],
    *,
    max_width: float,
    size: float = 8.2,
    leading: float = 10.8,
) -> float:
    for item in items:
        y = c.wrapped_text(x, y, item, max_width=max_width, leading=leading, font="F1", size=size, bullet=True)
        y -= 1
    return y


def note_box(c: Canvas, x: float, y: float, w: float, h: float, title: str, lines: Sequence[str]) -> float:
    c.set_fill(0.98, 0.98, 0.98)
    c.rect(x, y - h, w, h, fill=True, stroke=False)
    c.set_stroke(0.25, 0.25, 0.25)
    c.rect(x, y - h, w, h, fill=False, stroke=True)
    c.text(x + 8, y - 14, title, font="F2", size=8.8, color=(0.05, 0.05, 0.05))
    ty = y - 27
    for line in lines:
        ty = c.wrapped_text(x + 8, ty, line, max_width=w - 16, leading=10.4, font="F1", size=7.8, bullet=line.startswith("- "))
    return y - h - 10


def render_cover(doc: PDFDocument, record: Dict[str, object], page_num: int) -> int:
    applicant = record["applicant"]  # type: ignore[assignment]
    document = record["document"]  # type: ignore[assignment]
    summary = record["risk_summary"]  # type: ignore[assignment]
    c = Canvas()
    draw_header(c, "Life Insurance Medical History Packet", page_num, applicant)  # type: ignore[arg-type]
    y = PAGE_H - 96
    c.text(MARGIN, y, str(document["title"]), font="F2", size=15, color=(0.04, 0.04, 0.04))
    y -= 22
    y = c.wrapped_text(
        MARGIN,
        y,
        str(document["synthetic_notice"]),
        max_width=CONTENT_W,
        leading=12,
        font="F2",
        size=8.5,
        color=(0.08, 0.08, 0.08),
    )
    y -= 6

    y = draw_section_header(c, MARGIN, y, CONTENT_W, "Applicant and Application Profile")
    y = draw_kv_grid(
        c,
        MARGIN,
        y,
        CONTENT_W,
        [
            ("Applicant", str(applicant["name"])),
            ("Application ID", str(applicant["application_id"])),
            ("DOB / Age", f"{applicant['dob']} / {applicant['age']}"),
            ("Sex", str(applicant["sex"])),
            ("Coverage", str(applicant["requested_coverage"])),
            ("Occupation", str(applicant["occupation"])),
            ("Primary Care", str(applicant["primary_care"])),
            ("Last Exam", str(applicant["last_exam"])),
        ],
        cols=2,
        label_w=88,
    )

    y = draw_section_header(c, MARGIN, y, CONTENT_W, "Demo Underwriting Snapshot")
    y = draw_kv_grid(
        c,
        MARGIN,
        y,
        CONTENT_W,
        [
            ("Demo Risk Band", str(summary["demo_risk_band"])),
            ("Generated On", str(document["generated_on"])),
            ("Document ID", str(document["document_id"])),
            ("Intended Use", "Synthetic demo packet"),
        ],
        cols=2,
        label_w=96,
    )
    y = note_box(
        c,
        MARGIN,
        y,
        CONTENT_W,
        120,
        "Key Risk Drivers",
        [f"- {item}" for item in summary["risk_drivers"][:6]],  # type: ignore[index]
    )
    _ = note_box(
        c,
        MARGIN,
        y,
        CONTENT_W,
        86,
        "Protective Factors",
        [f"- {item}" for item in summary["protective_factors"][:4]],  # type: ignore[index]
    )
    doc.add_page(c.to_bytes(), c.used_images)
    return page_num + 1


def render_history(doc: PDFDocument, record: Dict[str, object], page_num: int) -> int:
    applicant = record["applicant"]  # type: ignore[assignment]
    c = Canvas()
    draw_header(c, "Medical Conditions and Treatment", page_num, applicant)  # type: ignore[arg-type]
    y = PAGE_H - 96

    y = draw_section_header(c, MARGIN, y, CONTENT_W, "Active Medical Conditions")
    condition_rows = [
        (str(item["condition"]), str(item["onset"]), str(item["status"]))  # type: ignore[index]
        for item in record["conditions"]  # type: ignore[index]
    ]
    y = draw_table(c, MARGIN, y, [218, 74, 248], ["Condition", "Onset", "Current Status"], condition_rows, row_h=20, font_size=7.6)

    y = draw_section_header(c, MARGIN, y, CONTENT_W, "Condition Detail Notes")
    detail_lines = [
        f"{item['condition']}: {item['details']}"  # type: ignore[index]
        for item in record["conditions"]  # type: ignore[index]
    ]
    y = bullet_list(c, MARGIN + 8, y, detail_lines, max_width=CONTENT_W - 16, size=7.8, leading=10.2)
    y -= 6

    y = draw_section_header(c, MARGIN, y, CONTENT_W, "Medication Profile")
    y = draw_table(
        c,
        MARGIN,
        y,
        [134, 82, 92, 232],
        ["Medication", "Dose", "Frequency", "Purpose"],
        record["medications"],  # type: ignore[arg-type]
        row_h=19,
        font_size=7.4,
    )

    y = draw_section_header(c, MARGIN, y, CONTENT_W, "Allergies and Intolerances")
    _ = draw_table(c, MARGIN, y, [150, 390], ["Agent", "Reaction"], record["allergies"], row_h=22, font_size=7.8)  # type: ignore[arg-type]
    doc.add_page(c.to_bytes(), c.used_images)
    return page_num + 1


def render_vitals_labs(doc: PDFDocument, record: Dict[str, object], page_num: int) -> int:
    applicant = record["applicant"]  # type: ignore[assignment]
    c = Canvas()
    draw_header(c, "Vitals, Laboratory Trends, and Diagnostics", page_num, applicant)  # type: ignore[arg-type]
    y = PAGE_H - 96

    y = draw_section_header(c, MARGIN, y, CONTENT_W, "Vital Sign Trend")
    y = draw_table(
        c,
        MARGIN,
        y,
        [86, 76, 76, 58, 244],
        ["Date", "BP", "Weight", "BMI", "Clinical Note"],
        record["vitals"],  # type: ignore[arg-type]
        row_h=21,
        font_size=7.5,
    )

    chart_top = y
    draw_line_chart(
        c,
        MARGIN,
        chart_top - 96,
        258,
        86,
        [("A1c", [8.9, 8.2, 7.6], (0.12, 0.12, 0.12))],
        ["10/24", "05/25", "05/26"],
        7.0,
        9.2,
        [7.0, 8.0, 9.0],
        "A1c Trend",
    )
    draw_line_chart(
        c,
        MARGIN + 282,
        chart_top - 96,
        258,
        86,
        [("Weight", [268, 261, 256, 252], (0.12, 0.12, 0.12))],
        ["10/24", "05/25", "12/25", "05/26"],
        248,
        272,
        [250, 260, 270],
        "Weight Trend",
    )
    y = chart_top - 108

    y = draw_section_header(c, MARGIN, y, CONTENT_W, "Laboratory Summary")
    y = draw_table(
        c,
        MARGIN,
        y,
        [94, 84, 94, 268],
        ["Test", "Date", "Result", "Underwriting-Relevant Note"],
        record["labs"],  # type: ignore[arg-type]
        row_h=19,
        font_size=7.4,
    )

    y = draw_section_header(c, MARGIN, y, CONTENT_W, "Diagnostic and Screening History")
    diagnostics = [
        (str(item["date"]), str(item["study"]), str(item["result"]))  # type: ignore[index]
        for item in record["diagnostics"]  # type: ignore[index]
    ]
    _ = draw_table(c, MARGIN, y, [78, 152, 310], ["Date", "Study", "Result"], diagnostics, row_h=22, font_size=7.2)
    doc.add_page(c.to_bytes(), c.used_images)
    return page_num + 1


def render_encounters(doc: PDFDocument, record: Dict[str, object], page_num: int) -> int:
    applicant = record["applicant"]  # type: ignore[assignment]
    c = Canvas()
    draw_header(c, "Encounters, Admissions, and Procedures", page_num, applicant)  # type: ignore[arg-type]
    y = PAGE_H - 96

    y = draw_section_header(c, MARGIN, y, CONTENT_W, "Encounter Timeline")
    for item in record["encounters"]:  # type: ignore[index]
        c.set_stroke(0.3, 0.3, 0.3)
        c.rect(MARGIN, y - 64, CONTENT_W, 60, fill=False, stroke=True)
        c.text(MARGIN + 8, y - 16, f"{item['date']} - {item['type']}", font="F2", size=8.4)  # type: ignore[index]
        c.wrapped_text(MARGIN + 8, y - 31, str(item["summary"]), max_width=CONTENT_W - 16, leading=10.5, font="F1", size=7.9)  # type: ignore[index]
        y -= 70

    y = draw_section_header(c, MARGIN, y, CONTENT_W, "Life Insurance Review Notes")
    y = bullet_list(
        c,
        MARGIN + 8,
        y,
        [
            "No recurrent hospital utilization pattern; one pneumonia admission in 2023 and one negative chest-pain observation in 2025.",
            "No documented disability claim, oxygen dependence, dialysis, malignancy treatment, or transplant evaluation.",
            "Medication fills in primary-care record show no 90-day gaps for diabetes, blood pressure, or statin therapy during the last year.",
            "Applicant reports independent activities of daily living and full-time work without restrictions.",
        ],
        max_width=CONTENT_W - 16,
        size=8.2,
    )
    _ = note_box(
        c,
        MARGIN,
        y - 4,
        CONTENT_W,
        78,
        "Records Still Useful to Request",
        [
            "- Pharmacy fill history for tobacco cessation and cardiometabolic medications.",
            "- Full sleep medicine compliance report if carrier rules require CPAP documentation.",
            "- Repeat renal panel and urine albumin/creatinine ratio if underwriting window exceeds 90 days.",
        ],
    )
    doc.add_page(c.to_bytes(), c.used_images)
    return page_num + 1


def render_social_family(doc: PDFDocument, record: Dict[str, object], page_num: int) -> int:
    applicant = record["applicant"]  # type: ignore[assignment]
    social = record["social_history"]  # type: ignore[assignment]
    c = Canvas()
    draw_header(c, "Social, Family, and Preventive History", page_num, applicant)  # type: ignore[arg-type]
    y = PAGE_H - 96

    y = draw_section_header(c, MARGIN, y, CONTENT_W, "Social and Lifestyle History")
    y = draw_kv_grid(
        c,
        MARGIN,
        y,
        CONTENT_W,
        [
            ("Tobacco", str(social["tobacco"])),
            ("Alcohol", str(social["alcohol"])),
            ("Substances", str(social["substances"])),
            ("Exercise", str(social["exercise"])),
            ("Driving", str(social["driving"])),
        ],
        cols=1,
        label_w=92,
    )

    y = draw_section_header(c, MARGIN, y, CONTENT_W, "Family History")
    y = draw_table(c, MARGIN, y, [120, 420], ["Relative", "History"], record["family_history"], row_h=24, font_size=7.9)  # type: ignore[arg-type]

    y = draw_section_header(c, MARGIN, y, CONTENT_W, "Preventive Care")
    y = draw_table(c, MARGIN, y, [130, 410], ["Domain", "Status"], record["preventive_care"], row_h=28, font_size=7.7)  # type: ignore[arg-type]

    y = draw_section_header(c, MARGIN, y, CONTENT_W, "Underwriter Follow-Up Flags")
    _ = bullet_list(
        c,
        MARGIN + 8,
        y,
        record["risk_summary"]["underwriter_flags"],  # type: ignore[index]
        max_width=CONTENT_W - 16,
        size=8.3,
    )
    doc.add_page(c.to_bytes(), c.used_images)
    return page_num + 1


def render_aps(doc: PDFDocument, record: Dict[str, object], page_num: int) -> int:
    applicant = record["applicant"]  # type: ignore[assignment]
    aps = record["aps"]  # type: ignore[assignment]
    c = Canvas()
    draw_header(c, "Attending Physician Statement Abstract", page_num, applicant)  # type: ignore[arg-type]
    y = PAGE_H - 96

    y = draw_section_header(c, MARGIN, y, CONTENT_W, "Physician Statement")
    y = draw_kv_grid(
        c,
        MARGIN,
        y,
        CONTENT_W,
        [
            ("Physician", str(aps["physician"])),
            ("Practice", str(aps["practice"])),
            ("Records Reviewed", str(aps["records_reviewed"])),
        ],
        cols=1,
        label_w=116,
    )
    y = bullet_list(c, MARGIN + 8, y, aps["statement"], max_width=CONTENT_W - 16, size=8.5, leading=11.5)  # type: ignore[arg-type]
    y -= 8

    y = draw_section_header(c, MARGIN, y, CONTENT_W, "Structured Underwriting Abstract")
    abstract_rows = [
        ("Cardiovascular", "Negative stress echo; no MI, stroke, CHF, or revascularization documented."),
        ("Metabolic", "Diabetes improving but above goal; obesity class II; LDL controlled."),
        ("Renal", "Stable CKD 3a markers; moderate albuminuria."),
        ("Pulmonary/Sleep", "Severe OSA treated with CPAP; no chronic oxygen or COPD."),
        ("Cancer", "No malignancy history documented; age-appropriate screening noted."),
        ("Behavioral", "Former tobacco exposure; mood disorder stable on SSRI."),
        ("Functional", "Independent ADLs and full-time work without restrictions."),
    ]
    y = draw_table(c, MARGIN, y, [130, 410], ["Risk Domain", "Abstract"], abstract_rows, row_h=25, font_size=7.6)

    y = note_box(
        c,
        MARGIN,
        y,
        CONTENT_W,
        86,
        "Demo Conclusion",
        [
            "This synthetic packet supports a demo classification of moderate to elevated underwriting risk.",
            "The label is based on cardiometabolic burden, CKD 3a, obesity, sleep apnea, and former tobacco exposure.",
            "This is not an actual underwriting decision and must not be used for a real applicant.",
        ],
    )
    draw_signature_block(c, MARGIN + 8, max(56, y + 12), 280, str(aps["physician"]), "Attending Physician", str(aps["signed_at"]))
    doc.add_page(c.to_bytes(), c.used_images)
    return page_num + 1


def render_record(record: Dict[str, object], pdf_path: Path, json_path: Path) -> None:
    doc = PDFDocument()
    page_num = 1
    page_num = render_cover(doc, record, page_num)
    page_num = render_history(doc, record, page_num)
    page_num = render_vitals_labs(doc, record, page_num)
    page_num = render_encounters(doc, record, page_num)
    page_num = render_social_family(doc, record, page_num)
    page_num = render_aps(doc, record, page_num)
    _ = page_num
    doc.save(str(pdf_path))

    json_path.parent.mkdir(parents=True, exist_ok=True)
    with json_path.open("w", encoding="utf-8") as f:
        json.dump(record, f, indent=2)


def main() -> None:
    root = Path(os.getcwd())
    out_dir = root / "Life Insurance Synthetic Records"
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = "life_insurance_medical_history_case_001"
    pdf_path = out_dir / f"{stem}.pdf"
    json_path = out_dir / f"{stem}.json"
    record = make_record()
    render_record(record, pdf_path, json_path)
    print(f"Wrote PDF: {pdf_path}")
    print(f"Wrote JSON: {json_path}")


if __name__ == "__main__":
    main()
