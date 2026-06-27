#!/usr/bin/env python3
"""
ATS-friendly resume generator for Sameer Sheikh
Outputs:
  ats_resume.pdf   - real selectable text via ReportLab (NOT image-based)
  ats_resume.docx  - Word document via python-docx
  ats_resume.txt   - plain text
  ats_report.txt   - text-extraction verification report
"""

import os
from xml.sax.saxutils import escape

OUTPUT_DIR = r"c:\Users\HP\Videos\Sameer Sheikh Resume"

# ── CONTENT ─────────────────────────────────────────────────────────────────

NAME    = "Sameer Sheikh"
TITLE   = "Senior Data Scientist  |  Applied AI Engineer"
CONTACT = ("sameersheikh3999@gmail.com  |  +92 309 5374580  |  Islamabad, Pakistan  |  "
           "linkedin.com/in/sameersheikh  |  github.com/sameersheikh3999")

SUMMARY = (
    "Senior Data Scientist and Applied AI Engineer with 4+ years of experience building "
    "end-to-end data pipelines, dashboards, predictive models, and AI-powered analytics "
    "systems across EdTech, FinTech, and impact analytics domains. Skilled in Python, SQL, "
    "BigQuery, Power BI, machine learning, and large language model applications including "
    "NL2SQL, RAG, and AI scoring workflows. Currently leading analytics at Taleemabad while "
    "completing an MS in Artificial Intelligence at NUST, with thesis research in deep "
    "learning-based breast cancer risk prediction using longitudinal medical imaging. Strong "
    "track record of translating complex datasets into decision-ready insights for policy, "
    "product, and operations stakeholders."
)

SKILLS = [
    ("Languages",
     "Python, SQL, JavaScript"),
    ("Machine Learning and AI",
     "Machine Learning, Deep Learning, Scikit-learn, PyTorch, TensorFlow, Predictive Analytics, "
     "Statistical Modeling, A/B Testing, EDA, Feature Engineering, Classification, Regression, "
     "Clustering, Anomaly Detection"),
    ("Generative AI and LLMs",
     "LLMs, RAG, NL2SQL, FAISS, Prompt Engineering, Semantic Search, LLaMA, Groq API, Gemma, "
     "Claude, Gemini"),
    ("Data Engineering",
     "ETL Pipelines, Data Pipelines, BigQuery, PostgreSQL, MySQL, Google Cloud, Automation, "
     "Data Modeling"),
    ("BI and Visualization",
     "Power BI, DAX, Looker Studio, Tableau, Data Visualization, Dashboard Design, KPI Reporting"),
    ("Frameworks and Tools",
     "Pandas, NumPy, OpenCV, FastAPI, Flask, Streamlit, Docker, Git, GitHub, Jupyter Notebook"),
    ("Computer Vision and Medical AI",
     "Computer Vision, Medical Imaging, Image Registration, Longitudinal Modeling, Risk Prediction, "
     "Model Calibration"),
]

