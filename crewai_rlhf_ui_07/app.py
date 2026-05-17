"""
Below is the Streamlit code. 

About the example :

pyporject.toml : combination avoids:

protobuf conflicts
pydantic v1/v2 mismatch
tomllib issues
uvloop Windows problems
CrewAI tool import issues

Project Structure : 

crewai_rlhf/
│
├── app.py
├── crew_setup.py
├── agents.py
├── tasks.py
├── reward_model.py
├── feedback_store.py
├── .env
├── pyproject.toml
└── data/
    └── feedback.json

2. Create virtual Env : 
    
py -3.13 -m venv .venv 

.venv\Scripts\activate   

Comeout of venv : 

deactivate


    
3. PIP install :

pip install uv
pip install --upgrade pip
pip install -r requirements.txt

"""
import streamlit as st
from crew_setup import crew
from reward_model import compute_reward
from feedback_store import save_feedback

st.set_page_config(
    page_title="CrewAI RLHF Trainer",
    layout="wide"
)

st.title("CrewAI RLHF Training Platform")

query = st.text_area(
    "Enter Prompt",
    height=150
)

if st.button("Generate Response"):

    if not query.strip():
        st.warning("Please enter a prompt.")
        st.stop()

    with st.spinner("Running CrewAI Agents..."):

        try:

            result = crew.kickoff(
                inputs={
                    "query": query
                }
            )

            st.session_state["response"] = str(result)

        except Exception as e:
            st.error(f"Error: {e}")

if "response" in st.session_state:

    st.subheader("AI Response")

    st.write(st.session_state["response"])

    score = st.slider(
        "Human Feedback Score",
        min_value=1,
        max_value=10,
        value=5
    )

    if st.button("Submit RLHF Feedback"):

        reward = compute_reward(score)

        feedback_data = {
            "query": query,
            "response": st.session_state["response"],
            "score": score,
            "reward": reward
        }

        save_feedback(feedback_data)

        st.success(
            f"Feedback saved successfully. Reward={reward}"
        )