import json
import os
from pathlib import Path
from datetime import date, datetime
import streamlit as st

ROOT = Path(__file__).parent
DATA_FILE = ROOT / "data" / "site_data.json"
DATA_FILE.parent.mkdir(exist_ok=True)
LOGO_PATH = ROOT / "DFC LOGO.png"

DEFAULT = {
    "announcements": [
        {"title": "Welcome to Defence Focus Club", "body": "Follow this noticeboard for confirmed club announcements, programmes and opportunities.", "date": date.today().isoformat(), "tag": "Club update"}
    ],
    "events": [
        {"title": "Defence Career Orientation", "category": "Awareness", "date": "", "venue": "TKMCE", "description": "An introduction to career pathways, entry routes and the many ways students can serve."},
        {"title": "Meet the Experts", "category": "Interaction", "date": "", "venue": "TKMCE", "description": "A platform for students to learn from experienced professionals and ask informed questions."},
        {"title": "SSB & Leadership Workshop", "category": "Learning", "date": "", "venue": "TKMCE", "description": "Explore communication, teamwork, decision-making and the qualities of effective leadership."},
        {"title": "Club Community Meet", "category": "Community", "date": "", "venue": "TKMCE", "description": "Connect with fellow students, share interests and plan future club initiatives together."}
    ],
    "activities": [
        {"title": "Defence Awareness", "description": "Understand India's defence ecosystem, the services, important institutions and the role of national security."},
        {"title": "Career Pathways", "description": "Learn about officer-entry routes, eligibility basics, selection stages and where to find official information."},
        {"title": "Leadership & SSB", "description": "Build communication, confidence, teamwork and decision-making through guided learning activities."},
        {"title": "Expert Interactions", "description": "Engage with knowledgeable speakers, alumni and guests to hear perspectives and ask meaningful questions."},
        {"title": "Events & Workshops", "description": "Take part in talks, discussions, workshops and campus activities that turn curiosity into action."},
        {"title": "Community & Service", "description": "Collaborate with peers, share knowledge and contribute to a respectful, service-minded campus culture."}
    ],
    "services": [
        {"title": "Indian Army", "description": "Land · Discipline · Courage · Duty", "image": "https://commons.wikimedia.org/wiki/Special:FilePath/An_Indian_Army_soldier_in_snow_camouflage.jpg?width=1400"},
        {"title": "Indian Navy", "description": "Sea · Vigilance · Readiness · Resolve", "image": "https://commons.wikimedia.org/wiki/Special:FilePath/Indian_Navy_MARCOS_boarding_on_FV_Omari.jpg?width=1400"},
        {"title": "Indian Air Force", "description": "Air · Precision · Excellence · Innovation", "image": "https://commons.wikimedia.org/wiki/Special:FilePath/Indian_Air_Force_paratroopers_at_Air_Force_Day_Parade_2012.jpg?width=1400"}
    ],
    "team": [
        {"name": "Dr. Sharos H", "role": "Faculty Coordinator · Assistant Professor, Department of Mechanical Engineering", "initials": "SH"},
        {"name": "Kashinath", "role": "Student Coordinator", "initials": "K"},
        {"name": "Adhi", "role": "Student Coordination Team", "initials": "A"},
        {"name": "Akshay Das", "role": "Documentation", "initials": "AD"},
        {"name": "Hemand", "role": "Documentation", "initials": "H"},
        {"name": "Adithyan", "role": "Program Committee", "initials": "A"},
        {"name": "Anna", "role": "Program Committee", "initials": "A"},
        {"name": "Anusree", "role": "Program Committee", "initials": "A"},
        {"name": "Akshith K", "role": "4th Year Representative", "initials": "AK"},
        {"name": "Devna", "role": "4th Year Representative", "initials": "D"},
        {"name": "Lubaba", "role": "3rd Year Representative", "initials": "L"},
        {"name": "Aswin", "role": "2nd Year Representative", "initials": "A"},
        {"name": "Amnith", "role": "Operations", "initials": "A"},
        {"name": "Deeya DA", "role": "Operations", "initials": "D"},
        {"name": "Dev Anand A L", "role": "Operations", "initials": "DA"},
        {"name": "Krishnapriya V", "role": "Operations", "initials": "K"},
        {"name": "Muhammed Afham C", "role": "Design & Media", "initials": "MA"},
        {"name": "Sajna Stanly", "role": "Design & Media", "initials": "SS"},
        {"name": "Mohammed Sinan", "role": "Design & Media", "initials": "MS"}
    ],
    "about": "Defence Focus Club (DFC), TKMCE, brings students together to explore defence careers, learn from experts and build leadership through awareness, teamwork and purposeful activities.",
    "vision": "To build an informed, confident and service-minded student community that recognises the value of national security, discipline and leadership.",
    "mission": "To connect students with defence knowledge and opportunities through guidance, awareness programmes, skill development and meaningful collaboration."
}

