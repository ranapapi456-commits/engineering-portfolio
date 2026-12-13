
import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Engineering Portfolio | Muhammad Shaheer Atiq",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0b1220;
    color: #e5e7eb;
}

[data-testid="stSidebar"] {
    background: #111c2e;
    border-right: 1px solid #26354a;
}

[data-testid="stSidebar"] * {
    color: #e5e7eb;
}

.main .block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    max-width: 1150px;
}

.hero {
    padding: 35px;
    border-radius: 18px;
    background: linear-gradient(135deg, #14243b, #102f4c);
    border: 1px solid #294766;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 2.7rem;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 8px;
}

.hero h3 {
    color: #60a5fa;
    font-weight: 600;
}

.hero p {
    color: #cbd5e1;
    font-size: 1.05rem;
    line-height: 1.8;
}

.section-title {
    color: #60a5fa;
    font-size: 1.7rem;
    font-weight: 700;
    margin-top: 20px;
    margin-bottom: 15px;
}

.info-card {
    background: #142033;
    border: 1px solid #263b56;
    border-radius: 14px;
    padding: 22px;
    margin-bottom: 15px;
    min-height: 130px;
}

.info-card h3 {
    color: #60a5fa;
    font-size: 1.1rem;
}

.info-card p {
    color: #cbd5e1;
    line-height: 1.7;
}

.tag {
    display: inline-block;
    background: #1e3a5f;
    color: #bfdbfe;
    border: 1px solid #315780;
    border-radius: 20px;
    padding: 6px 12px;
    margin: 4px;
    font-size: 0.82rem;
}

.project-card {
    background: #142033;
    border: 1px solid #263b56;
    border-radius: 14px;
    padding: 22px;
    margin-bottom: 18px;
}

.project-card h3 {
    color: #93c5fd;
}

.project-card p, .project-card li {
    color: #cbd5e1;
    line-height: 1.7;
}

.small-note {
    color: #94a3b8;
    font-size: 0.85rem;
}

a {
    color: #60a5fa !important;
}

hr {
    border-color: #26354a;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

with st.sidebar:
    st.markdown("## ⚙️ Engineering Portfolio")
    st.markdown("---")

    page = st.radio(
        "Navigation",
        [
            "Home",
            "About Me",
            "Experience",
            "Projects",
            "Technical Skills",
            "Education & Achievements",
            "Contact"
        ]
    )

    st.markdown("---")
    st.markdown("**Muhammad Shaheer Atiq**")
    st.caption("Automotive Engineer | Electric Vehicles")
    st.caption("Pakistan")

# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>Muhammad Shaheer Atiq</h1>
        <h3>Automotive Engineer | Electric Vehicle Technology</h3>
        <p>
        An automotive engineering graduate with professional experience
        in electric vehicle after-sales technical support, vehicle diagnostics,
        engineering analysis, and technical problem-solving.
        I am interested in sustainable transportation, electric mobility,
        and advanced automotive technologies.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Professional Overview</div>',
                unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="info-card">
            <h3>🚗 Automotive Engineering</h3>
            <p>Vehicle systems, automotive electronics, diagnostics and engineering analysis.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <h3>⚡ Electric Mobility</h3>
            <p>Electric vehicle technology, after-sales support and sustainable transportation.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="info-card">
            <h3>🔬 Engineering Analysis</h3>
            <p>CFD simulation, structural analysis, lightweight design and testing.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Areas of Interest</div>',
                unsafe_allow_html=True)

    interests = [
        "Electric Vehicles",
        "Battery Thermal Management",
        "Sustainable Transportation",
        "Vehicle Dynamics",
        "Computational Fluid Dynamics",
        "Lightweight Vehicle Design",
        "Energy Storage Systems"
    ]

    st.markdown(
        " ".join([f'<span class="tag">{item}</span>' for item in interests]),
        unsafe_allow_html=True
    )

    st.markdown("---")
    st.caption("Welcome to my engineering portfolio.")

# --------------------------------------------------
# ABOUT ME
# --------------------------------------------------

elif page == "About Me":

    st.title("About Me")

    st.write("""
    I am an Automotive Engineering graduate from the University of
    Engineering and Technology (UET), Lahore, with a strong academic
    background and practical exposure to automotive engineering.

    My academic journey developed my understanding of vehicle systems,
    automotive electronics, hybrid and electric vehicles, energy storage,
    and engineering design.

    Currently, I work in the After-Sales Department at Capital Smart Motors
    (Pvt.) Ltd., where I support electric vehicle technical operations.
    My responsibilities include reviewing dealership technical reports,
    supporting vehicle diagnosis, coordinating critical technical cases
    with international OEMs, and assisting in root cause analysis.

    I am particularly interested in electric vehicle technology,
    sustainable transportation, battery thermal management, and
    engineering solutions that improve vehicle efficiency and performance.
    """)

    st.markdown("### My Engineering Interests")

    st.markdown("""
    - Electric vehicle systems and technology
    - Battery thermal management
    - Sustainable transportation
    - Automotive electronics and control systems
    - Vehicle structural design and lightweight optimization
    - Computational fluid dynamics and finite element analysis
    """)

# --------------------------------------------------
# EXPERIENCE
# --------------------------------------------------

elif page == "Experience":

    st.title("Professional Experience")

    st.markdown("""
    <div class="project-card">
        <h3>Technical Support Engineer – After-Sales Department</h3>
        <h4>Capital Smart Motors (Pvt.) Ltd.</h4>
        <p class="small-note">Electric Vehicle Industry | Pakistan</p>
        <p>
        Supporting dealerships across Pakistan in electric vehicle
        technical operations, diagnosis and after-sales activities.
        </p>
        <ul>
            <li>Review dealership technical reports and provide technical solutions.</li>
            <li>Support regional teams in diagnosing and resolving vehicle issues.</li>
            <li>Coordinate with international OEMs on critical technical cases.</li>
            <li>Assist in preparing Root Cause Analysis (RCA) reports.</li>
            <li>Support warranty claims and technical case management.</li>
            <li>Help dealerships understand EV technology and support customer adaptation.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Professional Exposure")

    st.write("""
    Through my professional role, I have gained practical exposure to
    electric vehicle after-sales operations, dealership technical support,
    warranty procedures, vehicle inspection, and communication with
    international manufacturers.
    """)

# --------------------------------------------------
# PROJECTS
# --------------------------------------------------

elif page == "Projects":

    st.title("Engineering Projects")

    st.markdown("""
    <div class="project-card">
        <h3>01. CFD Analysis of Formula One Car Aerodynamics</h3>
        <p><b>Tools:</b> SolidWorks, ANSYS Workbench, ANSYS Fluent</p>
        <p>
        Conducted aerodynamic analysis of a Formula One vehicle to
        understand airflow behaviour and its influence on aerodynamic
        performance.
        </p>
        <ul>
            <li>Developed the vehicle geometry using SolidWorks.</li>
            <li>Prepared the computational domain and mesh.</li>
            <li>Performed external flow simulation using ANSYS Fluent.</li>
            <li>Studied aerodynamic drag, lift and downforce.</li>
        </ul>
    </div>

    <div class="project-card">
        <h3>02. Lightweight Design of a Heavy-Duty Truck Chassis</h3>
        <p><b>Tools:</b> SolidWorks, ANSYS Workbench – Static Structural</p>
        <p>
        Studied the structural behaviour of a conventional 22-wheeler
        truck chassis and explored stress-based material reduction
        to support lightweight vehicle design.
        </p>
        <ul>
            <li>Designed the chassis using SolidWorks.</li>
            <li>Performed static structural analysis.</li>
            <li>Identified regions with lower stress levels.</li>
            <li>Explored opportunities for material reduction.</li>
        </ul>
    </div>

    <div class="project-card">
        <h3>03. Performance Analysis of Ethanol-Gasoline Blends</h3>
        <p><b>Focus:</b> Alternative Fuels and Sustainability</p>
        <p>
        Investigated the performance of gasoline blended with ethanol
        at different concentrations, ranging from E10 to E90, to
        understand the potential of alternative fuels.
        </p>
    </div>

    <div class="project-card">
        <h3>04. Three-Wheel Loader Performance Testing</h3>
        <p><b>Focus:</b> Vehicle Testing and Performance Evaluation</p>
        <p>
        Participated in vehicle performance testing, including
        acceleration, slope performance, braking and emissions evaluation.
        </p>
    </div>

    <div class="project-card">
        <h3>05. Automotive Radiator Testing</h3>
        <p><b>Focus:</b> Thermal Engineering and Heat Transfer</p>
        <p>
        Studied radiator performance through coolant temperature,
        flow rate, heat rejection and thermal effectiveness measurements.
        </p>
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------
# TECHNICAL SKILLS
# --------------------------------------------------

elif page == "Technical Skills":

    st.title("Technical Skills")

    st.markdown("### Engineering Software")

    skills = {
        "SolidWorks": "3D modelling and engineering design",
        "ANSYS Workbench": "Finite element analysis and structural simulation",
        "ANSYS Fluent": "Computational fluid dynamics",
        "MATLAB": "Engineering calculations and analysis",
        "AutoCAD": "Technical drawings and drafting"
    }

    for skill, description in skills.items():
        st.markdown(f"**{skill}**")
        st.caption(description)

    st.markdown("---")
    st.markdown("### Engineering Knowledge")

    knowledge = [
        "Automotive Electronics",
        "Electric and Hybrid Vehicles",
        "Vehicle Instrumentation and Control Systems",
        "Energy Storage Technologies",
        "Vehicle Dynamics",
        "Thermodynamics",
        "Heat Transfer",
        "Fluid Mechanics",
        "Structural Analysis",
        "Automotive Systems"
    ]

    st.markdown(
        " ".join([f'<span class="tag">{item}</span>' for item in knowledge]),
        unsafe_allow_html=True
    )

    st.markdown("---")
    st.markdown("### Professional Skills")

    st.markdown("""
    - Technical problem-solving
    - Root Cause Analysis
    - Technical reporting
    - Team coordination
    - Communication with international OEMs
    - Dealership technical support
    """)

# --------------------------------------------------
# EDUCATION AND ACHIEVEMENTS
# --------------------------------------------------

elif page == "Education & Achievements":

    st.title("Education & Achievements")

    st.markdown("""
    <div class="project-card">
        <h3>Bachelor of Science – Automotive Engineering</h3>
        <h4>University of Engineering and Technology (UET), Lahore</h4>
        <p>
        Graduated with a strong academic record and specialization
        in automotive engineering subjects.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Academic Achievements")

    achievements = [
        "Gold Medal",
        "Highest CGPA in the Batch",
        "Six Dean's Honour Roll Awards"
    ]

    for item in achievements:
        st.markdown(f"- 🏅 {item}")

    st.markdown("---")
    st.markdown("### Relevant Academic Subjects")

    subjects = [
        "Automotive Electronics",
        "Hybrid Vehicle Technology",
        "Intelligent Vehicles",
        "Energy Storage Technologies",
        "Vehicle Instrumentation and Control",
        "Electrical Engineering",
        "Calculus",
        "Vector and Complex Analysis"
    ]

    st.markdown(
        " ".join([f'<span class="tag">{item}</span>' for item in subjects]),
        unsafe_allow_html=True
    )

# --------------------------------------------------
# CONTACT
# --------------------------------------------------

elif page == "Contact":

    st.title("Contact Me")

    st.write("""
    I welcome opportunities related to automotive engineering,
    electric vehicle technology, sustainable transportation,
    research and higher education.
    """)

    st.markdown("### Professional Links")

    st.write("**Name:** Muhammad Shaheer Atiq")
    st.write("**Location:** Pakistan")

    st.markdown("""
    Replace the example links below with your actual profiles:

    - [LinkedIn](https://www.linkedin.com/)
    - [GitHub](https://github.com/)
    """)

    st.info(
        "Add your professional email address and profile links "
        "to make this contact section complete."
    )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:#94a3b8;'>"
    "© 2026 Muhammad Shaheer Atiq | Engineering Portfolio"
    "</p>",
    unsafe_allow_html=True
)
