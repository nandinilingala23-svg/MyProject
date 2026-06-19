import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
import base64


# -----------------------
# Chat History Initialize
# -----------------------

if "student_chat" not in st.session_state:
    st.session_state.student_chat = []

if "admin_chat" not in st.session_state:
    st.session_state.admin_chat = []

if "page" not in st.session_state:
    st.session_state.page = "home"

if "student_id" not in st.session_state:
    st.session_state.student_id = None

st.set_page_config(page_title="Student Dropout Prediction System", layout="wide")

# -------- IMAGE LOADER --------
def load_img(file):
    with open(file,"rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

logo = load_img("logo.png")
banner = load_img("students.png")

# -------- SESSION --------
if "page" not in st.session_state:
    st.session_state.page="home"

if "student_chat" not in st.session_state:
    st.session_state.student_chat=[]

if "admin_chat" not in st.session_state:
    st.session_state.admin_chat=[]

# -------- CSS --------
# -------- CSS --------
st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(135deg,#000080,#001f4d);
    color: white;
    font-family: 'Segoe UI', sans-serif;
}

/* Main Title */
.main-title{
    font-size:60px;
    font-weight:900;
    color:white;
}

/* Subtitle */
.subtitle{
    font-size:22px;
    color:#d6e6ff;
}

/* Glass Effect Card */
.glass{
    background: rgba(255,255,255,0.08);
    padding: 25px;
    border-radius: 20px;
    backdrop-filter: blur(8px);
}

/* Feature Cards */
.card{
    background: rgba(255,255,255,0.12);
    padding: 25px;
    border-radius: 18px;
    text-align:center;
    transition:0.3s;
    color:white;
    font-size:18px;
    font-weight:600;
}

/* Card Hover Animation */
.card:hover{
    transform: scale(1.07);
    background: rgba(255,255,255,0.25);
    box-shadow: 0px 0px 20px #4da6ff;
}

/* Chatbot User Message */
.chat-user {
    background-color: #1c6e3c;
    color: white;
    padding: 8px 15px;
    border-radius: 15px;
    margin:5px 0;
}

/* Chatbot Bot Message */
.chat-ai {
    background-color: #0a4b1d;
    color: #00ff99;
    padding: 8px 15px;
    border-radius: 15px;
    margin:5px 0;
}

/* Buttons */
.stButton>button {
    background-color:#004aad;
    color:white;
    border-radius:10px;
    font-size:16px;
    padding:8px 20px;
}

.stButton>button:hover{
    background-color:#0066ff;
}

/* Input Fields */
input, textarea {
    border-radius:8px !important;
}

</style>
""", unsafe_allow_html=True)
# -------- DATA --------
data = pd.read_csv("studentdata.csv")

# -------- RISK CALCULATION --------
def risk(row):
    if row["Backlogs"] >=4 or row["Attendance"] <60:
        return "High Risk"
    elif row["Backlogs"] >=2:
        return "Medium Risk"
    else:
        return "Low Risk"

data["Risk"]=data.apply(risk,axis=1)

# -------- ML MODEL --------
X=data[["Attendance","Backlogs","CGPA"]]
y=data["Risk"]

model=RandomForestClassifier()
model.fit(X,y)

# =====================================================
# LANDING PAGE
# =====================================================
# ===============================
# LANDING PAGE
# ===============================
# LOGO DISPLAY
st.image("logo.png", width=120)

if st.session_state.page == "home":

    st.markdown("""
    <style>
    .main-title{
        font-size:60px;
        font-weight:900;
        color:white;
    }

    .subtitle{
        font-size:22px;
        color:#d6e6ff;
    }

    .card{
        background:rgba(255,255,255,0.15);
        padding:25px;
        border-radius:20px;
        text-align:center;
        transition:0.3s;
    }

    .card:hover{
        transform:scale(1.05);
        background:rgba(255,255,255,0.25);
    }
    </style>
    """, unsafe_allow_html=True)

    # TITLE
    st.markdown(
        '<div class="main-title">🎓 Student Dropout Prediction System</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">AI Powered Student Risk Prediction and Academic Analytics Dashboard</div>',
        unsafe_allow_html=True
    )

    st.write("")

    # BANNER SECTION
    col1, col2 = st.columns([1,1])

    with col1:

        st.write("""
This intelligent system helps colleges identify **students at risk of dropping out** using
AI and machine learning.

The platform provides:

• Student Performance Analytics  
• Risk Prediction Indicators  
• Academic Recommendation Engine  
• Interactive Dashboards for Students and Admin  

Designed to help institutions improve **student success and retention**.
""")

        if st.button("🚀 Enter System"):
            st.session_state.page = "login"

    with col2:

        st.image(
        "https://images.unsplash.com/photo-1523240795612-9a054b0db644",
        use_column_width=True
        )

    st.write("")
    st.write("")

    # FEATURE CARDS
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
        '<div class="card">📊 Academic Performance Analytics</div>',
        unsafe_allow_html=True
        )

    with col2:
        st.markdown(
        '<div class="card">🤖 AI Dropout Risk Prediction</div>',
        unsafe_allow_html=True
        )

    with col3:
        st.markdown(
        '<div class="card">📈 Smart Data Visualization</div>',
        unsafe_allow_html=True
        )
elif st.session_state.page == "login":
    st.title("🔐 Login Portal")

    role = st.selectbox("Select Login Type", ["Student", "Admin"])
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if role == "Admin":
            if username == "admin" and password == "admin123":
                st.session_state.admin_logged_in = True
                st.session_state.page = "admin"
                st.rerun()
            else:
                st.error("Invalid Admin Login")

        elif role == "Student":
            student = data[data["ID"] == username]
            if not student.empty:
                st.session_state.student_id = username
                st.session_state.page = "student"
                st.rerun()
            else:
                st.error("Student ID not found")

# =====================================================
# STUDENT DASHBOARD
# =====================================================

# =====================================================
# STUDENT DASHBOARD
# =====================================================

# =====================================================
# STUDENT DASHBOARD
# =====================================================

elif st.session_state.page=="student":

    st.markdown("""
    <style>
    .stApp{
        background: linear-gradient(135deg,#022c22,#065f46);
        color:white;
    }

    .metric-card{
        background:#064e3b;
        padding:20px;
        border-radius:15px;
        text-align:center;
        font-size:20px;
        font-weight:bold;
        color:#d1fae5;
    }

    .chat-user{
        background:#047857;
        padding:8px;
        border-radius:10px;
        margin:5px;
        color:white;
    }

    .chat-ai{
        background:#065f46;
        padding:8px;
        border-radius:10px;
        margin:5px;
        color:#bbf7d0;
    }
    </style>
    """,unsafe_allow_html=True)

    student=data[data["ID"]==st.session_state.student_id]

    if student.empty:
        st.error("Student not found")

    else:

        student=student.iloc[0]

        st.title(f"🎓 Welcome {student['Name']}")

        # -----------------------
        # Student Metrics
        # -----------------------

        col1,col2,col3 = st.columns(3)

        with col1:
            st.markdown(f'<div class="metric-card">Attendance<br>{student["Attendance"]}%</div>',unsafe_allow_html=True)

        with col2:
            st.markdown(f'<div class="metric-card">Backlogs<br>{student["Backlogs"]}</div>',unsafe_allow_html=True)

        with col3:
            st.markdown(f'<div class="metric-card">CGPA<br>{student["CGPA"]}</div>',unsafe_allow_html=True)

        # -----------------------
        # Risk Prediction
        # -----------------------

        pred = model.predict([[student["Attendance"], student["Backlogs"], student["CGPA"]]])[0]

        st.subheader("🚨 Risk Indicator")

        if pred == "High Risk":
            st.error("🔴 High Risk")
        elif pred == "Medium Risk":
            st.warning("🟡 Medium Risk")
        else:
            st.success("🟢 Low Risk")

        # -----------------------
        # AI Dropout Probability
        # -----------------------

        st.subheader("🧠 Dropout Probability")

        prob = model.predict_proba([[student["Attendance"], student["Backlogs"], student["CGPA"]]])
        risk_percent = round(max(prob[0]) * 100, 2)

        st.info(f"Predicted Dropout Risk Probability: {risk_percent}%")

        # -----------------------
        # AI Risk Meter Gauge
        # -----------------------

        st.subheader("📊 AI Risk Meter")

        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=risk_percent,
            title={'text': "Dropout Risk %"},
            gauge={
                'axis': {'range': [0, 100]},
                'bar': {'color': "darkgreen"},
                'steps': [
                    {'range': [0, 30], 'color': "green"},
                    {'range': [30, 60], 'color': "yellow"},
                    {'range': [60, 100], 'color': "red"}
                ]
            }
        ))

        st.plotly_chart(fig, use_container_width=True)

        # -----------------------
        # AI Recommendations
        # -----------------------

        st.subheader("💡 AI Recommendations")

        if student["Attendance"] < 75:
            st.warning("Increase attendance to improve academic performance.")

        if student["Backlogs"] >= 2:
            st.warning("Focus on clearing backlog subjects.")

        if student["CGPA"] >= 9:
            st.success("🏆 Excellent performance! Keep it up.")

        # -----------------------
        # Student Chatbot
        # -----------------------

        # -----------------------
# Student Chatbot
# -----------------------

# -----------------------
# Student Chatbot
# -----------------------

# -----------------------
# Student AI Chatbot (NLP)
# -----------------------

# -----------------------
# Student AI Chatbot (NLP v2)
# -----------------------

# -----------------------
# STUDENT CHATBOT
# -----------------------

# -----------------------
# STUDENT AI CHATBOT
# -----------------------

st.subheader("🤖 Student AI Assistant")

question = st.chat_input("Ask about CGPA, stress, scholarships, internships, career, dropout risk or life goals")

if question:

    text = question.lower()
    student = data[data["ID"] == st.session_state.student_id].iloc[0]

    if "cgpa" in text:
        reply = f"Your current CGPA is {student['CGPA']}. Try maintaining regular study habits to improve it."

    elif "stress" in text:
        reply = "If you feel academic stress, take breaks, exercise and talk with mentors or friends."

    elif "financial" in text or "money" in text or "fees" in text:
        reply = "If you face financial stress, you may apply for scholarships or talk with college administration."

    elif "scholarship" in text:
        reply = "You can apply for government scholarships, university scholarships or merit-based scholarships."

    elif "dropout" in text or "risk" in text:
        reply = f"Your current academic risk level is **{student['Risk']}** based on attendance, backlogs and CGPA."

    elif "internship" in text:
        reply = "Search internships on LinkedIn, Internshala, and company websites."

    elif "career" in text:
        reply = "Improve technical skills, build projects, participate in internships and prepare for placements."

    elif "life goal" in text or "goal" in text:
        reply = "Set clear goals, maintain discipline and continuously upgrade your knowledge."

    elif "life path" in text:
        reply = "Choose a path that matches your interests, develop skills and stay consistent."

    elif "about me" in text or "my details" in text:
        reply = f"""
Student Details

Name: {student['Name']}  
Attendance: {student['Attendance']}%  
Backlogs: {student['Backlogs']}  
CGPA: {student['CGPA']}  
Risk Level: {student['Risk']}
"""

    else:
        reply = "I can help with CGPA, financial stress, scholarships, dropout risk, internships, career planning and life goals."

    st.session_state.student_chat.append((question, reply))


# -----------------------
# DISPLAY STUDENT CHAT
# -----------------------

for user, bot in st.session_state.student_chat:

    st.markdown(f"🧑 **You:** {user}")
    st.markdown(f"🤖 **AI:** {bot}")


# -----------------------
# STUDENT LOGOUT
# -----------------------

if st.button("🚪 Logout"):
    st.session_state.page = "home"
    st.session_state.student_id = None
    st.session_state.student_chat = []
    st.rerun()



# =====================================================
# ADMIN DASHBOARD
# =====================================================

elif st.session_state.page == "admin":

    st.title("👨‍💼 Advanced Admin Dashboard")

    # -----------------------
    # KPIs with Glowing Style
    # -----------------------
    col1,col2,col3,col4 = st.columns(4)

    total_students = len(data)
    high = len(data[data["Risk"]=="High Risk"])
    medium = len(data[data["Risk"]=="Medium Risk"])
    low = len(data[data["Risk"]=="Low Risk"])
    avg_cgpa = round(data["CGPA"].mean(),2)
    low_att = len(data[data["Attendance"]<75])

    with col1:
        st.markdown(f'<div style="background-color:#1f7a1f; padding:20px; border-radius:15px; color:white; font-weight:bold; text-align:center;">Total Students<br>{total_students}</div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div style="background-color:#ff4d4d; padding:20px; border-radius:15px; color:white; font-weight:bold; text-align:center;">High Risk<br>{high}</div>', unsafe_allow_html=True)
    with col3:
        st.markdown(f'<div style="background-color:#ffd633; padding:20px; border-radius:15px; color:black; font-weight:bold; text-align:center;">Medium Risk<br>{medium}</div>', unsafe_allow_html=True)
    with col4:
        st.markdown(f'<div style="background-color:#33cc33; padding:20px; border-radius:15px; color:white; font-weight:bold; text-align:center;">Low Risk<br>{low}</div>', unsafe_allow_html=True)

    # -----------------------
    # Risk Meter Gauge
    # -----------------------
    st.subheader("🚨 Risk Meter (Overall)")

    risk_percent = round((high/total_students)*100,2)

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=risk_percent,
        title={'text': "High Risk Percentage"},
        gauge={
            'axis': {'range':[0,100]},
            'bar': {'color': "darkred"},
            'steps':[
                {'range':[0,30],'color':"green"},
                {'range':[30,60],'color':"yellow"},
                {'range':[60,100],'color':"red"}
            ],
            'threshold': {
                'line': {'color': "black", 'width': 4},
                'thickness': 0.75,
                'value': risk_percent
            }
        }
    ))

    st.plotly_chart(fig, use_container_width=True)

    # -----------------------
    # Top 5 Students
    # -----------------------
    st.subheader("🏆 Top 5 Students")
    top5 = data.sort_values("CGPA", ascending=False).head(5)
    top5_html = top5.style.applymap(lambda x: 'background-color: #33cc33; color:white;' if isinstance(x, (int,float)) else '', subset=["CGPA"])
    st.dataframe(top5_html, use_container_width=True)

    # -----------------------
    # Student Dataset Color-Coded
    # -----------------------
    st.subheader("📊 Student Dataset")

    def highlight_risk(row):
        colors = []
        for col in row.index:
            if col=="Risk":
                if row[col]=="High Risk":
                    colors.append("background-color: #ff4d4d; color:white; font-weight:bold;")
                elif row[col]=="Medium Risk":
                    colors.append("background-color: #ffd633; color:black; font-weight:bold;")
                else:
                    colors.append("background-color: #33cc33; color:white; font-weight:bold;")
            elif col=="Attendance":
                colors.append("background-color: #cce5ff; color:black;")
            elif col=="CGPA":
                colors.append("background-color: #b3ffb3; color:black;")
            elif col=="Backlogs":
                colors.append("background-color: #ffe0b3; color:black;")
            else:
                colors.append("")
        return colors

    st.dataframe(data.style.apply(highlight_risk, axis=1), use_container_width=True)

    # -----------------------
    # 3D Risk Analyzer
    # -----------------------
    st.subheader("📈 3D Risk Analyzer")
    fig3d = px.scatter_3d(
        data,
        x="Attendance",
        y="CGPA",
        z="Backlogs",
        color="Risk",
        color_discrete_map={
            "High Risk":"red",
            "Medium Risk":"yellow",
            "Low Risk":"green"
        },
        size_max=10
    )
    st.plotly_chart(fig3d,use_container_width=True)

    # -----------------------
    # Correlation Heatmap
    # -----------------------
    st.subheader("🔥 Correlation Heatmap")
    plt.figure(figsize=(6,4))
    sns.heatmap(data[["Attendance","Backlogs","CGPA"]].corr(), annot=True, cmap="YlGnBu")
    st.pyplot(plt)

    # -----------------------
    # Early Warning Detection
    # -----------------------
    st.subheader("⚠️ Early Warning Detection")
    early_warning = data[(data["Risk"]=="High Risk") & (data["Attendance"]<70)]
    if early_warning.empty:
        st.success("No students meet early warning criteria")
    else:
        st.warning(f"{len(early_warning)} students require immediate attention!")

    # -----------------------
    # Admin AI Chatbot
    # -----------------------
    st.subheader("🤖 Admin AI Assistant")
    admin_q = st.chat_input("Ask about attendance, risk students, CGPA, or analytics")

    if admin_q:
        text = admin_q.lower()
        if "attendance" in text:
            low_att = len(data[data["Attendance"]<75])
            reply = f"{low_att} students have attendance below 75%."
        elif "risk" in text:
            reply = f"High Risk: {high}, Medium Risk: {medium}, Low Risk: {low}"
        elif "students" in text or "total" in text:
            reply = f"There are {total_students} students in the dataset."
        elif "cgpa" in text:
            reply = f"The average CGPA is {avg_cgpa}."
        elif "topper" in text:
            topper = data.sort_values("CGPA",ascending=False).iloc[0]
            reply = f"The topper is {topper['Name']} with CGPA {topper['CGPA']}."
        else:
            reply = "You can ask about attendance, risk students, CGPA statistics or analytics."
        st.session_state.admin_chat.append((admin_q,reply))

    # -----------------------
    # Display Admin Chat
    # -----------------------
    for u,b in st.session_state.admin_chat:
        st.markdown(f"👨 **Admin:** {u}")
        st.markdown(f"🤖 **AI:** {b}")

    # -----------------------
    # Admin Logout
    # -----------------------
    if st.button("🚪 Admin Logout"):
        st.session_state.page = "home"
        st.session_state.admin_chat = []
        st.rerun()