import streamlit as st

st.set_page_config(
    page_title="Engineering Portfolio",
    page_icon="⚙️",
    layout="wide"
)

# Website styling
st.markdown("""
<style>
.stApp {
    background-color: #0b1726;
    color: white;
}
h1, h2, h3, p, label {
    color: white;
}
.block-container {
    padding-top: 3rem;
}
.highlight {
    color: #45c4e8;
}
</style>
""", unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("MY PORTFOLIO")
page = st.sidebar.radio(
    "Navigation",
    ["Home", "About Me", "Experience",
     "Projects", "Skills", "Achievements", "Contact"]
)

# HOME
if page == "Home":
    st.markdown("<h1>Automotive Engineer</h1>", unsafe_allow_html=True)
    st.markdown(
        "<h3 class='highlight'>Electric Vehicles | Automotive Engineering | Sustainable Transportation</h3>",
        unsafe_allow_html=True
    )
    st.write("""
    Welcome to my engineering portfolio.

    I am an Automotive Engineering graduate from the
    University of Engineering and Technology, Lahore,
    with professional experience in Electric Vehicle
    technical support and after-sales engineering.
    """)

    st.divider()
    col1, col2, col3 = st.columns(3)
    col1.metric("Degree", "BS Automotive")
    col2.metric("University", "UET Lahore")
    col3.metric("Specialization", "EV Technology")

    st.info(
        "Explore my academic background, professional experience "
        "and engineering projects using the navigation menu."
    )

# ABOUT
elif page == "About Me":
    st.title("About Me")
    st.write("""
    I am an Automotive Engineer with an academic background in
    vehicle engineering, electrical systems, energy storage and
    engineering design.

    My interests include electric vehicles, sustainable
    transportation, vehicle dynamics, thermal management and
    engineering simulation.

    I aim to contribute to the development of sustainable mobility
    technologies through engineering research and practical experience.
    """)

# EXPERIENCE
elif page == "Experience":
    st.title("Professional Experience")
    st.subheader("Technical Support Engineer")
    st.markdown("**Capital Smart Motors (Pvt.) Ltd.**")
    st.write("""
    Working in the After-Sales Department, supporting electric vehicle
    technology and dealership operations across Pakistan.
    """)
    st.markdown("""
    - Provide technical support for electric vehicle issues.
    - Review dealership technical reports and recommend solutions.
    - Coordinate with international OEMs on critical cases.
    - Support technical diagnosis and root cause analysis.
    - Assist dealerships in understanding EV technology.
    """)

# PROJECTS
elif page == "Projects":
    st.title("Engineering Projects")

    st.subheader("1. F1 Aerodynamic Analysis")
    st.write("""
    Conducted CFD analysis of Formula One vehicle aerodynamics using
    SolidWorks and ANSYS Fluent, focusing on aerodynamic forces,
    drag and downforce.
    """)

    st.divider()
    st.subheader("2. Heavy-Duty Truck Chassis Optimization")
    st.write("""
    Designed and performed stress-based lightweight optimization of
    a conventional 22-wheeler truck chassis using SolidWorks and
    ANSYS Workbench.
    """)

    st.divider()
    st.subheader("3. Ethanol-Gasoline Blend Analysis")
    st.write("""
    Studied ethanol-gasoline fuel blends from E10 to E90 for their
    potential application in internal combustion engines and
    sustainable transportation.
    """)

# SKILLS
elif page == "Skills":
    st.title("Technical Skills")
    st.markdown("""
    **Engineering Software**
    - SolidWorks
    - ANSYS Workbench
    - MATLAB
    - AutoCAD

    **Engineering Knowledge**
    - Electric Vehicle Technology
    - Automotive Electronics
    - Vehicle Dynamics
    - Energy Storage Systems
    - Computational Fluid Dynamics
    - Finite Element Analysis
    """)

# ACHIEVEMENTS
elif page == "Achievements":
    st.title("Academic Achievements")
    st.markdown("""
    - Gold Medal – BS Automotive Engineering.
    - Six Dean's Honour Roll awards.
    - Highest CGPA in the graduating batch.
    - Academic projects in vehicle engineering, CFD and
      structural optimization.
    """)

# CONTACT
elif page == "Contact":
    st.title("Contact Me")
    st.write(
        "I am open to engineering opportunities, academic "
        "collaborations and research discussions."
    )
    st.write("Email: Add your email address here")
    st.write("LinkedIn: Add your LinkedIn profile here")