EXPERIENCE = [
    {
        "role":  "Senior Data Scientist",
        "org":   "Taleemabad / Orenda Project",
        "loc":   "Islamabad, Pakistan",
        "dates": "Dec 2023 - Present",
        "bullets": [
            "Designed and maintained automated Power BI dashboards with DAX measures tracking teacher "
            "training, app usage, lesson-plan completion, and school-level performance across 300+ public "
            "schools in Pakistan, Tanzania, and Sri Lanka.",
            "Built Python and BigQuery ETL pipelines to automate ingestion, transformation, validation, "
            "and reporting of education, coaching, and engagement datasets at scale.",
            "Conducted advanced EDA and statistical impact analysis on ASER baseline and endline "
            "assessments to evaluate student learning outcomes and measure intervention effectiveness "
            "across regions.",
            "Developed an end-to-end NL2SQL system using LLaMA-70B, Groq API, and BigQuery with "
            "FAISS-based semantic retrieval, enabling non-technical staff to query organizational data "
            "in natural language.",
            "Built LLM-powered transcript scoring workflows to evaluate classroom observations against "
            "coaching quality frameworks; integrated local LLaMA and Gemma fallback to reduce cloud "
            "API costs.",
            "Performed teacher segmentation and behavioral analysis identifying training engagement "
            "patterns, lesson-plan adoption trends, and school-level performance gaps across six regions.",
            "Supported teacher promotion policy analytics including CGPA logic, ACR systems, student "
            "and teacher report cards, ranking algorithms, and data validation pipelines for government "
            "policy teams.",
            "Reduced manual reporting overhead by building reusable BigQuery pipelines and dashboard "
            "templates adopted across multiple education programs.",
        ],
    },
    {
        "role":  "Senior Data Analyst",
        "org":   "Hired International",
        "loc":   "Islamabad, Pakistan",
        "dates": "Sep 2021 - Nov 2023",
        "bullets": [
            "Built automated ETL pipelines to clean, transform, and consolidate loan applicant, call "
            "center, marketing, and operations datasets for recurring business reporting.",
            "Developed executive Power BI dashboards with DAX to monitor loan applications, revenue "
            "trends, agent performance, and operational KPIs for senior leadership.",
            "Wrote optimized SQL queries for data extraction, KPI generation, transformation, and "
            "monthly reporting, improving report turnaround time.",
            "Conducted EDA and customer behavior analysis to identify key drivers of loan disbursements, "
            "repayment behavior, and marketing performance.",
            "Applied K-means clustering to segment call center agents by performance for targeted "
            "coaching; built logistic regression models for churn prediction and credit risk "
            "classification.",
        ],
    },
    {
        "role":  "AI and Data Science Consultant",
        "org":   "Freelance / Upwork",
        "loc":   "Remote",
        "dates": "Sep 2020 - Present",
        "bullets": [
            "Delivered Power BI dashboards, Python automation scripts, SQL reporting pipelines, and "
            "machine learning models for clients across education, fintech, and operations verticals.",
            "Built NL2SQL workflows and AI-powered data assistant prototypes for non-technical business "
            "stakeholders; completed computer vision and deep learning projects for image classification.",
        ],
    },
]

PROJECTS = [
    {
        "name":  "Natural Language to SQL Analytics Assistant",
        "stack": "Python, LLaMA-70B, Groq API, BigQuery, FAISS, SQL",
        "bullets": [
            "Designed an end-to-end NL2SQL pipeline converting natural language questions into safe, "
            "executable SQL queries, enabling non-technical teams to independently query large "
            "organizational datasets.",
            "Implemented a FAISS vector database for schema embedding storage and semantic similarity "
            "search for context-aware table and column retrieval.",
            "Integrated a SQL validation and correction layer to enforce safe query patterns, handle "
            "edge cases, and improve execution reliability.",
        ],
    },
    {
        "name":  "RDF Education Impact Dashboard",
        "stack": "Power BI, BigQuery, SQL, Python, DAX",
        "bullets": [
            "Built a multi-region Power BI dashboard tracking coaching sessions, teacher engagement, "
            "lesson-plan completion, and student learning outcomes across Pakistan and international "
            "programs.",
            "Automated data refresh using BigQuery pipelines, enabling real-time visibility for field "
            "operations and policy decision-makers.",
        ],
    },
    {
        "name":  "Digital Coach AI Scoring Workflow",
        "stack": "Python, LLMs, LLaMA, Gemma, Groq API",
        "bullets": [
            "Developed a transcript-level AI scoring pipeline to evaluate classroom observations "
            "against structured teaching quality frameworks at scale.",
            "Combined rule-based and LLM scoring with local Gemma and LLaMA fallback, reducing cloud "
            "API costs while maintaining evaluation accuracy.",
        ],
    },
    {
        "name":  "Breast Cancer Risk Prediction (MS Research)",
        "stack": "PyTorch, Deep Learning, Medical Imaging, Python",
        "bullets": [
            "Built a longitudinal deep learning framework for breast cancer risk prediction using "
            "current and prior mammographic exams across 1-5 year prediction horizons.",
            "Designed multi-view fusion (CC + MLO), ROI-based modeling, bilateral analysis, and "
            "clinical variable integration (age, breast density).",
            "Performed race-stratified evaluation and zero-shot external validation on CSAW-CC to "
            "assess cross-site domain generalizability.",
        ],
    },
]

