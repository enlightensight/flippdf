import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        if self._pageNumber > 1:
            # Header background bar
            self.setFillColor(colors.HexColor("#15161A"))
            self.rect(0, 750, 612, 42, fill=True, stroke=False)
            
            # Header text
            self.setFillColor(colors.white)
            self.setFont("Helvetica-Bold", 10)
            self.drawString(36, 765, "ANRONIX TECHNOLOGIES")
            self.setFont("Helvetica", 9)
            self.setFillColor(colors.HexColor("#0AC994"))
            self.drawRightString(576, 765, "AI Built For Your Industry")

            # Top Accent Line
            self.setStrokeColor(colors.HexColor("#0AC994"))
            self.setLineWidth(2)
            self.line(0, 750, 612, 750)

            # Footer
            self.setStrokeColor(colors.HexColor("#E2E8F0"))
            self.setLineWidth(1)
            self.line(36, 45, 576, 45)

            self.setFont("Helvetica", 8)
            self.setFillColor(colors.HexColor("#64748B"))
            self.drawString(36, 30, "Confidential | Anronix Technologies © 2026 | www.anronix.com")
            page_text = f"Page {self._pageNumber} of {page_count}"
            self.drawRightString(576, 30, page_text)
        self.restoreState()


def create_anronix_pdf(filename):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=36,
        rightMargin=36,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    # Custom styles
    primary_color = colors.HexColor("#15161A")
    accent_teal = colors.HexColor("#0AC994")
    accent_blue = colors.HexColor("#1D4ED8")
    text_dark = colors.HexColor("#1E293B")
    text_muted = colors.HexColor("#475569")
    bg_light = colors.HexColor("#F8FAFC")

    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=32,
        leading=38,
        textColor=colors.white,
        alignment=0,
        spaceAfter=15
    )

    subtitle_style = ParagraphStyle(
        'CoverSubTitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=16,
        leading=22,
        textColor=accent_teal,
        alignment=0,
        spaceAfter=25
    )

    h1_style = ParagraphStyle(
        'Header1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=primary_color,
        spaceBefore=12,
        spaceAfter=10
    )

    h2_style = ParagraphStyle(
        'Header2',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=accent_teal,
        spaceBefore=8,
        spaceAfter=6
    )

    body_style = ParagraphStyle(
        'BodyTextCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=15,
        textColor=text_dark,
        spaceAfter=8
    )

    body_bold = ParagraphStyle(
        'BodyBoldCustom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=15,
        textColor=primary_color,
        spaceAfter=8
    )

    story = []

    # =================PAGE 1: COVER PAGE=================
    cover_table_data = [
        [
            Paragraph("<b>ANRONIX</b> TECHNOLOGIES", ParagraphStyle('Logo', fontName='Helvetica-Bold', fontSize=18, textColor=accent_teal)),
            Paragraph("<b>COMPANY PROFILE 2026</b>", ParagraphStyle('ProfileTag', fontName='Helvetica-Bold', fontSize=10, textColor=colors.HexColor("#94A3B8"), alignment=2))
        ]
    ]
    t_header = Table(cover_table_data, colWidths=[300, 240])
    t_header.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(t_header)
    story.append(HRFlowable(width="100%", thickness=2, color=accent_teal, spaceAfter=40))

    # Hero Box
    hero_content = [
        Spacer(1, 40),
        Paragraph("AI Built for Your Industry, Not Just Your Data", title_style),
        Paragraph("Empowering modern enterprises with custom AI agents, automated workflows, and industry-compliant machine learning architectures.", subtitle_style),
        Spacer(1, 30),
        Paragraph("<font color='#0AC994'>✦ Conversational AI</font>  &nbsp;&nbsp;|&nbsp;&nbsp; <font color='#0AC994'>✦ Agentic Systems</font>  &nbsp;&nbsp;|&nbsp;&nbsp; <font color='#0AC994'>✦ Enterprise Integration</font>", ParagraphStyle('Pills', fontName='Helvetica-Bold', fontSize=10, textColor=colors.white)),
        Spacer(1, 40),
    ]
    
    hero_table = Table([[hero_content]], colWidths=[540])
    hero_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), primary_color),
        ('LEFTPADDING', (0,0), (-1,-1), 30),
        ('RIGHTPADDING', (0,0), (-1,-1), 30),
        ('TOPPADDING', (0,0), (-1,-1), 20),
        ('BOTTOMPADDING', (0,0), (-1,-1), 20),
        ('CORNERPAD', (0,0), (-1,-1), 8),
    ]))
    story.append(hero_table)

    story.append(Spacer(1, 40))

    # Overview Cards
    overview_data = [
        [
            Paragraph("<b>3+ Years</b><br/><font color='#64748B' size='8'>Proven Excellence</font>", ParagraphStyle('Stat1', alignment=1)),
            Paragraph("<b>100% Secure</b><br/><font color='#64748B' size='8'>Compliance First</font>", ParagraphStyle('Stat2', alignment=1)),
            Paragraph("<b>24 / 7</b><br/><font color='#64748B' size='8'>Autonomous Operations</font>", ParagraphStyle('Stat3', alignment=1)),
        ]
    ]
    overview_table = Table(overview_data, colWidths=[180, 180, 180])
    overview_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), bg_light),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 15),
        ('BOTTOMPADDING', (0,0), (-1,-1), 15),
        ('LINEBEFORE', (1,0), (1,0), 1, colors.HexColor("#CBD5E1")),
        ('LINEBEFORE', (2,0), (2,0), 1, colors.HexColor("#CBD5E1")),
    ]))
    story.append(overview_table)

    story.append(Spacer(1, 50))
    story.append(Paragraph("<b>Website:</b> https://anronix.com &nbsp;&nbsp;&bull;&nbsp;&nbsp; <b>Email:</b> sales@anronix.com &nbsp;&nbsp;&bull;&nbsp;&nbsp; <b>Phone:</b> +91 93270 02028", ParagraphStyle('ContactFooter', fontName='Helvetica', fontSize=9, alignment=1, textColor=text_muted)))

    story.append(PageBreak())

    # =================PAGE 2: EXECUTIVE SUMMARY & WHY ANRONIX=================
    story.append(Paragraph("Executive Summary", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=accent_teal, spaceAfter=15))

    story.append(Paragraph(
        "<b>Anronix Technologies</b> is a premier AI engineering and solution provider specializing in custom artificial intelligence systems. "
        "Unlike generic LLMs and off-the-shelf chatbots, Anronix builds custom AI architectures engineered around proprietary enterprise workflows, strictly adhering to regulatory compliance standards.",
        body_style
    ))
    story.append(Paragraph(
        "We move AI beyond basic prototypes and hype into production-grade systems that deliver tangible ROI, process acceleration, and cost reduction for global organizations.",
        body_style
    ))

    story.append(Spacer(1, 15))
    story.append(Paragraph("Why Industry Leaders Choose Anronix", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=accent_teal, spaceAfter=15))

    reasons = [
        ("Industry-Focused Approach", "We design AI solutions tailored specifically to real industry workflows, ensuring every system seamlessly fits into how your business operates."),
        ("Built for Strict Compliance", "From HIPAA in healthcare to FERPA in education and PCI-DSS in retail, compliance and security controls are engineered into our systems from day one."),
        ("Production-Ready Architecture", "We eliminate pilot-stage friction by delivering scalable, secure, and robust multi-agent systems ready for real-world deployment."),
        ("Outcome-Driven Execution", "Every project is benchmarked against clear key performance indicators—operational efficiency, cost optimization, and revenue growth.")
    ]

    table_data = []
    for title, desc in reasons:
        cell_content = [
            Paragraph(f"<b>{title}</b>", h2_style),
            Paragraph(desc, body_style)
        ]
        table_data.append([cell_content])

    reasons_table = Table(table_data, colWidths=[540])
    reasons_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), bg_light),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('LEFTPADDING', (0,0), (-1,-1), 15),
        ('RIGHTPADDING', (0,0), (-1,-1), 15),
        ('LINEBELOW', (0,0), (-1,-2), 1, colors.HexColor("#E2E8F0")),
    ]))
    story.append(reasons_table)

    story.append(PageBreak())

    # =================PAGE 3: CORE AI SOLUTIONS=================
    story.append(Paragraph("Core AI Solutions & Services", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=accent_teal, spaceAfter=15))

    solutions = [
        ("Conversational AI & Voice Agents", "Automate inbound calls, appointment bookings, support tickets, and multi-channel customer interactions with human-par voice and text AI running 24/7."),
        ("Agentic AI Systems", "Deploy intelligent autonomous agents capable of multi-step reasoning, executing complex workflows, calling APIs, and making contextual decisions independently."),
        ("Custom LLM & Model Fine-Tuning", "Train, fine-tune, and align domain-specific machine learning models using your proprietary data while ensuring complete data privacy."),
        ("Workflow & Enterprise Integration", "Seamlessly embed custom AI capabilities directly into your existing software ecosystem—including CRM, ERP, databases, and cloud infrastructure.")
    ]

    sol_grid = []
    for i in range(0, len(solutions), 2):
        row = []
        for title, desc in solutions[i:i+2]:
            card_p = [
                Paragraph(f"<b>{title}</b>", h2_style),
                Spacer(1, 4),
                Paragraph(desc, body_style)
            ]
            row.append(card_p)
        sol_grid.append(row)

    sol_table = Table(sol_grid, colWidths=[260, 260])
    sol_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F1F5F9")),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 15),
        ('BOTTOMPADDING', (0,0), (-1,-1), 15),
        ('LEFTPADDING', (0,0), (-1,-1), 15),
        ('RIGHTPADDING', (0,0), (-1,-1), 15),
        ('BOX', (0,0), (0,0), 1, colors.HexColor("#CBD5E1")),
        ('BOX', (1,0), (1,0), 1, colors.HexColor("#CBD5E1")),
        ('BOX', (0,1), (0,1), 1, colors.HexColor("#CBD5E1")),
        ('BOX', (1,1), (1,1), 1, colors.HexColor("#CBD5E1")),
    ]))
    story.append(sol_table)

    story.append(Spacer(1, 20))
    story.append(Paragraph("Enterprise AI Implementation Lifecycle", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=accent_teal, spaceAfter=15))

    steps_data = [
        [
            Paragraph("<b>1. Discovery & Strategy</b><br/><font size='8' color='#475569'>Analyze workflows & compliance targets</font>", ParagraphStyle('Step1', alignment=1)),
            Paragraph("<b>2. Model Engineering</b><br/><font size='8' color='#475569'>Fine-tune models on domain datasets</font>", ParagraphStyle('Step2', alignment=1)),
            Paragraph("<b>3. System Deployment</b><br/><font size='8' color='#475569'>Secure cloud & API integration</font>", ParagraphStyle('Step3', alignment=1)),
        ]
    ]
    steps_table = Table(steps_data, colWidths=[180, 180, 180])
    steps_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), primary_color),
        ('TEXTCOLOR', (0,0), (-1,-1), colors.white),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 15),
        ('BOTTOMPADDING', (0,0), (-1,-1), 15),
    ]))
    story.append(steps_table)

    story.append(PageBreak())

    # =================PAGE 4: INDUSTRY APPLICATIONS=================
    story.append(Paragraph("AI Solutions Across Industries", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=accent_teal, spaceAfter=15))

    industries = [
        ("Healthcare & Life Sciences", "HIPAA-compliant patient interaction agents, automated diagnostic documentation, medical record synthesis, and clinical workflow assistance."),
        ("Education & E-Learning", "FERPA-compliant adaptive tutoring platforms, automated grading assistants, administrative workflow automation, and student engagement tools."),
        ("Retail & E-Commerce", "PCI-DSS compliant conversational shopping assistants, dynamic inventory forecasting, personalized recommendation engines, and automated customer support."),
        ("Logistics & Supply Chain", "Predictive route optimization, automated dispatch tracking, warehouse management AI, and real-time anomaly detection."),
        ("Manufacturing & Industrial", "Computer vision quality inspection, predictive maintenance scheduling, shop-floor AI assistants, and operational bottleneck analysis."),
        ("Financial Services", "Automated fraud detection, regulatory reporting assistants, automated credit risk evaluation, and intelligent document processing.")
    ]

    ind_data = []
    for title, desc in industries:
        ind_data.append([
            Paragraph(f"<b>✦ {title}</b>", ParagraphStyle('IndTitle', fontName='Helvetica-Bold', fontSize=11, textColor=primary_color)),
            Paragraph(desc, body_style)
        ])

    ind_table = Table(ind_data, colWidths=[180, 360])
    ind_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.white),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
    ]))
    story.append(ind_table)

    story.append(PageBreak())

    # =================PAGE 5: CONTACT & GLOBAL HEADQUARTERS=================
    story.append(Paragraph("Partner With Anronix Technologies", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=accent_teal, spaceAfter=15))

    story.append(Paragraph(
        "Ready to transform your business operations with custom, industry-compliant AI systems? "
        "Our team of AI engineers, data scientists, and solution architects are ready to collaborate on your next innovation.",
        body_style
    ))

    story.append(Spacer(1, 20))

    contact_box = [
        [Paragraph("<b>GLOBAL HEADQUARTERS</b>", ParagraphStyle('HeadQ', fontName='Helvetica-Bold', fontSize=12, textColor=accent_teal))],
        [Spacer(1, 6)],
        [Paragraph("<b>Anronix Technologies</b>", body_bold)],
        [Paragraph("830-A, Money Plant High Street, Jagatpur Road", body_style)],
        [Paragraph("S.G. Highway, Ahmedabad, Gujarat 382470, India", body_style)],
        [Spacer(1, 10)],
        [Paragraph("<b>Direct Inquiries & Sales:</b>", body_bold)],
        [Paragraph("📧 <b>Email:</b> sales@anronix.com", body_style)],
        [Paragraph("📞 <b>Phone:</b> +91 93270 02028", body_style)],
        [Paragraph("🌐 <b>Website:</b> https://anronix.com", body_style)],
    ]

    contact_table = Table(contact_box, colWidths=[540])
    contact_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), primary_color),
        ('TEXTCOLOR', (0,0), (-1,-1), colors.white),
        ('LEFTPADDING', (0,0), (-1,-1), 25),
        ('RIGHTPADDING', (0,0), (-1,-1), 25),
        ('TOPPADDING', (0,0), (-1,-1), 15),
        ('BOTTOMPADDING', (0,0), (-1,-1), 15),
        ('CORNERPAD', (0,0), (-1,-1), 8),
    ]))
    story.append(contact_table)

    story.append(Spacer(1, 30))

    closing_card = [
        [Paragraph("<font color='#0AC994' size='12'><b>Schedule a Custom AI Consultation</b></font>", ParagraphStyle('CTAHead', fontName='Helvetica-Bold', alignment=1))],
        [Spacer(1, 6)],
        [Paragraph("Visit <b>https://anronix.com</b> to request a demo or speak with our AI solutions architect today.", ParagraphStyle('CTABody', fontName='Helvetica', fontSize=10, alignment=1, textColor=text_dark))]
    ]
    closing_table = Table(closing_card, colWidths=[540])
    closing_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), bg_light),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 15),
        ('BOTTOMPADDING', (0,0), (-1,-1), 15),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#CBD5E1")),
    ]))
    story.append(closing_table)

    # Build PDF document
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF successfully created at: {filename}")

if __name__ == '__main__':
    create_anronix_pdf('pdf/anronix_profile.pdf')
