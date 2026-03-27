import streamlit as st
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM
import os

# ==========================================
# 1. Setup & Environment
# ==========================================
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

st.set_page_config(
    page_title="Zenith AI | Executive Planner", 
    page_icon="✨", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. Premium Custom CSS
# ==========================================
st.markdown("""
    <style>
    /* Main Background */
    .stApp {
        background-color: #f8fafc;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Typography */
    h1, h2, h3 {
        color: #0f172a;
        font-weight: 700 !important;
        letter-spacing: -0.025em;
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #e2e8f0;
    }
    
    /* Premium Gradient Button */
    .stButton>button {
        background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%);
        color: white;
        border-radius: 12px;
        border: none;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 12px rgba(124, 58, 237, 0.2);
        width: 100%;
        height: 3.2rem;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(124, 58, 237, 0.4);
        border: none;
        color: white;
    }
    
    /* Text Area Styling */
    .stTextArea textarea {
        border-radius: 12px;
        border: 1px solid #cbd5e1;
        padding: 1rem;
        box-shadow: inset 0 2px 4px rgba(0,0,0,0.02);
        background-color: #ffffff;
        font-size: 1rem;
    }
    .stTextArea textarea:focus {
        border-color: #4F46E5;
        box-shadow: 0 0 0 2px rgba(79, 70, 229, 0.2);
    }
    
    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: transparent;
    }
    .stTabs [data-baseweb="tab"] {
        height: 45px;
        border-radius: 8px 8px 0 0;
        padding: 10px 20px;
        color: #64748b;
        font-weight: 500;
    }
    .stTabs [aria-selected="true"] {
        color: #4F46E5 !important;
        border-bottom: 2px solid #4F46E5 !important;
        background-color: #eef2ff;
    }
    
    /* Alert/Status Boxes */
    .stAlert {
        border-radius: 12px;
        border: none;
    }
    </style>
""", unsafe_allow_html=True)

if not API_KEY:
    st.error("🔑 GEMINI_API_KEY not found. Please add it to your environment variables.")
    st.stop()

# ==========================================
# 3. Sidebar Setup
# ==========================================
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/8254/8254181.png", width=60) # Placeholder premium icon
    st.title("Settings")
    
    with st.container(border=True):
        st.subheader("Profile")
        work_hours = st.text_input("⏰ Work Hours", value="09:00 AM - 05:00 PM")
        energy = st.selectbox(
            "⚡ Energy Peak", 
            options=["Morning Peak", "Afternoon Steady", "Night Owl Engine"]
        )
    
    st.divider()
    st.caption("Powered by Gemini 2.5 Flash & CrewAI")

# ==========================================
# 4. Main UI Layout
# ==========================================
st.title("✨ Zenith Executive Planner")
st.markdown("<p style='color: #64748b; font-size: 1.1rem; margin-top: -10px; margin-bottom: 30px;'>Transform your brain dump into an actionable, high-performance schedule.</p>", unsafe_allow_html=True)

# Asymmetrical columns for a modern dashboard look
col1, col2 = st.columns([4, 6], gap="large")

with col1:
    with st.container(border=True):
        st.subheader("📥 Inbox")
        task_input = st.text_area(
            "Dump your tasks here:", 
            placeholder="Review Q3 financials\nDraft email to Sarah\nGym (Upper Body)\nPick up groceries\n30 min deep reading",
            height=300,
            label_visibility="collapsed"
        )
        generate_btn = st.button("✨ Generate My Perfect Day")

# ==========================================
# 5. Agent Architecture
# ==========================================
llm = LLM(model="gemini/gemini-2.5-flash", api_key=API_KEY)

analyzer = Agent(
    role="Executive Assistant",
    goal="Prioritize tasks ruthlessly using the Eisenhower matrix and estimate durations.",
    backstory="You are a highly efficient chief of staff to a Fortune 500 CEO.",
    llm=llm
)

scheduler = Agent(
    role="Chronobiology Expert",
    goal="Slot tasks into a chronological schedule that matches the user's energy cycle.",
    backstory="You design elite performance schedules mapping cognitive load to circadian rhythms.",
    llm=llm
)

coach = Agent(
    role="Performance Psychologist",
    goal="Provide 3 concise, high-impact tips to ensure execution of the generated schedule.",
    backstory="You are a mix of David Goggins and James Clear. Direct, actionable, and focused on systems.",
    llm=llm
)

# ==========================================
# 6. Execution & UI Rendering
# ==========================================
with col2:
    if generate_btn:
        if not task_input.strip():
            st.error("⚠️ Your inbox is empty. Please enter some tasks.")
        else:
            with st.status("🧠 AI Agents Orchestrating Your Day...", expanded=True) as status:
                st.markdown("**(1/3)** 📊 Analyzing task complexity & priority...")
                t1 = Task(
                    description=f"Analyze these tasks:\n{task_input}\nOutput a clean Markdown table with: Task, Priority (High/Med/Low), and Est. Duration.",
                    expected_output="A Markdown table of prioritized tasks.",
                    agent=analyzer
                )

                st.markdown("**(2/3)** 🗓️ Mapping to circadian rhythm...")
                t2 = Task(
                    description=f"Create a schedule for {work_hours}. The user's peak is: {energy}. Tasks:\n{task_input}.\nEnsure high cognitive load tasks are placed during peak energy. Include breaks.",
                    expected_output="A beautiful chronological daily schedule in a Markdown table.",
                    agent=scheduler
                )

                st.markdown("**(3/3)** 💡 Synthesizing execution strategy...")
                t3 = Task(
                    description=f"Review the generated schedule. Give 3 bullet points of psychological advice to stick to it today.",
                    expected_output="Three bullet-point pro-tips.",
                    agent=coach
                )

                crew = Crew(agents=[analyzer, scheduler, coach], tasks=[t1, t2, t3], verbose=False)
                result = crew.kickoff()
                
                status.update(label="✨ Master Plan Ready!", state="complete", expanded=False)

            # --- Results Presentation ---
            st.subheader("🎯 Your Master Plan")
            
            # Using native containers to frame the results beautifully
            with st.container(border=True):
                tab1, tab2, tab3 = st.tabs(["🗓️ The Schedule", "📊 The Breakdown", "🧠 The Strategy"])
                
                with tab1:
                    st.markdown(result.tasks_output[1].raw)
                    
                with tab2:
                    st.markdown(result.tasks_output[0].raw)
                    
                with tab3:
                    st.info("💡 **Coach's Directive for Today**")
                    st.markdown(result.tasks_output[2].raw)

            # Elegant download action
            st.download_button(
                label="📥 Export to Text",
                data=str(result.raw),
                file_name="executive_plan.txt",
                mime="text/plain",
                use_container_width=True
            )
    else:
        # Empty state graphic/instruction when button hasn't been clicked
        with st.container(border=True):
            st.markdown("""
                <div style='text-align: center; padding: 50px 20px; color: #94a3b8;'>
                    <h2>Awaiting Your Input</h2>
                    <p>Enter your tasks on the left and let Zenith architect your perfect day.</p>
                </div>
            """, unsafe_allow_html=True)