def load_data():
    if DATA_FILE.exists():
        try:
            saved = json.loads(DATA_FILE.read_text(encoding="utf-8"))
            return {**DEFAULT, **saved}
        except Exception:
            pass
    return DEFAULT.copy()

def save_data(data):
    DATA_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

st.set_page_config(page_title="Defence Focus Club | TKMCE", page_icon="DFC LOGO.png", layout="wide", initial_sidebar_state="expanded")
data = load_data()

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;500;600;700;800&display=swap');
:root{--navy:#102b4d;--blue:#24558a;--pale:#eaf1f9;--ink:#172b43;--muted:#64758a}
html,body,[class*="css"]{font-family:'Source Sans 3',sans-serif}
.stApp{background:#f4f7fb;color:var(--ink)}
[data-testid="stHeader"]{background:rgba(244,247,251,.92)}
[data-testid="stSidebar"]{background:#102b4d}
[data-testid="stSidebar"] *{color:#f4f7fb}
.block-container{max-width:1240px;padding-top:1.7rem;padding-bottom:3rem}
.hero{background:linear-gradient(115deg,#102b4d 0%,#173e68 70%,#24558a 100%);border-radius:18px;padding:3.4rem 3.2rem;color:white;position:relative;overflow:hidden;margin:1rem 0 2rem}
.hero:after{content:'DFC';position:absolute;right:2rem;bottom:-3.2rem;font-size:12rem;font-weight:800;color:#ffffff0b;letter-spacing:-.08em}
.eyebrow{color:#b9d5f2;text-transform:uppercase;letter-spacing:.2em;font-size:.75rem;font-weight:800}
.hero h1{font-size:clamp(2.5rem,6vw,4.8rem);line-height:1.02;color:white;margin:.8rem 0 1rem;font-weight:800}
.hero p{font-size:1.15rem;color:#d8e5f3;max-width:680px;line-height:1.65}
.section-kicker{color:#24558a;font-weight:800;letter-spacing:.16em;text-transform:uppercase;font-size:.72rem}
.section-title{color:#102b4d;font-size:2.1rem;font-weight:800;margin:.25rem 0 .5rem}
.card{background:white;border:1px solid #dce5ef;border-radius:14px;padding:1.25rem 1.35rem;height:100%;box-shadow:0 4px 18px #102b4d08}
.card h3{color:#102b4d;font-size:1.25rem;margin:.2rem 0 .55rem}
.card p{color:#64758a;line-height:1.6;margin:0}
.pill{display:inline-block;background:#eaf1f9;color:#24558a;padding:.25rem .65rem;border-radius:99px;font-size:.72rem;font-weight:700}
.footer{border-top:1px solid #dce5ef;margin-top:3rem;padding-top:1.2rem;color:#64758a;font-size:.85rem}
div.stButton>button{border-radius:9px;font-weight:700;border:1px solid #24558a}
[data-testid="stMetric"]{background:white;border:1px solid #dce5ef;padding:1rem;border-radius:12px}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    if LOGO_PATH.is_file():
        st.image(str(LOGO_PATH), width=120)
    st.markdown("## DEFENCE FOCUS CLUB")
    st.caption("TKM College of Engineering")
    page = st.radio("NAVIGATION", ["Home", "About", "Vision & Mission", "Activities", "Events", "Services", "Executive Committee", "Noticeboard", "Admin"], label_visibility="visible")
    st.divider()
    st.caption("A student initiative at TKMCE")

def heading(kicker, title, intro=None):
    st.markdown(f'<div class="section-kicker">{kicker}</div><div class="section-title">{title}</div>', unsafe_allow_html=True)
    if intro:
        st.write(intro)

def cards(items, tag=None):
    if not items:
        st.info("Nothing published here yet.")
        return
    cols = st.columns(min(3, len(items)))
    for i, item in enumerate(items):
        with cols[i % len(cols)]:
            st.markdown(f'<div class="card"><span class="pill">{tag or item.get("category","DFC")}</span><h3>{item.get("title", item.get("name",""))}</h3><p>{item.get("description", item.get("body", item.get("role","")))}</p></div>', unsafe_allow_html=True)

if page == "Home":
    if LOGO_PATH.is_file():
        logo_col, hero_col = st.columns([1, 4], vertical_alignment="center")
        with logo_col:
            st.image(str(LOGO_PATH), width=150)
        with hero_col:
            st.markdown("""<div class="hero"><div class="eyebrow">TKM College of Engineering · Student Initiative</div><h1>DEFENCE<br>FOCUS CLUB</h1><p>Awareness. Technology. Innovation. Service.<br>A student platform to explore India's defence ecosystem and the engineering shaping its future.</p></div>""", unsafe_allow_html=True)
    else:
        st.warning("DFC logo file is missing. Please ensure 'DFC LOGO.png' remains in the repository root.")
        st.markdown("""<div class="hero"><div class="eyebrow">TKM College of Engineering · Student Initiative</div><h1>DEFENCE<br>FOCUS CLUB</h1><p>Awareness. Technology. Innovation. Service.<br>A student platform to explore India's defence ecosystem and the engineering shaping its future.</p></div>""", unsafe_allow_html=True)
    c1,c2,c3 = st.columns(3)
    c1.metric("Focus areas", len(data["activities"]))
    c2.metric("Upcoming events", len([e for e in data["events"] if e.get("date")]))
    c3.metric("Club updates", len(data["announcements"]))
    heading("WHO WE ARE", "A community built around curiosity and purpose", data["about"])
    cards(data["activities"])
    st.markdown("<br>", unsafe_allow_html=True)
    heading("LATEST", "Club announcements")
    for n in data["announcements"][:3]:
        with st.container(border=True):
            st.caption(f'{n.get("tag","UPDATE")} · {n.get("date","")}')
            st.subheader(n["title"])
            st.write(n["body"])
    st.markdown('<div class="footer">DEFENCE FOCUS CLUB · TKMCE</div>', unsafe_allow_html=True)

elif page == "About":
    heading("THE CLUB", "About Defence Focus Club")
    st.write(data["about"])
    st.info("DFC brings together awareness, technical curiosity and student collaboration.")
    heading("WHAT WE STAND FOR", "Learn. Explore. Contribute.")
    cards(data["activities"])

elif page == "Vision & Mission":
    heading("OUR DIRECTION", "Vision & Mission")
    a,b = st.columns(2)
    with a:
        st.markdown('<div class="card"><span class="pill">01 · VISION</span><h3>Our vision</h3></div>', unsafe_allow_html=True)
        st.write(data["vision"])
    with b:
        st.markdown('<div class="card"><span class="pill">02 · MISSION</span><h3>Our mission</h3></div>', unsafe_allow_html=True)
        st.write(data["mission"])

elif page == "Activities":
    heading("WHAT WE DO", "Activities", "Explore the club's focus areas and student initiatives.")
    cards(data["activities"])

elif page == "Events":
    heading("CALENDAR", "Events & programmes", "Keep track of club sessions, workshops and activities.")
    if data["events"]:
        for e in sorted(data["events"], key=lambda x: x.get("date") or "9999"):
            with st.container(border=True):
                left,right = st.columns([4,1])
                with left:
                    st.caption(f'{e.get("category","EVENT").upper()} · {e.get("venue","TKMCE")}')
                    st.subheader(e["title"])
                    st.write(e.get("description",""))
                with right:
                    st.metric("DATE", e.get("date") or "To be announced")
    else:
        st.info("No events have been published yet.")

elif page == "Services":
    heading("THE INDIAN ARMED FORCES", "Three services. One purpose.", "Explore the Army, Navy and Air Force through selected public imagery.")
    for i in range(0, len(data["services"]), 3):
        cols = st.columns(3)
        for col, item in zip(cols, data["services"][i:i+3]):
            with col:
                if item.get("image"):
                    st.image(item["image"], use_container_width=True)
                st.markdown(f'<div class="card"><span class="pill">0{i+1} / SERVICE</span><h3>{item["title"]}</h3><p>{item["description"]}</p></div>', unsafe_allow_html=True)
    st.markdown("### Strength through self-reliance")
    st.write("Learn about India's defence ecosystem, public institutions and the role of innovation in national capability.")
    st.link_button("Explore Defence Track AI", "https://defencetrackai.vercel.app", use_container_width=False)

elif page == "Executive Committee":
    heading("THE PEOPLE", "Faculty & Executive Committee")
    cols = st.columns(min(3, max(1,len(data["team"]))))
    for i,m in enumerate(data["team"]):
        with cols[i % len(cols)]:
            st.markdown(f'<div class="card" style="text-align:center"><div style="width:72px;height:72px;border-radius:50%;background:#102b4d;color:#b9d5f2;display:grid;place-items:center;margin:0 auto 1rem;font-size:1.5rem;font-weight:800">{m.get("initials","DFC")}</div><span class="pill">{m.get("role","")}</span><h3>{m.get("name","")}</h3></div>', unsafe_allow_html=True)

elif page == "Noticeboard":
    heading("STAY INFORMED", "Noticeboard", "Updates and announcements from Defence Focus Club.")
    for n in data["announcements"]:
        with st.container(border=True):
            st.caption(f'{n.get("tag","UPDATE")} · {n.get("date","")}')
            st.subheader(n["title"])
            st.write(n["body"])
    if not data["announcements"]:
        st.info("No announcements yet.")

elif page == "Admin":
    heading("CONTENT MANAGEMENT", "DFC Admin")
    if not st.session_state.get("admin_ok", False):
        password = st.text_input("Admin password", type="password")
        if st.button("Unlock admin panel", type="primary"):
            secret = st.secrets.get("DFC_ADMIN_PASSWORD", os.getenv("DFC_ADMIN_PASSWORD", ""))
            if secret and password == secret:
                st.session_state.admin_ok = True
                st.rerun()
            elif not secret:
                st.error("Admin password is not configured. Set DFC_ADMIN_PASSWORD in Streamlit secrets or environment variables.")
            else:
                st.error("Incorrect password.")
        st.caption("For security, configure DFC_ADMIN_PASSWORD before using the admin panel.")
    else:
        if st.button("Sign out of admin"):
            st.session_state.admin_ok = False
            st.rerun()
        tab1,tab2,tab3,tab4,tab5 = st.tabs(["Announcements","Events","Activities","Services","Team & pages"])
        with tab1:
            with st.form("add_announcement"):
                title = st.text_input("Announcement title")
                body = st.text_area("Announcement")
                tag = st.text_input("Label", "Club update")
                submitted = st.form_submit_button("Publish announcement")
                if submitted:
                    if title.strip() and body.strip():
                        data["announcements"].insert(0,{"title":title.strip(),"body":body.strip(),"tag":tag.strip(),"date":date.today().isoformat()})
                        save_data(data); st.success("Announcement published."); st.rerun()
                    else: st.error("Enter both a title and announcement.")
            for i,n in enumerate(data["announcements"]):
                with st.expander(n["title"]):
                    st.write(n["body"])
                    if st.button("Delete announcement",key=f"del_n_{i}"):
                        data["announcements"].pop(i); save_data(data); st.rerun()
        with tab2:
            with st.form("add_event"):
                title=st.text_input("Event title")
                category=st.selectbox("Category",["Talk","Workshop","Competition","Visit","Other"])
                event_date=st.date_input("Event date", value=date.today())
                venue=st.text_input("Venue","TKMCE")
                desc=st.text_area("Description")
                if st.form_submit_button("Add event"):
                    if title.strip():
                        data["events"].append({"title":title.strip(),"category":category,"date":event_date.isoformat(),"venue":venue.strip(),"description":desc.strip()})
                        save_data(data); st.success("Event added."); st.rerun()
                    else: st.error("Enter an event title.")
            for i,e in enumerate(data["events"]):
                with st.expander(e["title"]):
                    st.write(f'{e.get("date","")} · {e.get("venue","")}')
                    if st.button("Delete event",key=f"del_e_{i}"):
                        data["events"].pop(i); save_data(data); st.rerun()
        for tab, key, label in [(tab3,"activities","activity"),(tab4,"services","service")]:
            with tab:
                with st.form(f"add_{label}"):
                    title=st.text_input(f"{label.title()} title")
                    desc=st.text_area("Description")
                    if st.form_submit_button(f"Add {label}"):
                        if title.strip():
                            data[key].append({"title":title.strip(),"description":desc.strip()})
                            save_data(data); st.rerun()
                        else: st.error("Enter a title.")
                for i,item in enumerate(data[key]):
                    with st.expander(item["title"]):
                        st.write(item["description"])
                        if st.button(f"Delete {label}",key=f"del_{label}_{i}"):
                            data[key].pop(i); save_data(data); st.rerun()
        with tab5:
            with st.form("edit_pages"):
                about=st.text_area("About",data["about"],height=140)
                vision=st.text_area("Vision",data["vision"],height=100)
                mission=st.text_area("Mission",data["mission"],height=100)
                if st.form_submit_button("Save page content"):
                    data.update({"about":about,"vision":vision,"mission":mission})
                    save_data(data); st.success("Page content saved."); st.rerun()
            st.subheader("Add team member")
            with st.form("add_member"):
                name=st.text_input("Name")
                role=st.text_input("Role")
                initials=st.text_input("Initials")
                if st.form_submit_button("Add member"):
                    if name.strip() and role.strip():
                        data["team"].append({"name":name.strip(),"role":role.strip(),"initials":(initials or name[:2]).upper()})
                        save_data(data); st.rerun()
                    else: st.error("Name and role are required.")
            for i,m in enumerate(data["team"]):
                st.write(f'**{m["name"]}** — {m["role"]}')
                if st.button("Remove member",key=f"del_m_{i}"):
                    data["team"].pop(i); save_data(data); st.rerun()
            st.divider()
            st.download_button("Download content backup (JSON)",json.dumps(data,ensure_ascii=False,indent=2),file_name="dfc-site-backup.json",mime="application/json")
            uploaded=st.file_uploader("Restore content backup",type=["json"])
            if uploaded and st.button("Restore uploaded backup"):
                try:
                    restored=json.loads(uploaded.getvalue())
                    if isinstance(restored,dict):
                        data.update(restored); save_data(data); st.success("Backup restored."); st.rerun()
                    else: st.error("Invalid backup format.")
                except Exception: st.error("Could not read this JSON backup.")

st.markdown('<div class="footer">© Defence Focus Club · TKM College of Engineering · Built with Streamlit</div>', unsafe_allow_html=True)