RESEARCH = [
    {
        "role":   "MS AI Thesis Researcher",
        "org":    "NUST SEECS",
        "loc":    "Islamabad, Pakistan",
        "dates":  "Jan 2023 - Apr 2025",
        "thesis": "Thesis: AI-Driven Early Breast Cancer Risk Prediction Using Longitudinal Mammograms",
        "bullets": [
            "Developed a deep learning framework for breast cancer risk prediction using current and "
            "prior mammograms with longitudinal image registration, alignment, and multi-view fusion "
            "(CC and MLO views).",
            "Designed global-local feature modeling, ROI extraction, bilateral analysis, and clinical "
            "variable extensions; conducted full ablation studies across all model components.",
            "Evaluated using C-index, AUC, Brier score, and calibration analysis; performed "
            "race-stratified subgroup analysis and zero-shot external validation on CSAW-CC for "
            "domain-shift assessment.",
        ],
    },
]

EDUCATION = [
    {
        "degree": "MS Artificial Intelligence",
        "school": "National University of Sciences and Technology (NUST SEECS)",
        "loc":    "Islamabad",
        "dates":  "Jan 2023 - Apr 2025",
        "detail": [
            "Thesis: AI-Driven Early Breast Cancer Risk Prediction Using Longitudinal Mammograms",
            "Coursework: Machine Learning, Deep Learning, Artificial Intelligence, Big Data Analytics",
        ],
    },
    {
        "degree": "BE Mechatronics Engineering",
        "school": "Air University",
        "loc":    "Islamabad",
        "dates":  "2017 - 2021",
        "detail": [
            "Relevant: Robotics, Control Systems, Embedded Systems, Automation, Programming, "
            "Engineering Mathematics",
        ],
    },
]

CERTIFICATIONS = [
    "IBM Data Science Professional Certificate  -  Coursera / IBM",
]


# ── PDF ──────────────────────────────────────────────────────────────────────

