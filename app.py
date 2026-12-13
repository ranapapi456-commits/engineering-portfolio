from pathlib import Path
import zipfile

base = Path("/mnt/data/engineering_portfolio_v2")
base.mkdir(parents=True, exist_ok=True)

app = '''import streamlit as st
from pathlib import Path

# PERSONAL DETAILS: replace these sample values with your own
NAME = "Your Name"
ROLE = "Automotive Engineer"
EMAIL = "your.email@example.com"
LINKEDIN = "https://www.linkedin.com/in/your-profile/"
LOCATION = "Pakistan"
PROFILE_IMAGE = Path("assets/profile.jpg")
CV_FILE = Path("assets/CV.pdf")

st.set_page_config(page_title=f"{NAME} | Engineering Portfolio", page_icon="⚙️", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
.stApp {background: linear-gradient(135deg,#091522 0%,#10243a 55%,#0b1726 100%); color:#f4f7fb; font-family:'DM Sans',sans-serif;}
.block-container {max-width:1180px;padding-top:2.2rem;padding-bottom:4rem;}
h1,h2,h3 {font-family:'Manrope',sans-serif!important;color:#f7f9fc!important;}
p,li,label {color:#d6e0eb;}
[data-testid="stSidebar"] {background:#081321;border-right:1px solid rgba(150,180,210,.16);}
[data-testid="stSidebar"] * {color:#eaf1f8;}
.eyebrow {color:#65cbea;font-size:.78rem;font-weight:700;letter-spacing:.16em;text-transform:uppercase;}
.hero-title {font-family:'Manrope',sans-serif;font-size:clamp(2.4rem,6vw,4.5rem);line-height:1.08;font-weight:800;color:white;margin:.55rem 0 1rem;}
.hero-copy {color:#bdcbd9;font-size:1.08rem;line-height:1.8;max-width:760px;}
.panel {background:rgba(18,36,58,.88);border:1px solid rgba(145,180,210,.19);border-radius:18px;padding:1.25rem 1.35rem;height:100%;}
.section-kicker {color:#65cbea;font-size:.75rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase;}
.tag {display:inline-block;border:1px solid rgba(101,203,234,.38);background:rgba(87,197,232,.09);color:#9be2f5;border-radius:999px;padding:.28rem .65rem;margin:.18rem;font-size:.78rem;}
a {color:#70d2f0!important;}
.stButton>button,.stDownloadButton>button {background:#57c5e8;color:#071522;border:0;border-radius:10px;font-weight:700;}
hr {border-color:rgba(160,190,220,.18);}
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    if PROFILE_IMAGE.exists():
        st.image(str(PROFILE_IMAGE), width=145)
    st.markdown(f"## {NAME}")
    st.caption(ROLE)
    st.divider()
    page = st.radio("NAVIGATION", ["Home","About","Experience","Projects","Skills","Achievements","Contact"])
    st.divider()
    st.caption(LOCATION)
    st.markdown(f"[LinkedIn profile]({LINKEDIN})")

if page == "Home":
    left, right = st.columns([1.65,1], gap="large")
    with left:
        st.markdown('<div class="eyebrow">AUTOMOTIVE ENGINEERING · ELECTRIC MOBILITY</div>', unsafe_allow_html=True)
        st.markdown('<div class="hero-title">Engineering a Sustainable Mobility Future.</div>', unsafe_allow_html=True)
        st.markdown('<div class="hero-copy">Automotive Engineering graduate with professional experience in electric-vehicle technical support, engineering analysis and sustainable transportation.</div>', unsafe_allow_html=True)
        st.write("")
        if CV_FILE.exists():
            st.download_button("Download CV", CV_FILE.read_bytes(), file_name="Engineering_CV.pdf", mime="application/pdf")
        else:
            st.caption("Add your CV as assets/CV.pdf to enable the download button.")
    with right:
        if PROFILE_IMAGE.exists():
            st.image(str(PROFILE_IMAGE), use_container_width=True)
        else:
            st.markdown('<div class="panel" style="min-height:250px;text-align:center;padding-top:65px;"><div style="font-size:4rem;">⚙️</div><b>Engineering Portfolio</b><p>Add a professional photo at assets/profile.jpg</p></div>', unsafe_allow_html=True)
    st.write("")
    c1,c2,c3 = st.columns(3)
    for col,number,label in [(c1,"BS","Automotive Engineering"),(c2,"EV","Technical Support"),(c3,"CFD / FEA","Engineering Simulation")]:
        with col:
            st.markdown(f'<div class="panel"><div style="font-size:1.7rem;font-weight:800;color:#65cbea;">{number}</div><div>{label}</div></div>',unsafe_allow_html=True)
    st.write("")
    st.markdown("### Areas of interest")
    st.markdown(''.join(f'<span class="tag">{x}</span>' for x in ["Electric Vehicles","Sustainable Transportation","Vehicle Engineering","Thermal Management","CFD","Structural Analysis"]),unsafe_allow_html=True)

elif page == "About":
    st.markdown('<div class="section-kicker">PROFILE</div>',unsafe_allow_html=True)
    st.title("About Me")
    st.write("I am an Automotive Engineering graduate from the University of Engineering and Technology, Lahore. My academic background covers vehicle systems, automotive electronics, energy storage, engineering design and simulation.")
    st.write("My professional experience in electric-vehicle after-sales technical support has strengthened my interest in EV technology, fault diagnosis, technical problem-solving and the transition towards sustainable mobility.")
    st.write("I am particularly interested in electric powertrains, battery thermal management, vehicle performance and applying engineering analysis to real-world transportation challenges.")
    a,b=st.columns(2)
    with a: st.markdown('<div class="panel"><h3>Academic foundation</h3><p>Automotive engineering, vehicle electronics, energy storage, thermodynamics, fluid mechanics and structural analysis.</p></div>',unsafe_allow_html=True)
    with b: st.markdown('<div class="panel"><h3>Industry experience</h3><p>EV technical support, dealership coordination, technical reporting, fault diagnosis and communication with international OEM teams.</p></div>',unsafe_allow_html=True)

elif page == "Experience":
    st.markdown('<div class="section-kicker">CAREER</div>',unsafe_allow_html=True)
    st.title("Professional Experience")
    st.markdown('<div class="panel"><div class="section-kicker">AFTER-SALES DEPARTMENT</div><h3>Technical Support Engineer</h3><b>Capital Smart Motors (Pvt.) Ltd.</b><p>Pakistan</p><ul><li>Review dealership technical reports and provide guidance on vehicle issues.</li><li>Support technical diagnosis and troubleshooting of electric vehicles.</li><li>Coordinate with international OEM teams on critical technical cases.</li><li>Contribute technical findings and root-cause information to support issue resolution.</li><li>Help dealerships understand EV systems and support customer adoption of the technology.</li></ul></div>',unsafe_allow_html=True)
    st.caption("Add your exact employment dates and verify each responsibility before publishing.")

elif page == "Projects":
    st.markdown('<div class="section-kicker">SELECTED WORK</div>',unsafe_allow_html=True)
    st.title("Engineering Projects")
    st.write("Add your own project images, results and reports to make each project more informative.")
    projects=[
        ("F1 Aerodynamic Analysis","CFD · ANSYS Fluent · SolidWorks","Analysed external aerodynamics of a Formula One vehicle, focusing on airflow behaviour and aerodynamic forces including drag and downforce.","Add simulation images, pressure contours, velocity plots and key findings."),
        ("Heavy-Duty Truck Chassis Lightweight Design","FEA · ANSYS Workbench · SolidWorks","Performed stress-based structural assessment of a conventional 22-wheeler truck chassis and investigated opportunities for weight reduction.","Add the chassis CAD model, stress plots, deformation results and mass comparison."),
        ("Ethanol-Gasoline Blend Study","Internal Combustion Engines · E10–E90","Studied ethanol-gasoline blends and their potential application in spark-ignition engines in the context of alternative fuels.","Add your test setup, methodology, performance data and conclusions."),
        ("Vehicle Performance Testing","Vehicle Testing · Data Analysis","Worked on vehicle performance testing activities including acceleration, gradientability, braking and emissions measurements.","Add test photographs, measurement tables and a short summary of results.")
    ]
    for i in range(0,len(projects),2):
        cols=st.columns(2,gap="large")
        for col,p in zip(cols,projects[i:i+2]):
            with col:
                st.markdown(f'<div class="panel"><div class="section-kicker">PROJECT {i+projects[i:i+2].index(p)+1:02d}</div><h3>{p[0]}</h3><div style="color:#65cbea;font-size:.82rem;">{p[1]}</div><p>{p[2]}</p><p style="color:#91a7bb;font-size:.85rem;">{p[3]}</p></div>',unsafe_allow_html=True)
        st.write("")

elif page == "Skills":
    st.markdown('<div class="section-kicker">CAPABILITIES</div>',unsafe_allow_html=True)
    st.title("Technical Skills")
    groups=[
        ("Engineering software",["SolidWorks","ANSYS Workbench","ANSYS Fluent","MATLAB","AutoCAD"]),
        ("Automotive knowledge",["Electric Vehicle Technology","Automotive Electronics","Vehicle Dynamics","Powertrain Systems"]),
        ("Engineering fundamentals",["Thermodynamics","Fluid Mechanics","Heat Transfer","Finite Element Analysis","Computational Fluid Dynamics"]),
        ("Professional skills",["Technical Reporting","Problem Solving","Team Coordination","OEM Communication"])
    ]
    for title,skills in groups:
        st.subheader(title)
        st.markdown(''.join(f'<span class="tag">{x}</span>' for x in skills),unsafe_allow_html=True)

elif page == "Achievements":
    st.markdown('<div class="section-kicker">RECOGNITION</div>',unsafe_allow_html=True)
    st.title("Academic Achievements")
    a,b=st.columns(2)
    with a: st.markdown('<div class="panel"><div style="font-size:2rem;">🏅</div><h3>Gold Medal</h3><p>BS Automotive Engineering, UET Lahore.</p></div>',unsafe_allow_html=True)
    with b: st.markdown('<div class="panel"><div style="font-size:2rem;">🎓</div><h3>Dean’s Honour Roll</h3><p>Six academic honours.</p></div>',unsafe_allow_html=True)
    st.info("Only publish achievements you can support with official records.")

elif page == "Contact":
    st.markdown('<div class="section-kicker">GET IN TOUCH</div>',unsafe_allow_html=True)
    st.title("Contact")
    st.write("For engineering opportunities, academic collaboration or professional discussions, feel free to get in touch.")
    st.markdown(f"**Email:** [{EMAIL}](mailto:{EMAIL})")
    st.markdown(f"**LinkedIn:** [Visit my LinkedIn profile]({LINKEDIN})")
    st.markdown(f"**Location:** {LOCATION}")
    st.caption("Replace the sample email and LinkedIn URL in app.py with your real public contact details.")

st.divider()
st.caption(f"© 2026 {NAME} · Engineering Portfolio")
'''

(base / "app.py").write_text(app, encoding="utf-8")
(base / "requirements.txt").write_text("streamlit\n", encoding="utf-8")
zip_path = Path("/mnt/data/engineering_portfolio_v2.zip")
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(base / "app.py", "app.py")
    z.write(base / "requirements.txt", "requirements.txt")
print("Created app.py, requirements.txt, and ZIP archive.")

