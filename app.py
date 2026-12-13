
from pathlib import Path
import streamlit as st

# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Muhammad Shaheer Atiq | Engineering Portfolio",
    page_icon="⚙️",
    layout="wide"
)

# -----------------------------------
# PROFILE IMAGE LOCATION
# -----------------------------------

BASE_DIR = Path(__file__).resolve().parent
PROFILE_IMAGE = BASE_DIR / "images" / "profile.webp"

# -----------------------------------
# WEBSITE STYLING
# -----------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #0b1726;
    color: white;
}

h1, h2, h3, h4, p, label {
    color: white;
}

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

.highlight {
    color: #45c4e8;
}

[data-testid="stSidebar"] {
    background-color: #101f32;
}

[data-testid="stMetric"] {
    background-color: #142840;
    padding: 18px;
    border-radius: 10px;
}

.stButton button {
    background-color: #45c4e8;
    color: #0b1726;
    border-radius: 8px;
    border: none;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------------
# SIDEBAR NAVIGATION
# -----------------------------------

st.sidebar.title("MY PORTFOLIO")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "About Me",
        "Experience",
        "Projects",
        "Skills",
        "Achievements",
        "Contact"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Automotive Engineer | EV Technology")

# -----------------------------------
# HOME
# -----------------------------------

if page == "Home":

    col1, col2 = st.columns([1.5, 1])

    with col1:
        st.markdown(
            "<h1>SHAHEER. PORTFOLIO</h1>",
            unsafe_allow_html=True
        )

        st.markdown(
            "<h3 class='highlight'>AUTOMOTIVE ENGINEER | EV TECHNOLOGY</h3>",
            unsafe_allow_html=True
        )

        st.write("")

        st.write("""
        Welcome to my engineering portfolio.

        I am Muhammad Shaheer Atiq, an Automotive Engineering
        graduate from the University of Engineering and Technology,
        Lahore, with professional experience in Electric Vehicle
        technical support and after-sales engineering.

        My goal is to contribute to sustainable mobility through
        engineering innovation, research and practical experience.
        """)

        st.write("")
        st.info("Engineering a Sustainable Mobility Future")

    with col2:
        if PROFILE_IMAGE.is_file():
            st.image(
                str(PROFILE_IMAGE),
                width=280,
                caption="Muhammad Shaheer Atiq"
            )
        else:
            st.error("Profile picture not found.")
            st.write("Expected location:")
            st.code("images/profile.webp")

    st.divider()

    st.subheader("Professional Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Degree", "BS Automotive")
    col2.metric("University", "UET Lahore")
    col3.metric("Specialization", "EV Technology")

    st.write("")
    st.write("""
    Explore my academic background, professional experience,
    technical skills and engineering projects using the
    navigation menu.
    """)

# -----------------------------------
# ABOUT ME
# -----------------------------------

elif page == "About Me":

    st.title("About Me")

    st.write("""
    I am an Automotive Engineer with an academic background in
    vehicle engineering, electrical systems, energy storage and
    engineering design.

    My professional experience is focused on electric vehicle
    technical support, dealership assistance and after-sales
    engineering operations.

    My academic and professional interests include:

    - Electric Vehicle Technology
    - Sustainable Transportation
    - Vehicle Dynamics
    - Battery Thermal Management
    - Energy Storage Technologies
    - Computational Fluid Dynamics
    - Structural Design and Optimization

    I aim to contribute to the development of sustainable
    mobility technologies through engineering research and
    practical experience.
    """)

# -----------------------------------
# PROFESSIONAL EXPERIENCE
# -----------------------------------

elif page == "Experience":

    st.title("Professional Experience")

    st.subheader("Technical Support Engineer")

    st.markdown("**Capital Smart Motors (Pvt.) Ltd.**")

    st.caption("After-Sales Department | Electric Vehicle Industry")

    st.write("""
    Working in the After-Sales Department, supporting electric
    vehicle technology and dealership operations across Pakistan.
    """)

    st.markdown("""
    **Key Responsibilities**

    - Provide technical support for electric vehicle issues.
    - Review dealership technical reports and recommend solutions.
    - Support regional teams in vehicle diagnosis and troubleshooting.
    - Coordinate directly with international OEMs on critical cases.
    - Assist in Root Cause Analysis (RCA) reports.
    - Support warranty claim processing and technical documentation.
    - Help dealerships understand EV technology and support
      customers adapting to electric vehicles.
    """)

# -----------------------------------
# ENGINEERING PROJECTS
# -----------------------------------

elif page == "Projects":

    st.title("Engineering Projects")

    st.subheader("1. F1 Aerodynamic Analysis")

    st.write("""
    Conducted Computational Fluid Dynamics (CFD) analysis of
    Formula One vehicle aerodynamics using SolidWorks and
    ANSYS Fluent.

    The project focused on external airflow, aerodynamic forces,
    drag and downforce.
    """)

    st.divider()

    st.subheader("2. Heavy-Duty Truck Chassis Optimization")

    st.write("""
    Designed and performed stress-based lightweight optimization
    of a conventional 22-wheeler truck chassis using SolidWorks
    and ANSYS Workbench Static Structural.

    The objective was to identify lower-stress regions and
    reduce unnecessary material while considering its potential
    application in electric vehicle chassis design.
    """)

    st.divider()

    st.subheader("3. Ethanol-Gasoline Blend Analysis")

    st.write("""
    Studied ethanol-gasoline fuel blends ranging from E10 to E90
    to evaluate their potential application in internal
    combustion engines and sustainable transportation.
    """)

    st.divider()

    st.subheader("4. Vehicle Performance Testing")

    st.write("""
    Participated in three-wheeler vehicle performance testing,
    including acceleration, slope performance, braking and
    emission measurements.
    """)

    st.divider()

    st.subheader("5. Radiator Performance Testing")

    st.write("""
    Conducted radiator testing by examining coolant temperature,
    flow rate, heat rejection and thermal effectiveness.
    """)

# -----------------------------------
# TECHNICAL SKILLS
# -----------------------------------

elif page == "Skills":

    st.title("Technical Skills")

    st.subheader("Engineering Software")

    st.markdown("""
    - SolidWorks
    - ANSYS Workbench
    - ANSYS Fluent
    - MATLAB
    - AutoCAD
    """)

    st.divider()

    st.subheader("Engineering Knowledge")

    st.markdown("""
    - Electric Vehicle Technology
    - Automotive Electronics
    - Vehicle Instrumentation and Control Systems
    - Hybrid Vehicle Technology
    - Energy Storage Systems
    - Computational Fluid Dynamics
    - Finite Element Analysis
    - Vehicle Dynamics
    - Thermal Management
    """)

# -----------------------------------
# ACADEMIC ACHIEVEMENTS
# -----------------------------------

elif page == "Achievements":

    st.title("Academic Achievements")

    st.markdown("""
    - Gold Medal – BS Automotive Engineering.
    - Six Dean's Honour Roll awards.
    - Highest CGPA in the graduating batch.
    - Engineering projects in CFD and structural optimization.
    """)

    st.divider()

    st.subheader("Education")

    st.markdown("**BS Automotive Engineering**")

    st.write("University of Engineering and Technology (UET), Lahore")

# -----------------------------------
# CONTACT
# -----------------------------------

elif page == "Contact":

    st.title("Contact Me")

    st.write("""
    I am open to engineering opportunities, academic
    collaborations and research discussions in electric
    vehicles and sustainable transportation.
    """)

    st.subheader("Get in Touch")

    st.write("**Email:** Add your email address here")
    st.write("**LinkedIn:** Add your LinkedIn profile URL here")

# -----------------------------------
# FOOTER
# -----------------------------------

st.divider()

st.markdown(
    "<p style='text-align:center; color:#8da5bd;'>"
    "© 2026 Muhammad Shaheer Atiq | Engineering Portfolio"
    "</p>",
    unsafe_allow_html=True
)