def build_pdf():
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, KeepTogether
    from reportlab.lib.colors import HexColor
    from reportlab.lib.enums import TA_LEFT

    NAVY  = HexColor("#1a2c4e")
    BLUE  = HexColor("#1a56a0")
    DARK  = HexColor("#1f2937")
    MUTED = HexColor("#374151")
    LGRAY = HexColor("#6b7280")
    BRDR  = HexColor("#cbd5e1")

    # All text styles use built-in Helvetica family (guaranteed in every PDF reader)
    # Sizes/leading tuned to fit content on exactly 2 A4 pages
    sty = {
        "name": ParagraphStyle("name",
            fontName="Helvetica-Bold", fontSize=19,
            textColor=NAVY, leading=22, spaceAfter=2),
        "title": ParagraphStyle("title",
            fontName="Helvetica", fontSize=10,
            textColor=BLUE, leading=13, spaceAfter=1),
        "contact": ParagraphStyle("contact",
            fontName="Helvetica", fontSize=8.2,
            textColor=MUTED, leading=11, spaceAfter=1),
        "sechead": ParagraphStyle("sechead",
            fontName="Helvetica-Bold", fontSize=8,
            textColor=NAVY, leading=10,
            spaceBefore=5, spaceAfter=1),
        "summary": ParagraphStyle("summary",
            fontName="Helvetica", fontSize=8.5,
            textColor=MUTED, leading=12.5, spaceAfter=0),
        "skill": ParagraphStyle("skill",
            fontName="Helvetica", fontSize=8.2,
            textColor=MUTED, leading=12, spaceAfter=0),
        "role": ParagraphStyle("role",
            fontName="Helvetica-Bold", fontSize=9.2,
            textColor=DARK, leading=12, spaceAfter=0),
        "org": ParagraphStyle("org",
            fontName="Helvetica", fontSize=8.8,
            textColor=BLUE, leading=11.5, spaceAfter=0),
        "dates": ParagraphStyle("dates",
            fontName="Helvetica", fontSize=7.8,
            textColor=LGRAY, leading=10.5, spaceAfter=1),
        "bullet": ParagraphStyle("bullet",
            fontName="Helvetica", fontSize=8.2,
            textColor=MUTED, leading=11.5,
            leftIndent=11, firstLineIndent=-7,
            spaceAfter=1.0),
        "projname": ParagraphStyle("projname",
            fontName="Helvetica-Bold", fontSize=8.8,
            textColor=DARK, leading=11.5, spaceAfter=0),
        "projstack": ParagraphStyle("projstack",
            fontName="Helvetica-Oblique", fontSize=7.8,
            textColor=LGRAY, leading=10.5, spaceAfter=1.5),
        "thesis": ParagraphStyle("thesis",
            fontName="Helvetica-BoldOblique", fontSize=8.2,
            textColor=DARK, leading=11.5, spaceAfter=1.5),
        "edudetail": ParagraphStyle("edudetail",
            fontName="Helvetica", fontSize=8,
            textColor=MUTED, leading=11.5, spaceAfter=0.5),
        "cert": ParagraphStyle("cert",
            fontName="Helvetica", fontSize=8.2,
            textColor=MUTED, leading=12),
    }

    def blt(text):
        return Paragraph(f"•  {escape(text)}", sty["bullet"])

    def sechead(title):
        return [
            Spacer(1, 1 * mm),
            Paragraph(title.upper(), sty["sechead"]),
            HRFlowable(width="100%", thickness=0.8, color=BRDR,
                       spaceBefore=1, spaceAfter=4),
        ]

    story = []

    # Header
    story.append(Paragraph(escape(NAME), sty["name"]))
    story.append(Paragraph(escape(TITLE), sty["title"]))
    story.append(Paragraph(escape(CONTACT), sty["contact"]))
    story.append(Spacer(1, 1 * mm))
    story.append(HRFlowable(width="100%", thickness=1.5, color=NAVY,
                             spaceBefore=0, spaceAfter=0))

    # Summary
    story += sechead("Professional Summary")
    story.append(Paragraph(escape(SUMMARY), sty["summary"]))

    # Skills
    story += sechead("Technical Skills")
    for cat, items in SKILLS:
        story.append(Paragraph(
            f"<b>{escape(cat)}:</b>  {escape(items)}", sty["skill"]))

    # Experience
    story += sechead("Work Experience")
    for exp in EXPERIENCE:
        header_block = [
            Spacer(1, 1.5 * mm),
            Paragraph(escape(exp["role"]), sty["role"]),
            Paragraph(f"{escape(exp['org'])}  -  {escape(exp['loc'])}", sty["org"]),
            Paragraph(escape(exp["dates"]), sty["dates"]),
        ]
        bullet_block = [blt(b) for b in exp["bullets"]]
        # Keep role header + first bullet together to avoid orphan headers
        story.append(KeepTogether(header_block + bullet_block[:1]))
        story += bullet_block[1:]

    # Projects
    story += sechead("Selected Projects")
    for proj in PROJECTS:
        block = [
            Spacer(1, 1.5 * mm),
            Paragraph(escape(proj["name"]), sty["projname"]),
            Paragraph(escape(proj["stack"]), sty["projstack"]),
        ] + [blt(b) for b in proj["bullets"]]
        # Keep project name+stack+first bullet together; rest flows freely
        story.append(KeepTogether(block[:3]))
        story += block[3:]

    # Research
    story += sechead("Research Experience")
    for r in RESEARCH:
        header_block = [
            Spacer(1, 1.5 * mm),
            Paragraph(escape(r["role"]), sty["role"]),
            Paragraph(f"{escape(r['org'])}  -  {escape(r['loc'])}", sty["org"]),
            Paragraph(escape(r["dates"]), sty["dates"]),
            Paragraph(escape(r["thesis"]), sty["thesis"]),
        ]
        bullet_block = [blt(b) for b in r["bullets"]]
        story.append(KeepTogether(header_block + bullet_block[:1]))
        story += bullet_block[1:]

    # Education
    story += sechead("Education")
    for edu in EDUCATION:
        block = [
            Spacer(1, 1.5 * mm),
            Paragraph(escape(edu["degree"]), sty["role"]),
            Paragraph(f"{escape(edu['school'])}  -  {escape(edu['loc'])}", sty["org"]),
            Paragraph(escape(edu["dates"]), sty["dates"]),
        ] + [Paragraph(escape(d), sty["edudetail"]) for d in edu["detail"]]
        story.append(KeepTogether(block))

    # Certifications
    story += sechead("Certifications")
    for cert in CERTIFICATIONS:
        story.append(Paragraph(escape(cert), sty["cert"]))

    pdf_path = os.path.join(OUTPUT_DIR, "ats_resume.pdf")
    doc = SimpleDocTemplate(
        pdf_path, pagesize=A4,
        leftMargin=15 * mm, rightMargin=15 * mm,
        topMargin=13 * mm, bottomMargin=12 * mm,
    )
    doc.build(story)
    print(f"[OK] PDF  -> {pdf_path}")
    return pdf_path


