import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def set_table_borders(table, color="D3D3D3"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="none"/>'
        f'<w:left w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def build_report():
    doc = Document()
    
    # Page setup: Standard Letter/A4 with 1 inch margins
    section = doc.sections[0]
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.page_width = Inches(8.5)
    section.page_height = Inches(11.0)
    section.different_first_page_header_footer = True
    
    # Setup Header for page 2 onwards
    header = section.header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hrun = hp.add_run("Online Examination System | 1CR25MC023 | Master of Computer Applications")
    hrun.font.name = "Times New Roman"
    hrun.font.size = Pt(8.5)
    hrun.font.color.rgb = RGBColor(128, 128, 128)

    # Base styling helper
    def add_p(text="", style=None, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=6, line_spacing=1.15):
        p = doc.add_paragraph(text, style=style)
        p.alignment = align
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = line_spacing
        return p

    def add_heading_1(text):
        p = add_p(align=WD_ALIGN_PARAGRAPH.LEFT, space_before=14, space_after=6)
        r = p.add_run(text)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(13)
        r.font.color.rgb = RGBColor(0, 0, 0)
        return p

    def add_heading_2(text):
        p = add_p(align=WD_ALIGN_PARAGRAPH.LEFT, space_before=10, space_after=4)
        r = p.add_run(text)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(11.5)
        r.font.color.rgb = RGBColor(0, 0, 0)
        return p

    def add_body(text, bold_prefix="", italic_prefix=""):
        p = add_p(align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=6, line_spacing=1.15)
        if bold_prefix:
            r_b = p.add_run(bold_prefix)
            r_b.bold = True
            r_b.font.name = "Times New Roman"
            r_b.font.size = Pt(10.5)
        if italic_prefix:
            r_i = p.add_run(italic_prefix)
            r_i.italic = True
            r_i.font.name = "Times New Roman"
            r_i.font.size = Pt(10.5)
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10.5)
        return p

    def add_bullet(bold_prefix, text):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(3.5)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            rb = p.add_run(bold_prefix)
            rb.bold = True
            rb.font.name = "Times New Roman"
            rb.font.size = Pt(10.5)
        rt = p.add_run(text)
        rt.font.name = "Times New Roman"
        rt.font.size = Pt(10.5)
        return p

    def add_fig_image(image_path, caption_text, width=Inches(5.7)):
        if os.path.exists(image_path):
            p_img = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=8, space_after=4)
            p_img.add_run().add_picture(image_path, width=width)
            
            p_cap = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=14)
            r = p_cap.add_run(caption_text)
            r.italic = True
            r.font.name = "Times New Roman"
            r.font.size = Pt(9.5)
            r.font.color.rgb = RGBColor(40, 40, 40)

    # =========================================================================
    # PAGE 1: COVER PAGE
    # =========================================================================
    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=4)
    r = p.add_run("PROJECT REPORT ON")
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(14)

    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=12)
    r = p.add_run("ONLINE EXAMINATION SYSTEM")
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(18)

    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2)
    r = p.add_run("A Project Report Submitted for")
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2)
    r = p.add_run("2")
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r_sup = p.add_run("ND")
    r_sup.bold = True
    r_sup.font.name = "Times New Roman"
    r_sup.font.size = Pt(9)
    r_sup.font.superscript = True
    r_rem = p.add_run(" Assignment of")
    r_rem.bold = True
    r_rem.font.name = "Times New Roman"
    r_rem.font.size = Pt(12)

    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=10)
    r = p.add_run("Web Development using Full Stack")
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2)
    r = p.add_run("MASTER OF COMPUTER APPLICATIONS")
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(16)

    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2)
    r = p.add_run("of")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=14)
    r = p.add_run("Visvesvaraya Technological University Belgaum, Karnataka")
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

    # VTU Logo
    if os.path.exists('report_assets/logo1.png'):
        p_logo = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=14)
        p_logo.add_run().add_picture('report_assets/logo1.png', width=Inches(1.8))

    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2)
    r = p.add_run("By")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2)
    r = p.add_run("BLESSEN RONITH PS")
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)

    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=12)
    r = p.add_run("USN: 1CR25MC023")
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2)
    r = p.add_run("Under the Guidance of")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2)
    r = p.add_run("Prof. Daya R Thummar")
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2)
    r = p.add_run("Assistant Professor")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=12)
    r = p.add_run("CMR Institute of Technology")
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)

    # CMRIT Logo
    if os.path.exists('report_assets/logo2.png'):
        p_logo2 = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=12)
        p_logo2.add_run().add_picture('report_assets/logo2.png', width=Inches(1.8))

    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2)
    r = p.add_run("Department of Master of Computer Applications")
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(11.5)

    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2)
    r = p.add_run("CMR INSTITUTE OF TECHNOLOGY")
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)

    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=2)
    r = p.add_run("132, IT Park Road, Kundalahalli, Bangalore–560037")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)

    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=0)
    r = p.add_run("2026-2027")
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)

    doc.add_page_break()

    # =========================================================================
    # PAGE 2: METADATA, ABSTRACT & TECH STACK
    # =========================================================================
    p = add_p(align=WD_ALIGN_PARAGRAPH.CENTER, space_before=0, space_after=14)
    r = p.add_run("FULL STACK WEB DEVELOPMENT PROJECT")
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(14)

    # Metadata table (clean borderless)
    meta_table = doc.add_table(rows=6, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False
    meta_data = [
        ("Course:", "Web Development using Full Stack"),
        ("Name:", "Blessen Ronith PS"),
        ("USN:", "1CR25MC023"),
        ("Semester:", "3rd SEM"),
        ("Department:", "MCA"),
        ("Project Title:", "ONLINE EXAMINATION SYSTEM (ExamPulse)"),
    ]
    for idx, (label, val) in enumerate(meta_data):
        row = meta_table.rows[idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(1.8)
        c1.width = Inches(4.7)
        
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_before = Pt(1)
        p0.paragraph_format.space_after = Pt(2)
        r0 = p0.add_run(label)
        r0.bold = True
        r0.font.name = "Times New Roman"
        r0.font.size = Pt(10.5)

        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_before = Pt(1)
        p1.paragraph_format.space_after = Pt(2)
        r1 = p1.add_run(val)
        if label == "Project Title:":
            r1.bold = True
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(10.5)

    # Add Course Instructor
    p_inst = add_p(align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=12)
    r_lbl = p_inst.add_run("Course Instructor:      ")
    r_lbl.bold = True
    r_lbl.font.name = "Times New Roman"
    r_lbl.font.size = Pt(10.5)
    r_val = p_inst.add_run("Prof. Daya R Thummar")
    r_val.font.name = "Times New Roman"
    r_val.font.size = Pt(10.5)

    add_heading_1("ABSTRACT")
    add_body(
        "Conducting reliable, objective, and scalable academic assessments is a vital component of modern education. "
        "Traditional pen-and-paper examinations and disconnected Google Forms suffer from logistical delays, manual "
        "grading inefficiencies, vulnerabilities to unauthorized tab switching, and a lack of real-time student analytics. "
        "This project presents the design, architecture, and implementation of ExamPulse, a responsive, full-stack Online "
        "Examination System engineered using the MERN technology stack (MongoDB, Express.js, React.js, and Node.js) with "
        "Tailwind CSS styling."
    )
    add_body(
        "The primary objective is to deliver a unified, role-aware assessment platform serving both examinees (Students) "
        "and examiners (Teachers/Administrators). The application empowers educators to author custom tests featuring "
        "rich multiple-choice questions, difficulty tiers, code snippets, passing thresholds, and optional negative marking. "
        "Students benefit from a secure, synchronized live examination interface equipped with a persistent real-time "
        "countdown timer, auto-submission upon deadline expiration, an intuitive color-coded question palette, and anti-cheating "
        "window-switch monitoring. Submissions undergo instantaneous automated evaluation, producing granular score breakdowns, "
        "pass/fail classifications, and pedagogical answer keys. The backend RESTful API enforces strict JSON Web Token (JWT) "
        "authentication, bcrypt password hashing, and role-based route guards, with Mongoose managing schema validation against "
        "MongoDB. The frontend is powered by React 18 and Vite, featuring debounced keyword searching, category filters, and "
        "role-tailored dashboards. This comprehensive report documents the system analysis, design, architecture, implementation, "
        "rigorous testing methodology, and verified output screenshots."
    )

    add_heading_1("TECH-STACK:")
    add_body("The Online Examination System leverages the following industry-standard technologies:")

    # Tech stack table
    tech_data = [
        ("HTML5 / CSS3", "Semantic structure, responsive layouts, and Tailwind CSS utility styling."),
        ("JavaScript (ES6+)", "Modern asynchronous client logic, promises, and Node.js backend runtime."),
        ("React.js (v18)", "Single-page reactive UI, functional components, state hooks, and Context API."),
        ("Vite", "High-performance build tooling, rapid Hot Module Replacement (HMR), and bundler."),
        ("Node.js", "Asynchronous, event-driven server-side JavaScript execution environment."),
        ("Express.js", "RESTful API architecture, routing, middleware pipelines, and error handling."),
        ("MongoDB", "NoSQL document database storing users, exams, question banks, and attempt records."),
        ("Mongoose ODM", "Schema modeling, data validation, cascading references, and query aggregation."),
        ("JWT & Bcrypt.js", "Cryptographically signed token authentication and salted password hashing."),
        ("Automated Tests", "Comprehensive end-to-end API integration test suite covering 12 core test suites."),
        ("Git & GitHub", "Distributed version control, branch management, and repository hosting.")
    ]

    t_stack = doc.add_table(rows=len(tech_data) + 1, cols=2)
    t_stack.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_stack)

    # Header row
    hdr_cells = t_stack.rows[0].cells
    hdr_cells[0].width = Inches(2.0)
    hdr_cells[1].width = Inches(4.5)
    set_cell_background(hdr_cells[0], "F3F4F6")
    set_cell_background(hdr_cells[1], "F3F4F6")
    set_cell_margins(hdr_cells[0], top=120, bottom=120, left=140, right=140)
    set_cell_margins(hdr_cells[1], top=120, bottom=120, left=140, right=140)

    p_h0 = hdr_cells[0].paragraphs[0]
    r_h0 = p_h0.add_run("Technology")
    r_h0.bold = True
    r_h0.font.name = "Times New Roman"
    r_h0.font.size = Pt(10.5)

    p_h1 = hdr_cells[1].paragraphs[0]
    r_h1 = p_h1.add_run("Purpose & Role in Project")
    r_h1.bold = True
    r_h1.font.name = "Times New Roman"
    r_h1.font.size = Pt(10.5)

    for i, (tech, purpose) in enumerate(tech_data):
        row_cells = t_stack.rows[i + 1].cells
        row_cells[0].width = Inches(2.0)
        row_cells[1].width = Inches(4.5)
        set_cell_margins(row_cells[0], top=80, bottom=80, left=140, right=140)
        set_cell_margins(row_cells[1], top=80, bottom=80, left=140, right=140)
        
        p0 = row_cells[0].paragraphs[0]
        r0 = p0.add_run(tech)
        r0.bold = True
        r0.font.name = "Times New Roman"
        r0.font.size = Pt(10)

        p1 = row_cells[1].paragraphs[0]
        r1 = p1.add_run(purpose)
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(10)

    # Brief explanation
    add_heading_2("Brief Explanation:")
    add_bullet("Frontend: ", "React with Vite delivers an interactive portal featuring live timers, navigation palettes, dynamic exam builder forms, and analytical dashboards.")
    add_bullet("Backend: ", "Node.js and Express encapsulate business rules, token authentication, exam CRUD operations, automatic grading calculations, and cohort statistics.")
    add_bullet("Database: ", "MongoDB accessed via Mongoose persistently stores User profiles, Exam question banks, and student Attempt submission records.")
    add_bullet("API Communication: ", "The React client interfaces with the REST API (mounted at /api) using asynchronous fetch with automatic JWT Bearer token injection.")
    add_bullet("Version Control: ", "Git and GitHub maintain clean source code management, commit histories, and deployment readiness.")

    doc.add_page_break()

    # =========================================================================
    # PAGE 3: SYSTEM ANALYSIS AND DESIGN
    # =========================================================================
    add_heading_1("SYSTEM ANALYSIS AND DESIGN")

    add_heading_2("Problem Definition & Project Motivation")
    add_body(
        "Educational institutions routinely conduct internal assessments, midterms, and quizzes. In conventional setups, "
        "manual physical question paper distribution or static online survey forms create significant friction: manual "
        "answer evaluation is labor-intensive, results take days to compute, timer enforcement is difficult to synchronize, "
        "and candidate integrity is compromised by unmonitored window switching. "
        "The core motivation of this project is to develop an accessible, tamper-resistant, and high-performance web platform offering:"
    )
    add_bullet("Role-Aware Access: ", "Distinct portals for students (examinees) and educators/faculty (examiners).")
    add_bullet("Exam Authoring (CRUD): ", "Intuitive tools for educators to create, edit, publish, and delete exams with customized question banks.")
    add_bullet("Synchronized Live Testing: ", "Exact server-synced countdown timers with automatic exam finalization upon expiration.")
    add_bullet("Integrity & Anti-Cheat Monitoring: ", "Real-time client visibility detection to log unauthorized tab or window switches.")
    add_bullet("Zero-Latency Scoring: ", "Instant scoring, percentage calculations, passing status determination, and negative mark deduction.")
    add_bullet("Cohort Analytics: ", "Consolidated performance reports for teachers to view submission counts, averages, and candidate scores.")
    add_bullet("Decoupled REST Architecture: ", "Stateless API allowing seamless frontend evolution without backend refactoring.")

    add_heading_2("Feasibility Study")
    add_bullet("1. Technical Feasibility: ", "The system utilizes proven, production-grade open-source technologies (Node.js, Express, React, MongoDB) backed by extensive community support and stable npm libraries.")
    add_bullet("2. Economic Feasibility: ", "The entire software stack is 100% open-source with zero licensing fees. The database runs on local MongoDB or free-tier MongoDB Atlas, deployable on low-cost cloud hosts.")
    add_bullet("3. Operational Feasibility: ", "The application operates seamlessly in any modern standards-compliant web browser (Chrome, Edge, Firefox, Safari) across desktop and mobile devices without requiring third-party plugins.")

    add_heading_2("Software Requirement Specification (SRS)")
    add_heading_2("Functional Requirements")
    add_bullet("FR-01: User Registration & Login: ", "Users can create accounts as either Student or Teacher; passwords are secure and credentials issue a signed JWT.")
    add_bullet("FR-02: 1-Click Demo Evaluation: ", "One-click demo login buttons allow instant testing for both Student and Teacher roles without manual credentials entry.")
    add_bullet("FR-03: Role-Based Route Guards: ", "Privileged operations (authoring exams, viewing class submissions) are restricted strictly to teachers and administrators.")
    add_bullet("FR-04: Exam Catalog Browsing: ", "Examinees can view published examinations with duration, total marks, category, and passing criteria.")
    add_bullet("FR-05: Real-Time Search & Filtering: ", "Exams can be searched by keyword or topic, filtered by domain category, and sorted by duration or date.")
    add_bullet("FR-06: Live Timed Examination: ", "Candidates take tests under a live countdown timer with persistent session synchronization and auto-submit on timeout.")
    add_bullet("FR-07: Interactive Question Palette: ", "A visual navigation matrix shows answered, unanswered, marked for review, and active questions with direct jump navigation.")
    add_bullet("FR-08: Anti-Cheating Detection: ", "The system monitors visibility state changes and logs tab/window switches as integrity alerts in the attempt record.")
    add_bullet("FR-09: Automated Instant Scoring: ", "Upon submission, answers are evaluated against the database key, factoring in marks and negative marking penalties.")
    add_bullet("FR-10: Detailed Solution Review: ", "Candidates can review their submissions question-by-question with student choice vs. correct answer comparisons and pedagogical explanations.")
    add_bullet("FR-11: Teacher Exam Management (CRUD): ", "Teachers can create, update, publish/draft, and delete exams and dynamically manage question banks.")
    add_bullet("FR-12: Candidate Submissions Oversight: ", "Teachers can inspect all student submissions for an exam, reviewing individual accuracy and time taken.")

    add_heading_2("Non-Functional Requirements")
    add_bullet("NFR-01: Performance: ", "REST API responses execute within milliseconds; client search is debounced to eliminate unnecessary network overhead.")
    add_bullet("NFR-02: Usability: ", "Clean visual hierarchy with color-coded status badges, countdown alerts, and responsive Tailwind layouts.")
    add_bullet("NFR-03: Data Integrity & Reliability: ", "Database transactions ensure attempt records and score aggregations are atomic and immutable once submitted.")
    add_bullet("NFR-04: Security: ", "Bcrypt password hashing (10 salt rounds), JWT authentication, masked answer keys during active exam sessions, and CORS protection.")
    add_bullet("NFR-05: Portability: ", "Cross-platform compatibility across Microsoft Windows, Linux, and macOS, functioning on all modern HTML5 browsers.")
    add_bullet("NFR-06: Maintainability: ", "Modular MVC directory architecture separating models, controllers, routes, middleware, and React components.")

    # System Architecture
    add_heading_2("System Architecture")
    add_body(
        "The Online Examination System follows a classic Three-Tier Client-Server Architecture:"
    )
    add_bullet("1. Presentation Tier (Client): ", "Developed using React 18, Vite, and Tailwind CSS. Manages interactive UI components, state management, timer loops, and client-side route guards.")
    add_bullet("2. Application Tier (REST API Server): ", "Built with Node.js and Express.js. Encapsulates business logic, endpoint routing, JWT authentication middleware, and grading evaluation engines.")
    add_bullet("3. Data Tier (Database): ", "MongoDB document storage accessed via the Mongoose ODM. Organizes data into Users, Exams (with Question subdocuments), and Attempts collections.")

    # Architecture Diagram
    add_fig_image('screenshots/fig1_architecture.png', "Fig 1: Three-tier architecture of the Online Examination System", width=Inches(5.4))

    doc.add_page_break()

    # =========================================================================
    # PAGE 4: METHODOLOGY & IMPLEMENTATION
    # =========================================================================
    add_heading_1("METHODOLOGY")

    add_heading_2("Software Engineering Process Model")
    add_body(
        "The project adopted the Iterative and Incremental Prototyping Model (derived from Agile methodologies). "
        "This facilitated continuous validation across modular phases:"
    )
    add_bullet("1. Inception & Requirements Definition: ", "Identified student and examiner roles, modeled data structures, and formulated requirements for live testing and grading.")
    add_bullet("2. Backend Architecture & REST API Prototyping: ", "Established MongoDB connectivity, created Mongoose models (User, Exam, Attempt), and developed endpoints for auth, exams, attempts, and analytics.")
    add_bullet("3. Frontend Component Engineering: ", "Engineered modular React components including AuthPage, StudentDashboard, TeacherDashboard, LiveExamPage, ExamReviewPage, and ExamEditorPage.")
    add_bullet("4. Client-Server Integration: ", "Coupled frontend services with backend endpoints using Axios/Fetch with JWT header injection and client-side route protection.")
    add_bullet("5. Testing, Verification & Optimization: ", "Authored 12 automated API integration tests, seeded realistic exam datasets, and verified user flows.")

    add_heading_2("Implementation Architecture & Environment")
    add_bullet("Host Operating System: ", "Microsoft Windows 11")
    add_bullet("Runtime Environment: ", "Node.js v26.2.0 / npm 11.13.0")
    add_bullet("Build Tool & Bundler: ", "Vite v5.4.21")
    add_bullet("Database Engine: ", "MongoDB v8.0+ (Local Service on Port 27017) via Mongoose ODM")
    add_bullet("Frontend Framework: ", "React 18 with Tailwind CSS and Lucide Icons")
    add_bullet("Security & Token Utilities: ", "JSON Web Token (jsonwebtoken), bcryptjs, CORS")
    add_bullet("Automated Test Suite: ", "Node.js Test Runner with 12 Integration Test Suites")
    add_bullet("Ports: ", "API on Port 5000, Vite Client Dev Server on Port 3000")

    add_heading_2("Project Directory Structure")
    project_tree = (
        "Online Examination System/\n"
        "├── client/                     # Frontend Application (React + Vite + Tailwind)\n"
        "│   ├── src/\n"
        "│   │   ├── components/         # Navbar, StatsCard, ExamCard, SearchFilterBar\n"
        "│   │   ├── context/            # AuthContext (JWT session & demo switcher)\n"
        "│   │   ├── pages/              # Auth, Student & Teacher Dashboards, Live Exam,\n"
        "│   │   │                       # Solution Review, Exam Editor, Submissions\n"
        "│   │   ├── services/api.js     # Centralized fetch wrapper with JWT bearer token\n"
        "│   │   └── App.jsx, main.jsx   # Root view manager and React bootstrap\n"
        "│   ├── tailwind.config.js      # Custom theme colors and typography\n"
        "│   └── vite.config.js          # Vite config with API reverse proxy\n"
        "├── server/                     # Backend Application (Node.js + Express + Mongoose)\n"
        "│   ├── src/\n"
        "│   │   ├── config/db.js        # MongoDB connection setup\n"
        "│   │   ├── controllers/        # Auth, Exam CRUD, Attempt Evaluation, Analytics\n"
        "│   │   ├── middleware/auth.js  # JWT validation & role-based route guard\n"
        "│   │   ├── models/             # User, Exam (Question schema), Attempt\n"
        "│   │   ├── routes/             # Express modular REST routes (/api/*)\n"
        "│   │   ├── seeds/seed.js       # Database seeder with 4 realistic exams\n"
        "│   │   ├── tests/api.test.js   # Automated integration test suite (12 tests)\n"
        "│   │   └── server.js           # Express app bootstrap & static client serving\n"
        "├── package.json                # Root orchestration scripts\n"
        "└── README.md                   # Comprehensive system documentation"
    )
    p_tree = add_p(align=WD_ALIGN_PARAGRAPH.LEFT, space_before=2, space_after=8)
    r_tree = p_tree.add_run(project_tree)
    r_tree.font.name = "Courier New"
    r_tree.font.size = Pt(8.5)

    add_heading_2("Backend Engineering Details")
    add_bullet("Data Models: ", "User schema (name, email, hashed password, role, institution); Exam schema (title, category, duration, passing percentage, negative marking parameters, and embedded Question subdocuments with options, correct answer flag, marks, and explanation); Attempt schema (exam reference, student reference, answers array, calculated score, total marks, percentage, passed status, tab switch counter, and timestamps).")
    add_bullet("Authentication Handlers: ", "Sign-up encrypts passwords via bcrypt before persisting; login validates credentials and issues a signed JWT containing user ID and role.")
    add_bullet("Exam CRUD Handlers: ", "Teachers can author exams with multiple questions; public exam endpoints mask isCorrect flags and explanations during active test taking to prevent client-side inspection cheating.")
    add_bullet("Attempt & Evaluation Engine: ", "Evaluates submitted option indices against true question keys, aggregates awarded marks, deducts negative marking penalties, and calculates passing status.")

    add_heading_2("Frontend Engineering Details")
    add_bullet("State & Context: ", "AuthContext manages token persistence in localStorage, active user profile, and 1-click demo role switching.")
    add_bullet("Live Examination Engine: ", "LiveExamPage runs an un-interrupted countdown timer loop, question navigation palette, selection state management, and tab visibility monitoring.")
    add_bullet("Instant Review Report: ", "ExamReviewPage provides visual cards indicating passed/failed status, score percentages, and pedagogical answer keys.")

    doc.add_page_break()

    # =========================================================================
    # PAGE 5: TESTING STRATEGY, QUALITY ASSURANCE & SECURITY
    # =========================================================================
    add_heading_1("TESTING STRATEGY AND QUALITY ASSURANCE")
    add_body("Testing was executed across multiple architectural tiers to guarantee absolute operational stability:")

    add_bullet("1. Automated API Integration Testing: ", "A dedicated test suite (server/src/tests/api.test.js) tests all 12 core API capabilities against live MongoDB instances: Health Check, Teacher Login, Student Login, Exam Retrieval, Keyword Search, Category Filtering, Teacher Analytics, Student Analytics, Exam Creation (CRUD), Live Attempt Initialization, Instant Answer Evaluation & Scoring, and Exam Deletion. All 12 test suites passed with 100% success.")
    add_bullet("2. Anti-Cheating & Integrity Testing: ", "Simulated page visibility state changes verified that switching browser tabs successfully triggers real-time warning banners and increments the candidate's tabSwitchCount log.")
    add_bullet("3. Anti-Inspection Protection: ", "Verified that fetching exam questions as a student or with forTake=true returns questions with isCorrect and explanation stripped away, rendering network inspection attacks useless.")
    add_bullet("4. Scoring & Negative Marking Validation: ", "Tested correct option matching, negative mark deductions, and percentage calculations, ensuring scores never drop below zero.")
    add_bullet("5. Role Authorization Boundary Testing: ", "Ensured students cannot access teacher authoring endpoints or view other examinees' private results.")

    add_heading_1("SECURITY ANALYSIS")
    add_bullet("1. Password Storage: ", "Passwords undergo salted hashing via bcryptjs with a cost factor of 10 prior to database insertion. Raw passwords are never stored or logged.")
    add_bullet("2. Token-Based Authentication: ", "Stateless JSON Web Tokens (JWT) digitally signed with server-side secrets validate client identity across API calls.")
    add_bullet("3. Role-Based Access Control (RBAC): ", "Middleware functions verify user roles (student, teacher, admin) before granting access to sensitive creation, modification, or analytics endpoints.")
    add_bullet("4. Answer Masking Protection: ", "Correct option indices and explanations are withheld by the backend until the exam is officially submitted and finalized.")
    add_bullet("5. CORS & Request Parsing: ", "Cross-Origin Resource Sharing is configured, and JSON body parsing limits protect against oversized payload Denial-of-Service attacks.")

    add_heading_1("RESULTS AND DISCUSSION")
    add_heading_2("Verification of Functional Modules")
    add_bullet("Authentication Module: ", "Sign-in, registration, and 1-click demo accounts for Student and Teacher function flawlessly.")
    add_bullet("Student Module: ", "Students browse exams, filter by category, start timed assessments, navigate questions, and receive instant scorecards.")
    add_bullet("Teacher Module: ", "Examiners access cohort statistics, create exams with custom question banks, and review individual student submissions.")
    add_bullet("Integrity Module: ", "Tab switches are detected via the Page Visibility API and logged in the submission database.")

    add_heading_2("Discussion of Technical Trade-Offs")
    add_bullet("Client-Side vs. Server-Side Timer: ", "The countdown timer executes client-side for smooth UI updates while remaining tethered to the backend start timestamp to prevent client clock manipulation.")
    add_bullet("Single-Port Deployment: ", "The Express backend can directly serve the production-built React frontend from client/dist, allowing the entire full-stack application to run on a single unified port (5000) or concurrently in development mode (3000 & 5000).")

    doc.add_page_break()

    # =========================================================================
    # PAGES 6-12: OUTPUT SCREENSHOTS SECTION
    # =========================================================================
    add_heading_1("OUTPUT:")
    add_body("The following screenshots illustrate the verified, working Online Examination System application across all modules and user roles:")

    add_heading_2("STUDENT MODULE")
    add_fig_image('screenshots/fig2_login.png', "Fig 2: Login page with feature highlights and 1-click demo evaluation options")
    add_fig_image('screenshots/fig3_student_dashboard.png', "Fig 3: Student dashboard displaying KPI metrics (Exams Attempted, Passed, Avg Score) and available tests")
    
    doc.add_page_break()

    add_fig_image('screenshots/fig4_browse_exams.png', "Fig 4: Examinations catalog with search, category filters, duration, and question counts")
    add_fig_image('screenshots/fig4b_search_exams.png', "Fig 5: Live search filter demonstrating keyword query ('JavaScript') matching")

    doc.add_page_break()

    add_fig_image('screenshots/fig5_live_exam.png', "Fig 6: Live examination environment with real-time countdown timer, question text, options, and navigation palette")
    add_fig_image('screenshots/fig6_integrity_alert.png', "Fig 7: Live examination interface displaying Anti-Cheating Integrity Alert banner upon tab-switch detection")

    doc.add_page_break()

    add_fig_image('screenshots/fig7_submit_modal.png', "Fig 8: Examination submission confirmation modal summarizing answered, flagged, and unanswered questions")
    add_fig_image('screenshots/fig8_exam_review.png', "Fig 9: Instant assessment score report with pass/fail badge, percentage, and question-by-question explanations")

    doc.add_page_break()

    add_fig_image('screenshots/fig9_student_history.png', "Fig 10: Student examination history table with past scores, percentages, status badges, and review links")

    add_heading_2("TEACHER / EXAMINER MODULE")
    add_fig_image('screenshots/fig10_teacher_dashboard.png', "Fig 11: Teacher/Examiner dashboard showing active exams, question bank count, submissions, and pass rates")

    doc.add_page_break()

    add_fig_image('screenshots/fig11_exam_editor.png', "Fig 12: Author New Examination form with duration, passing %, negative marking, and question builder")
    add_fig_image('screenshots/fig12_exam_submissions.png', "Fig 13: Candidate Submissions report showing total submissions, cohort pass rate, student scores, and integrity logs")

    doc.add_page_break()

    # =========================================================================
    # FINAL PAGE: CONCLUSION AND FUTURE SCOPE
    # =========================================================================
    add_heading_1("CONCLUSION AND FUTURE SCOPE")

    add_heading_2("Project Summary")
    add_body(
        "The project successfully developed and deployed a robust, production-ready MERN Online Examination System (ExamPulse) "
        "that fully satisfies all the core criteria of the Web Development using Full Stack curriculum. The system delivers:"
    )
    add_bullet("Decoupled Architecture: ", "A clean separation of concerns between the React frontend and Express/Node.js REST API.")
    add_bullet("Secure Authentication: ", "JWT token handling, role-based protection, and bcrypt password encryption for students and faculty.")
    add_bullet("Live Timed Testing: ", "Real-time countdown timer synchronization, interactive question palette, and auto-submission.")
    add_bullet("Instant Grading: ", "Automated zero-latency scoring with comprehensive question-by-question review reports.")
    add_bullet("Educator Oversight: ", "Full CRUD exam authoring, question bank creation, and cohort submission analytics.")

    add_heading_2("Key Academic Learnings")
    add_bullet("1. Full-Stack Data Flow: ", "Mastery in coordinating asynchronous data exchange between MongoDB, Express controllers, and React UI components.")
    add_bullet("2. Stateless Authentication: ", "Practical implementation of JWT tokens, protected client routing, and secure request authorization.")
    add_bullet("3. Component-Driven UI: ", "Structuring scalable React applications using custom hooks, Context API, and modern Tailwind CSS.")
    add_bullet("4. Database Design & Aggregations: ", "Modeling complex NoSQL document relationships, embedded question schemas, and analytical pipelines.")
    add_bullet("5. Automated Quality Assurance: ", "Designing and executing rigorous integration test suites to ensure 100% functional reliability.")

    add_heading_2("Future Scope & Feature Roadmap")
    add_bullet("1. AI Proctoring: ", "Integration of web camera face-tracking and audio monitoring for automated anti-impersonation proctoring.")
    add_bullet("2. Randomized Question Pooling: ", "Dynamic generation of unique question sets selected randomly from central subject item banks.")
    add_bullet("3. Automated PDF Certificate Generation: ", "Issuance of verifiable digital completion certificates for passing candidates.")
    add_bullet("4. Offline Assessment PWA: ", "Progressive Web App service-worker caching allowing resilient test-taking during temporary network dropouts.")
    add_bullet("5. Question Import/Export: ", "Bulk upload of questions via CSV, Excel, or QTI (Question & Test Interoperability) formats.")

    add_heading_1("GITHUB:")
    p_git = add_p(align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=6)
    r_git_lbl = p_git.add_run("REPOSITORY: ")
    r_git_lbl.bold = True
    r_git_lbl.font.name = "Times New Roman"
    r_git_lbl.font.size = Pt(11)

    r_git_link = p_git.add_run("https://github.com/blessen584-png/online-examination-system")
    r_git_link.font.name = "Times New Roman"
    r_git_link.font.size = Pt(11)
    r_git_link.font.color.rgb = RGBColor(0, 70, 180)
    r_git_link.underline = True

    # Save document
    output_filename = "Online_Examination_System_Project_Report.docx"
    doc.save(output_filename)
    print(f"Report generated successfully: {output_filename}")

if __name__ == '__main__':
    build_report()
