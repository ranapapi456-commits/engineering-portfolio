from pathlib import Path
import streamlit as st

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Engr. Muhammad Shaheer Atiq | Portfolio",
    page_icon="👨‍🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================================
# PROFILE IMAGE
# =====================================================

BASE_DIR = Path(__file__).resolve().parent
PROFILE_IMAGE = BASE_DIR / "images" / "profile.webp"

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* Main website background */
.stApp {
    background: linear-gradient(135deg, #081522, #10263b);
    color: #f4f7fb;
}

/* Main content */
.block-container {
    padding-top: 3.5rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* Smooth scrolling */
html {
    scroll-behavior: smooth;
}

/* Section scroll position */
.section-anchor {
    scroll-margin-top: 35px;
}

/* Text styling */
h1, h2, h3, h4 {
    color: #f4f7fb !important;
}

p, li, label {
    color: #d5e0eb;
}

.highlight {
    color: #42c8ed;
}

.subtitle {
    color: #9fb6ca;
    font-size: 18px;
}

.section-label {
    color: #42c8ed;
    font-weight: 700;
    letter-spacing: 2px;
    font-size: 13px;
}

/* Project cards */
.project-card {
    background-color: #142b40;
    border: 1px solid #24435d;
    padding: 20px;
    border-radius: 12px;
    margin-bottom: 15px;
}

.project-card h4 {
    color: #42c8ed !important;
}

/* Hide sidebar */
[data-testid="stSidebar"] {
    display: none;
}

/* Hide sidebar expand button */
[data-testid="collapsedControl"] {
    display: none;
}

/* Top logo */
.top-logo {
    color: #42c8ed;
    font-size: 28px;
    font-weight: 800;
    letter-spacing: 2px;
    padding-top: 5px;
}

/* Top navigation - original styling retained */
/* Top navigation - single horizontal line */
div[data-testid="stRadio"] > div {
    display: flex;
    flex-direction: row;
    flex-wrap: nowrap;
    gap: 4px;
    align-items: center;
    justify-content: flex-end;
    white-space: nowrap;
}

div[data-testid="stRadio"] label {
    padding: 6px 8px;
    margin: 0;
    white-space: nowrap;
    flex-shrink: 0;
}

div[data-testid="stRadio"] label p {
    font-size: 11px !important;
    white-space: nowrap;
}

div[data-testid="stRadio"] label {
    background-color: #142b40;
    border: 1px solid #24435d;
    border-radius: 8px;
    padding: 7px 11px;
    margin: 0;
}

div[data-testid="stRadio"] label:hover {
    background-color: #24435d;
}

div[data-testid="stRadio"] label p {
    color: white !important;
    font-size: 12px;
}

/* Metrics */
[data-testid="stMetric"] {
    background-color: #142b40;
    padding: 16px;
    border-radius: 10px;
    border: 1px solid #24435d;
}

/* Buttons */
.stButton button {
    background-color: #42c8ed;
    color: #081522;
    border-radius: 8px;
    border: none;
    font-weight: bold;
}

/* Links */
a {
    color: #42c8ed !important;
}

/* Dividers */
hr {
    border-color: #29445b;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# REUSABLE FUNCTIONS
# =====================================================

def section_heading(title, subtitle=None):

    st.markdown(
        f"<h2 class='highlight'>{title}</h2>",
        unsafe_allow_html=True
    )

    if subtitle:
        st.markdown(
            f"<p class='subtitle'>{subtitle}</p>",
            unsafe_allow_html=True
        )


def project_card(title, course, year, description):

    st.markdown(f"""
    <div class="project-card">
        <h4>{title}</h4>
        <p>{description}</p>
        <p style="color:#8faec5; font-size:13px;">
            {course} | {year}
        </p>
    </div>
    """, unsafe_allow_html=True)


def section_anchor(anchor_id):

    st.markdown(
        f"<div id='{anchor_id}' class='section-anchor'></div>",
        unsafe_allow_html=True
    )


# =====================================================
# TOP NAVIGATION BAR
# SAME DESIGN AS YOUR ORIGINAL CODE
# =====================================================

nav_col1, nav_col2 = st.columns([0.8, 5.2])

with nav_col1:

    st.markdown(
        "<div class='top-logo'>SHAHEER.</div>",
        unsafe_allow_html=True
    )

with nav_col2:

    page = st.radio(
        "Navigation",
        [
            "Home",
            "About Me",
            "Education",
            "Experience",
            "Technical Projects",
            "Technical Skills",
            "Awards & Honors",
            "Activities & Memberships",
            "Contact"
        ],
        horizontal=True,
        label_visibility="collapsed",
        key="portfolio_navigation"
    )

st.divider()


# =====================================================
# NAVIGATION SCROLL FUNCTION
# Scrolls to the selected section after navigation
# =====================================================

section_ids = {
    "Home": "home",
    "About Me": "about",
    "Education": "education",
    "Experience": "experience",
    "Technical Projects": "projects",
    "Technical Skills": "skills",
    "Awards & Honors": "awards",
    "Activities & Memberships": "activities",
    "Contact": "contact"
}

selected_section = section_ids[page]

st.components.v1.html(
    f"""
    <script>
        const targetId = "{selected_section}";

        function scrollToSection() {{
            const target = window.parent.document.getElementById(targetId);

            if (target) {{
                target.scrollIntoView({{
                    behavior: "smooth",
                    block: "start"
                }});
            }}
        }}

        setTimeout(scrollToSection, 300);
    </script>
    """,
    height=0
)


# =====================================================
# HOME
# =====================================================

section_anchor("home")

col1, col2 = st.columns([1.6, 1])

with col1:

    st.markdown(
        "<p class='section-label'>WELCOME TO MY PORTFOLIO</p>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<h1 style='font-size:43px;'>ENGR. MUHAMMAD<br>"
        "<span class='highlight'>SHAHEER ATIQ</span></h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<h3>Mechanical (Automotive) Engineer</h3>",
        unsafe_allow_html=True
    )

    st.markdown("""
    <p class='subtitle'>
    Automotive Engineering Graduate | CFD & FEA |
    Electric Vehicle Technology
    </p>
    """, unsafe_allow_html=True)

    st.write("")

    st.write("""
    I am a Mechanical (Automotive) Engineer and Gold Medalist
    from the University of Engineering and Technology, Lahore.

    My academic background includes computational fluid dynamics,
    structural analysis, automotive systems, thermal engineering
    and sustainable transportation.

    I currently work in the After-Sales Department at Capital
    Smart Motors, where I support dealership operations,
    warranty processes and electric vehicle technology.
    """)

    st.info(
        "Interested in engineering innovation, research "
        "and sustainable mobility."
    )

    st.markdown(
        "[Connect on LinkedIn](https://www.linkedin.com/in/"
        "engr-muhammad-shaheer-8297382b3)"
    )

with col2:

    if PROFILE_IMAGE.is_file():

        try:
            from PIL import Image

            with Image.open(PROFILE_IMAGE) as img:
                img.load()
                st.image(
                    img.copy(),
                    width=300,
                    caption="Engr. Muhammad Shaheer Atiq"
                )

        except Exception:

            st.warning("Profile image could not be loaded.")

            st.caption(
                "Please upload a valid JPG, PNG or WebP image."
            )

    else:

        st.warning("Profile picture not found.")

        st.caption(
            "Expected location: images/profile.webp"
        )

st.divider()

section_heading("PROFILE AT A GLANCE")

c1, c2, c3, c4 = st.columns(4)

c1.metric("CGPA", "3.808 / 4.00")
c2.metric("IELTS", "Band 7.0")
c3.metric("Dean's Honours", "6 Awards")
c4.metric("Degree", "BS Automotive")

st.divider()

section_heading("AREAS OF INTEREST")

interests = [
    "Mechanical Design & Optimization",
    "Aerodynamics & Fluid Flow",
    "Electric Vehicle Technology",
    "Research & Development",
    "Renewable Energy",
    "Sustainable Transportation"
]

cols = st.columns(3)

for i, interest in enumerate(interests):

    with cols[i % 3]:

        st.markdown(
            f"<div class='project-card'>"
            f"<p style='color:#42c8ed;font-weight:bold;'>"
            f"{interest}</p></div>",
            unsafe_allow_html=True
        )


# =====================================================
# ABOUT ME
# =====================================================

st.divider()
section_anchor("about")

section_heading(
    "About Me",
    "Mechanical (Automotive) Engineer | Research Enthusiast"
)

st.write("""
I am a Mechanical (Automotive) Engineer who graduated from
the University of Engineering and Technology, Lahore, with
a CGPA of 3.808/4.00 and a Gold Medal for achieving the
highest CGPA in my batch.

My undergraduate studies provided a strong foundation in
automotive engineering, mechanical design, fluid mechanics,
thermodynamics, vehicle electronics, energy storage and
engineering simulation.

My final-year research focused on the aerodynamic wake effects
of a Formula 1 car using Computational Fluid Dynamics (CFD)
in ANSYS Fluent. Through this work, I developed experience
in geometry preparation, computational domain development,
meshing, boundary conditions and aerodynamic performance analysis.

Professionally, I work in the After-Sales Department at
Capital Smart Motors, supporting electric vehicle operations,
dealership processes, warranty documentation and technical
training.

I am particularly interested in sustainable transportation,
electric vehicle technologies, battery thermal management,
engineering optimization and research and development.
""")

st.divider()

section_heading("RESEARCH INTERESTS")

st.markdown("""
- Electric Vehicle Technology and Sustainable Mobility
- Battery Thermal Management Systems
- Computational Fluid Dynamics
- Aerodynamic Performance Optimization
- Structural Design and Lightweight Optimization
- Renewable Energy and Green Industrial Operations
""")


# =====================================================
# EDUCATION
# =====================================================

st.divider()
section_anchor("education")

section_heading(
    "Education",
    "Academic background and research experience"
)

st.subheader(
    "Bachelor of Science in Automotive Engineering"
)

st.markdown(
    "**University of Engineering and Technology, Lahore**"
)

st.caption("2021 – 2025")

st.markdown("""
- CGPA: **3.808 / 4.00**
- Percentage: **95.2%**
- Grade: **A**
- Gold Medal – Highest CGPA in Batch
""")

st.markdown("**Research Thesis**")

st.write("""
Aerodynamic Study of the Wake Effects on a Formula 1 Car
Using Computational Fluid Dynamics (ANSYS Fluent).
""")

st.markdown("**Research Work**")

st.markdown("""
- Developed a detailed Formula 1 car CFD model in ANSYS Workbench.
- Prepared vehicle geometry and computational domain.
- Established boundary conditions and generated computational mesh.
- Simulated free-stream and wake conditions.
- Analyzed flow behaviour, pressure distribution and turbulence.
- Evaluated drag and downforce contributions of the front wing,
  floor, diffuser, rear wing and bodywork.
""")

st.divider()

st.subheader("Intermediate – Pre-Engineering (FSc)")

st.markdown(
    "**Government Islamia College, Civil Lines, Lahore**"
)

st.caption("2017 – 2019")

st.write("""
Marks: 936 / 1100 | 85.09% | Grade A
""")

st.divider()

st.subheader("Matriculation – Computer Science")

st.markdown("**Hashmat Memorial School System**")

st.caption("2015 – 2017")

st.write("""
Marks: 797 / 1100 | 72.45% | Grade A
""")

st.divider()

st.subheader("English Language Proficiency")

st.markdown(
    "**IELTS Academic – Cambridge English Assessment**"
)

st.write("""
- Overall Band: 7.0
- CEFR Level: B2
- Test Date: 26 February 2023
""")


# =====================================================
# INDUSTRIAL EXPERIENCE
# =====================================================

st.divider()
section_anchor("experience")

section_heading(
    "Industrial Experience",
    "Professional and industrial training"
)

st.subheader(
    "Trainee Engineer – After-Sales Department"
)

st.markdown(
    "**Capital Smart Motors | Lahore, Pakistan**"
)

st.caption("27 October 2025 – Present")

st.markdown("**Key Responsibilities**")

st.markdown("""
- Manage after-sales documentation and warranty records
  using the Dealer Management System (DMS).
- Prepare and maintain Excel records for PDI, Long Storage,
  DQIR, Repair Orders (RO) and Receiving operations.
- Verify vehicle, customer and warranty information within
  the DMS.
- Handle warranty and spare parts portals to support
  after-sales operations and service record management.
- Coordinate with multiple departments to finalize
  documentation and maintain organized digital records.
- Conduct training sessions for dealership staff on DMS
  usage and after-sales processes.
""")

st.divider()

st.subheader(
    "Intern Engineer – Production & Quality Department"
)

st.caption("1 July 2024 – 31 August 2024")

st.markdown("**Industrial Training Experience**")

st.markdown("""
- Gained practical exposure to forging processes, die design
  considerations, material selection and metal forming.
- Rotated through inspection, machining and quality control
  departments.
- Learned manufacturing workflows and industrial operations.
- Developed an understanding of defect identification,
  quality standards and basic process optimization.
""")


# =====================================================
# TECHNICAL PROJECTS
# =====================================================

st.divider()
section_anchor("projects")

section_heading(
    "Technical Projects",
    "Academic projects, engineering analysis and practical research"
)

st.subheader(
    "Computational Fluid Dynamics & Aerodynamics"
)

project_card(
    "Aerodynamic Study of Wake Effects on a Formula 1 Car",
    "Final-Year Research Thesis | UET Lahore",
    "2025",
    "Developed a CFD model in ANSYS Fluent to investigate "
    "free-stream and wake flow, pressure distribution, "
    "turbulence and aerodynamic forces."
)

project_card(
    "Aerodynamic Analysis and Theoretical Validation of Mitsubishi Lancer",
    "Problem-Based Learning – Computational Fluid Dynamics",
    "2024",
    "Conducted aerodynamic analysis and theoretical validation "
    "of a Mitsubishi Lancer using ANSYS Fluent."
)

project_card(
    "CFD Analysis of Diesel Engine Combustion Using Sector Model",
    "Problem-Based Learning – Combustion Analysis",
    "2024",
    "Studied diesel engine combustion behaviour using a sector "
    "model and ANSYS Fluent."
)

project_card(
    "Unsteady Flow and Vortex Shedding Over a Circular Cylinder",
    "Open-Ended Lab – Fluid Mechanics",
    "2022",
    "Investigated unsteady flow behaviour and vortex shedding "
    "around a circular cylinder using ANSYS Fluent."
)

st.divider()

st.subheader(
    "Structural Design & Mechanical Engineering"
)

project_card(
    "Structural Analysis and Theoretical Validation of a 22-Wheel Truck Chassis",
    "Problem-Based Learning – Vehicle Structural Design",
    "2024",
    "Designed and evaluated a heavy-duty truck chassis using "
    "SolidWorks and structural analysis methods."
)

project_card(
    "Structural Analysis of Ain Dubai Ferris Wheel Capsules",
    "Problem-Based Learning – Mechanics of Materials",
    "2022",
    "Performed structural analysis of Ferris wheel capsules "
    "to study mechanical behaviour and structural performance."
)

project_card(
    "Performance and Material Analysis of Brake Pads",
    "Problem-Based Learning – Heat & Mass Transfer",
    "2023",
    "Studied brake pad performance and material selection "
    "for automotive applications."
)

project_card(
    "Tribological Analysis and Material Selection for Cylinder Liners",
    "Problem-Based Learning – Vehicle Tribology",
    "2023",
    "Evaluated tribological behaviour and material selection "
    "for automotive cylinder liner applications."
)

st.divider()

st.subheader(
    "Thermal Systems & Vehicle Engineering"
)

project_card(
    "Experimental Analysis of Automotive Air-Conditioning Performance",
    "Problem-Based Learning – Vehicle Air Conditioning",
    "2024",
    "Analyzed automotive air-conditioning performance under "
    "varying operating conditions."
)

project_card(
    "Cooling Load Calculation and Air-Conditioning System Analysis for Volkswagen Arteon",
    "Problem-Based Learning – Vehicle Air Conditioning",
    "2024",
    "Performed cooling load calculations and air-conditioning "
    "system analysis using HAP."
)

project_card(
    "Experimental Heat Transfer Analysis of an Automotive Radiator",
    "Open-Ended Lab – Heat & Mass Transfer",
    "2023",
    "Investigated radiator heat transfer under forced and "
    "natural convection conditions."
)

st.divider()

st.subheader(
    "Electric Vehicles, Energy & Other Projects"
)

project_card(
    "Design and Analysis of a Differential Planetary Transmission",
    "Problem-Based Learning – Hybrid & Electric Vehicles",
    "2021",
    "Studied the design and analysis of a differential planetary "
    "transmission system for road vehicles."
)

project_card(
    "Stoichiometric and Combustion Analysis of Alcohol-Based Fuels",
    "Problem-Based Learning – Fuels and Combustion",
    "2023",
    "Analyzed alcohol-based fuels for four-stroke spark-ignition "
    "and diesel engines."
)

project_card(
    "Process Evaluation and Material Selection for Additive Manufacturing",
    "Problem-Based Learning – Additive Manufacturing",
    "2024",
    "Evaluated manufacturing processes and material selection "
    "for car key subassemblies."
)

project_card(
    "Performance-Driven Analysis of Concentrated Solar Power Technologies",
    "Problem-Based Learning – Thermodynamics",
    "2023",
    "Evaluated concentrated solar power technologies and their "
    "potential applications in Pakistan."
)

project_card(
    "Design of an Adaptive Vehicle Headlight System",
    "Problem-Based Learning – Automotive Electronics",
    "2022",
    "Developed an adaptive vehicle headlight system concept "
    "for improved road illumination."
)

project_card(
    "Development of an Automotive Anti-Theft Alarm System",
    "Problem-Based Learning – Electrical Engineering & Electronics",
    "2022",
    "Worked on the development and functional analysis of an "
    "automotive anti-theft alarm system."
)


# =====================================================
# TECHNICAL SKILLS
# =====================================================

st.divider()
section_anchor("skills")

section_heading(
    "Technical Skills",
    "Engineering software, programming and professional capabilities"
)

st.subheader("Programming")

st.markdown("""
- MATLAB
- Python
""")

st.divider()

st.subheader("Mechanical Design & Simulation")

st.markdown("""
- ANSYS Workbench
- ANSYS Fluent
- ANSYS Static Structural
- ANSYS Steady-State Thermal
- ANSYS Mechanical APDL
- ANSYS Explicit Dynamics
- SolidWorks
- AutoCAD
""")

st.divider()

st.subheader("Engineering & Management")

st.markdown("""
- Project Management
- Computational Fluid Dynamics (CFD)
- Finite Element Analysis (FEA)
- Mechanical Design
- Automotive Engineering
- Technical Documentation
- Microsoft Office
""")

st.divider()

st.subheader("Interpersonal Skills")

st.markdown("""
- Cross-Functional Team Collaboration
- Effective Communication
- Critical Thinking
- Cultural Intelligence
- Technical Training
""")


# =====================================================
# AWARDS & HONORS
# =====================================================

st.divider()
section_anchor("awards")

section_heading(
    "Awards & Honors",
    "Academic achievements and recognition"
)

st.subheader(
    "Gold Medal – Automotive Engineering"
)

st.write("""
University of Engineering and Technology, Lahore | 2025

Awarded for achieving the highest CGPA in the graduating batch.
""")

st.divider()

st.subheader(
    "Chief Minister Honhaar Scholarship"
)

st.write("""
University of Engineering and Technology, Lahore | 2025

Awarded in recognition of academic excellence.
""")

st.divider()

st.subheader(
    "Prime Minister Laptop Scheme"
)

st.write("""
2023

Received recognition through the Prime Minister Laptop
Scheme based on academic performance.
""")

st.divider()

st.subheader("Dean's Honour Roll")

st.write("""
Six Dean's Honour Roll awards for academic performance
during undergraduate studies.
""")


# =====================================================
# ACTIVITIES & PROFESSIONAL MEMBERSHIPS
# =====================================================

st.divider()
section_anchor("activities")

section_heading(
    "Activities & Memberships",
    "Leadership, extracurricular activities and professional registration"
)

st.subheader(
    "Society of Automotive Engineers (SAE) – UET Lahore"
)

st.markdown(
    "**Executive – Public Relations | 2024–2025**"
)

st.write("""
Participated in student society activities and public
relations initiatives related to automotive engineering.
""")

st.divider()

st.subheader("Kara Kamal")

st.markdown(
    "**General Member – Graphic Designer | 2023–2025**"
)

st.write("""
Contributed to society activities and graphic design work.
""")

st.divider()

st.subheader("Pakistan Engineering Council")

st.markdown(
    "**Registered Engineer – Lifetime Membership**"
)

st.write("""
Professionally registered with the Pakistan Engineering Council.
""")


# =====================================================
# CONTACT
# =====================================================

st.divider()
section_anchor("contact")

section_heading(
    "Contact Me",
    "Let's connect for engineering opportunities and research collaborations"
)

st.subheader("Muhammad Shaheer Atiq")

st.write("Mechanical (Automotive) Engineer")

st.write("Lahore, Pakistan")

st.divider()

st.markdown("### Email")

st.markdown(
    "[2021au7@student.uet.edu.pk](mailto:2021au7@student.uet.edu.pk)"
)

st.markdown("### Phone")

st.markdown(
    "[+92-313-0270884](tel:+923130270884)"
)

st.markdown("### LinkedIn")

st.markdown(
    "[linkedin.com/in/engr-muhammad-shaheer-8297382b3]"
    "(https://www.linkedin.com/in/engr-muhammad-shaheer-8297382b3)"
)

st.divider()

st.info("""
I welcome opportunities related to automotive engineering,
electric vehicle technologies, sustainable transportation,
engineering research and postgraduate studies.
""")


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.markdown(
    "<h4 style='color:#42c8ed; text-align:center;'>"
    "ENGR. MUHAMMAD SHAHEER ATIQ</h4>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='color:#8faec5; text-align:center;'>"
    "Mechanical (Automotive) Engineer | Engineering Portfolio"
    "</p>",
    unsafe_allow_html=True
)

st.caption("© 2026 Muhammad Shaheer Atiq. All Rights Reserved.")