# ── DOCX ─────────────────────────────────────────────────────────────────────

def build_docx():
    from docx import Document
    from docx.shared import Pt, Cm, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement

    NAVY  = RGBColor(0x1a, 0x2c, 0x4e)
    BLUE  = RGBColor(0x1a, 0x56, 0xa0)
    DARK  = RGBColor(0x1f, 0x29, 0x37)
    MUTED = RGBColor(0x37, 0x41, 0x51)
    LGRAY = RGBColor(0x6b, 0x72, 0x80)

    doc = Document()

    # Remove default styles' extra spacing
    doc.styles["Normal"].paragraph_format.space_before = Pt(0)
    doc.styles["Normal"].paragraph_format.space_after  = Pt(0)
    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(10)

    sec = doc.sections[0]
    sec.left_margin   = Cm(1.9)
    sec.right_margin  = Cm(1.9)
    sec.top_margin    = Cm(1.8)
    sec.bottom_margin = Cm(1.5)

    def add_para(text="", bold=False, italic=False, size=10,
                 color=None, sb=0, sa=3, align=WD_ALIGN_PARAGRAPH.LEFT):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_before = Pt(sb)
        p.paragraph_format.space_after  = Pt(sa)
        if text:
            r = p.add_run(text)
            r.bold = bold
            r.italic = italic
            r.font.name = "Calibri"
            r.font.size = Pt(size)
            if color:
                r.font.color.rgb = color
        return p

    def add_hr(color_hex="CBD5E1", thickness=4):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after  = Pt(2)
        pPr = p._p.get_or_add_pPr()
        pBdr = OxmlElement("w:pBdr")
        bottom = OxmlElement("w:bottom")
        bottom.set(qn("w:val"), "single")
        bottom.set(qn("w:sz"), str(thickness))
        bottom.set(qn("w:space"), "1")
        bottom.set(qn("w:color"), color_hex)
        pBdr.append(bottom)
        pPr.append(pBdr)

    def sechead(title):
        add_para(title.upper(), bold=True, size=8.5, color=NAVY, sb=6, sa=1)
        add_hr("CBD5E1", 4)

    def add_bullet(text):
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after  = Pt(1)
        r = p.add_run(text)
        r.font.name  = "Calibri"
        r.font.size  = Pt(9)
        r.font.color.rgb = MUTED

    # ── Header ──
    add_para(NAME,    bold=True, size=20, color=NAVY, sb=0, sa=2)
    add_para(TITLE,   size=10.5, color=BLUE, sb=0, sa=2)
    add_para(CONTACT, size=8.5,  color=MUTED, sb=0, sa=3)
    add_hr("1a2c4e", 12)

    # ── Summary ──
    sechead("Professional Summary")
    add_para(SUMMARY, size=9, color=MUTED, sb=2, sa=2)

    # ── Skills ──
    sechead("Technical Skills")
    for cat, items in SKILLS:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after  = Pt(1)
        r_cat = p.add_run(f"{cat}: ")
        r_cat.bold = True
        r_cat.font.name = "Calibri"
        r_cat.font.size = Pt(9)
        r_cat.font.color.rgb = DARK
        r_val = p.add_run(items)
        r_val.font.name = "Calibri"
        r_val.font.size = Pt(9)
        r_val.font.color.rgb = MUTED

    # ── Experience ──
    sechead("Work Experience")
    for exp in EXPERIENCE:
        add_para(exp["role"],   bold=True, size=9.5, color=DARK, sb=5, sa=0)
        add_para(f"{exp['org']}  -  {exp['loc']}", size=9, color=BLUE, sb=0, sa=0)
        add_para(exp["dates"],  size=8, color=LGRAY, sb=0, sa=2)
        for b in exp["bullets"]:
            add_bullet(b)

    # ── Projects ──
    sechead("Selected Projects")
    for proj in PROJECTS:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(5)
        p.paragraph_format.space_after  = Pt(0)
        r_name = p.add_run(proj["name"])
        r_name.bold = True
        r_name.font.name = "Calibri"
        r_name.font.size = Pt(9.2)
        r_name.font.color.rgb = DARK
        r_stk = p.add_run(f"  |  {proj['stack']}")
        r_stk.italic = True
        r_stk.font.name = "Calibri"
        r_stk.font.size = Pt(8)
        r_stk.font.color.rgb = LGRAY
        for b in proj["bullets"]:
            add_bullet(b)

    # ── Research ──
    sechead("Research Experience")
    for r in RESEARCH:
        add_para(r["role"],  bold=True, size=9.5, color=DARK, sb=5, sa=0)
        add_para(f"{r['org']}  -  {r['loc']}", size=9, color=BLUE, sb=0, sa=0)
        add_para(r["dates"], size=8, color=LGRAY, sb=0, sa=1)
        add_para(r["thesis"], bold=True, italic=True, size=8.8, color=DARK, sb=1, sa=2)
        for b in r["bullets"]:
            add_bullet(b)

    # ── Education ──
    sechead("Education")
    for edu in EDUCATION:
        add_para(edu["degree"], bold=True, size=9.5, color=DARK, sb=5, sa=0)
        add_para(f"{edu['school']}  -  {edu['loc']}", size=9, color=BLUE, sb=0, sa=0)
        add_para(edu["dates"], size=8, color=LGRAY, sb=0, sa=1)
        for d in edu["detail"]:
            add_para(d, size=8.8, color=MUTED, sb=0, sa=1)

    # ── Certifications ──
    sechead("Certifications")
    for cert in CERTIFICATIONS:
        add_para(cert, size=9, color=MUTED, sb=2, sa=0)

    docx_path = os.path.join(OUTPUT_DIR, "ats_resume.docx")
    doc.save(docx_path)
    print(f"[OK] DOCX -> {docx_path}")
    return docx_path


