
# ✨ Zenith AI | Executive Planner

Zenith is a premium, AI-powered daily planner built with **Streamlit** and **CrewAI**. It takes a simple brain dump of your daily tasks and uses a team of specialized AI agents (powered by Google's Gemini) to analyze, prioritize, and schedule them based on your personal energy levels.

## 🚀 Features
* **Prioritization Engine:** Automatically categorizes tasks using the Eisenhower Matrix (Urgent vs. Important).
* **Energy-Matched Scheduling:** Maps high-cognitive tasks to your peak energy hours.
* **Executive Coaching:** Provides psychological tips and strategies to help you execute your custom schedule.
* **Premium UI:** A modern, sleek, SaaS-like interface.
* **Export:** Download your finalized schedule directly as a text file.

## 🛠️ Installation & Setup

**1. Clone the repository**
```bash
git clone [https://github.com/yourusername/zenith-ai-planner.git](https://github.com/yourusername/zenith-ai-planner.git)
cd zenith-ai-planner
```

**2. Create a virtual environment (Recommended)**
```bash
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Set up your API Key**
Create a new file named `.env` in the root directory of your project and add your Google Gemini API key:
```env
GEMINI_API_KEY="your_actual_api_key_here"
```

## 💻 Usage

Run the Streamlit application:
```bash
streamlit run app.py
```
*The application will automatically open in your default web browser at `http://localhost:8501`.*

## 🤖 Architecture
This app utilizes CrewAI to orchestrate three distinct agents:
1. **Executive Assistant:** Estimates duration and priorities.
2. **Chronobiology Expert:** Handles the time-blocking.
3. **Performance Psychologist:** Generates execution advice.
```

---