# ── TXT ──────────────────────────────────────────────────────────────────────

def build_txt():
    W = 72
    lines = []

    def rule(char="="):
        lines.append(char * W)

    def section(title):
        lines.append("")
        lines.append(title.upper())
        lines.append("-" * len(title))

    lines.append(NAME)
    lines.append(TITLE)
    lines.append(CONTACT)
    rule("=")

    section("Professional Summary")
    lines.append(SUMMARY)

    section("Technical Skills")
    for cat, items in SKILLS:
        lines.append(f"{cat}: {items}")

    section("Work Experience")
    for exp in EXPERIENCE:
        lines.append("")
        lines.append(exp["role"])
        lines.append(f"{exp['org']}  |  {exp['loc']}  |  {exp['dates']}")
        for b in exp["bullets"]:
            lines.append(f"  - {b}")

    section("Selected Projects")
    for proj in PROJECTS:
        lines.append("")
        lines.append(f"{proj['name']}")
        lines.append(f"Stack: {proj['stack']}")
        for b in proj["bullets"]:
            lines.append(f"  - {b}")

    section("Research Experience")
    for r in RESEARCH:
        lines.append("")
        lines.append(r["role"])
        lines.append(f"{r['org']}  |  {r['loc']}  |  {r['dates']}")
        lines.append(r["thesis"])
        for b in r["bullets"]:
            lines.append(f"  - {b}")

    section("Education")
    for edu in EDUCATION:
        lines.append("")
        lines.append(edu["degree"])
        lines.append(f"{edu['school']}  |  {edu['loc']}  |  {edu['dates']}")
        for d in edu["detail"]:
            lines.append(f"  {d}")

    section("Certifications")
    for cert in CERTIFICATIONS:
        lines.append(cert)

    txt_path = os.path.join(OUTPUT_DIR, "ats_resume.txt")
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"[OK] TXT  -> {txt_path}")
    return txt_path


# ── VERIFY ───────────────────────────────────────────────────────────────────

def verify_pdf(pdf_path):
    import pypdf

    reader = pypdf.PdfReader(pdf_path)
    full_text = ""
    for page in reader.pages:
        full_text += (page.extract_text() or "")

    required = [
        ("Sameer Sheikh",      "Sameer Sheikh"),
        ("Senior Data Scientist", "Senior Data Scientist"),
        ("Python",             "Python"),
        ("SQL",                "SQL"),
        ("BigQuery",           "BigQuery"),
        ("Power BI",           "Power BI"),
        ("Machine Learning",   "Machine Learning"),
        ("Work Experience",    "WORK EXPERIENCE"),
        ("Education",          "EDUCATION"),
        ("Deep Learning",      "Deep Learning"),
        ("NL2SQL",             "NL2SQL"),
        ("ETL",                "ETL"),
        ("FAISS",              "FAISS"),
        ("PyTorch",            "PyTorch"),
        ("Docker",             "Docker"),
    ]

    results = []
    for label, token in required:
        found = token.upper() in full_text.upper()
        results.append((label, found))

    passed = sum(1 for _, ok in results if ok)
    total  = len(results)

    # Write report
    report_lines = [
        "ATS RESUME VERIFICATION REPORT",
        "=" * 50,
        "",
        "FILES GENERATED",
        "-" * 30,
        f"  ats_resume.pdf   - ReportLab PDF with real selectable text",
        f"  ats_resume.docx  - Word document (python-docx)",
        f"  ats_resume.txt   - Plain text",
        "",
        "ATS ISSUES FIXED",
        "-" * 30,
        "  1. Removed html2canvas image-based PDF export (was producing",
        "     rasterised pages with zero extractable text).",
        "  2. Replaced two-column sidebar layout with single-column flow.",
        "  3. Removed all icons, SVG graphics, and decorative elements.",
        "  4. Removed skill chips/tags - replaced with plain comma-separated text.",
        "  5. Built PDF with ReportLab Platypus using Helvetica (built-in PDF font)",
        "     - every character is a real PDF text glyph, not a pixel.",
        "  6. Used standard semantic section headings parseable by all ATS.",
        "  7. Bullet points use plain Unicode bullet (U+2022) in a Paragraph",
        "     flowable - fully selectable and copy-pasteable.",
        "  8. DOCX uses native Word paragraph/run structure - no text boxes.",
        "  9. TXT is 100% ASCII-safe plain text.",
        "",
        "TEXT EXTRACTION VERIFICATION (pypdf)",
        "-" * 30,
        f"  Pages in PDF : {len(reader.pages)}",
        f"  Characters   : {len(full_text)}",
        "",
    ]

    for label, ok in results:
        status = "PASS" if ok else "FAIL"
        report_lines.append(f"  [{status}]  {label}")

    report_lines += [
        "",
        f"  Result: {passed}/{total} checks passed",
        "",
        "CONCLUSION",
        "-" * 30,
    ]
    if passed == total:
        report_lines.append(
            "  All required keywords were successfully extracted from the PDF.")
        report_lines.append(
            "  The PDF is fully ATS-readable with selectable, copyable text.")
    else:
        failed = [label for label, ok in results if not ok]
        report_lines.append(f"  WARNING: {total - passed} keywords not found: {failed}")

    report_lines += [
        "",
        "HOW TO VERIFY MANUALLY",
        "-" * 30,
        "  1. Open ats_resume.pdf in any PDF reader.",
        "  2. Press Ctrl+A to select all text - if text highlights, it is",
        "     selectable (not image-based).",
        "  3. Press Ctrl+C and paste into Notepad - all text should appear.",
        "  4. Upload to https://resumeworded.com or https://jobscan.co to",
        "     confirm ATS compatibility score.",
    ]

    report_path = os.path.join(OUTPUT_DIR, "ats_report.txt")
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(report_lines))

    print("\n" + "\n".join(report_lines))
    return passed == total


# ── MAIN ─────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("Generating ATS resume files...\n")
    pdf_path  = build_pdf()
    docx_path = build_docx()
    txt_path  = build_txt()
    print()
    ok = verify_pdf(pdf_path)
    print(f"\n{'SUCCESS' if ok else 'CHECK REPORT'}: see ats_report.txt")
