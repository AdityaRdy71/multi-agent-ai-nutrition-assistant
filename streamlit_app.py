import streamlit as st
import requests
from requests.exceptions import RequestException

st.set_page_config(page_title="Dietician AI Prototype", layout="wide")

API_BASE_URL = "http://127.0.0.1:8000"
REQUEST_TIMEOUT = 15


# -----------------------------
# HELPERS
# -----------------------------
def show_api_error(response):
    try:
        data = response.json()
        if isinstance(data, dict) and "message" in data:
            st.error(data["message"])
        else:
            st.error(response.text or "Something went wrong.")
    except Exception:
        st.error(response.text or "Something went wrong.")


def api_get(endpoint, params=None):
    return requests.get(
        f"{API_BASE_URL}{endpoint}",
        params=params,
        timeout=REQUEST_TIMEOUT,
    )


def api_post(endpoint, payload=None):
    return requests.post(
        f"{API_BASE_URL}{endpoint}",
        json=payload,
        timeout=REQUEST_TIMEOUT,
    )


def display_confidence(confidence):
    confidence = (confidence or "medium").lower()
    if confidence == "high":
        st.success(f"Confidence Level: {confidence.upper()}")
    elif confidence == "medium":
        st.warning(f"Confidence Level: {confidence.upper()}")
    else:
        st.error(f"Confidence Level: {confidence.upper()}")


# -----------------------------
# PAGE HEADER
# -----------------------------
st.title("🥗 Dietician AI Prototype")
st.caption(
    "AI nutrition assistant for personalized diet plans, progress tracking, "
    "verified nutrition guidance, and adaptive suggestions."
)
st.markdown("---")


# -----------------------------
# SIDEBAR
# -----------------------------
with st.sidebar:
    st.title("🥗 Dietician AI")
    st.markdown("### Hackathon Prototype")
    st.write(
        "Multi-agent nutrition assistant with verified knowledge and adaptive guidance."
    )
    st.markdown("---")
    st.markdown("### Workflow")
    st.write("1. Create User")
    st.write("2. Generate Plan")
    st.write("3. Log Progress")
    st.write("4. Get Adaptive Suggestion")
    st.write("5. Swap Meals")
    st.write("6. Check Verified Knowledge")
    st.markdown("---")
    st.markdown("### USP")
    st.info(
        "Grounded nutrition responses using approved knowledge, deterministic logic, and verification."
    )


# -----------------------------
# SHARED OPTIONS
# -----------------------------
goal_options = {
    "Fat Loss": "fat_loss",
    "Muscle Gain": "muscle_gain",
    "Maintenance": "maintenance",
}

diet_options = {
    "Vegetarian": "vegetarian",
    "Non Vegetarian": "non_vegetarian",
}

level_options = {
    "Low": "low",
    "Medium": "medium",
    "High": "high",
}

knowledge_topic_options = {
    "High Hunger": "high_hunger",
    "Low Energy": "low_energy",
    "Fat Loss": "fat_loss",
    "Vegetarian Protein": "vegetarian_protein",
    "Weight Plateau": "plateau_weight",
}


# -----------------------------
# TABS
# -----------------------------
tab0, tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "Dashboard",
        "User Profile",
        "Diet Plan",
        "Progress",
        "Meal Swap",
        "Knowledge",
    ]
)


# -----------------------------
# TAB 0 - DASHBOARD
# -----------------------------
with tab0:
    st.subheader("Prototype Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.success("✅ User Profile")
        st.write("Create and save a nutrition user profile.")

    with col2:
        st.success("✅ Diet Plan")
        st.write("Generate a personalized diet plan from user inputs.")

    with col3:
        st.success("✅ Progress + Adaptation")
        st.write("Log user progress and get adaptive nutrition guidance.")

    st.markdown("---")

    col4, col5 = st.columns(2)

    with col4:
        st.info("Meal Swap")
        st.write("Swap meals by type and diet preference.")

    with col5:
        st.info("Verified Knowledge")
        st.write("Fetch verified nutrition guidance from the approved knowledge base.")

    st.markdown("---")
    st.markdown("### How to Demo")
    st.write("1. Create a user profile")
    st.write("2. Generate a diet plan")
    st.write("3. Log progress")
    st.write("4. Get adaptive suggestion")
    st.write("5. Show verified knowledge guidance")


# -----------------------------
# TAB 1 - USER PROFILE
# -----------------------------
with tab1:
    st.subheader("Create User Profile")
    st.caption("Step 1: Save a new user before generating a plan.")

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Name")
        age = st.number_input("Age", min_value=1, max_value=100, step=1)
        weight = st.number_input("Weight (kg)", min_value=1.0, step=0.1)

    with col2:
        height = st.number_input("Height (cm)", min_value=1.0, step=0.1)
        goal_label = st.selectbox("Goal", list(goal_options.keys()))
        diet_label = st.selectbox("Diet Type", list(diet_options.keys()))

    if st.button("Save User", use_container_width=True):
        if not name.strip():
            st.warning("Please enter the user's name.")
        else:
            payload = {
                "name": name.strip(),
                "age": age,
                "weight": weight,
                "height": height,
                "goal": goal_options[goal_label],
                "diet_type": diet_options[diet_label],
            }

            try:
                response = api_post("/users", payload)

                if response.status_code == 200:
                    user_data = response.json()
                    st.success(f"User saved successfully! User ID: {user_data['id']}")
                    with st.expander("View saved user"):
                        st.json(user_data)
                    st.info("Next step: go to the Diet Plan tab and generate a plan.")
                else:
                    show_api_error(response)

            except RequestException as e:
                st.error(f"Could not connect to backend: {e}")


# -----------------------------
# TAB 2 - DIET PLAN
# -----------------------------
with tab2:
    st.subheader("Generate Diet Plan")
    st.caption("Step 2: Generate and save a diet plan for an existing user.")

    col1, col2 = st.columns(2)

    with col1:
        plan_user_id = st.number_input("User ID", min_value=1, step=1, key="plan_user_id")
        plan_weight = st.number_input("Weight (kg)", min_value=1.0, step=0.1, key="plan_weight")
        plan_height = st.number_input("Height (cm)", min_value=1.0, step=0.1, key="plan_height")
        plan_age = st.number_input("Age", min_value=1, max_value=100, step=1, key="plan_age")

    with col2:
        plan_goal_label = st.selectbox("Goal", list(goal_options.keys()), key="plan_goal")
        plan_diet_label = st.selectbox("Diet Type", list(diet_options.keys()), key="plan_diet")
        st.info("This will calculate calories, generate a meal plan, and save it.")

    if st.button("Generate Plan", use_container_width=True):
        try:
            response = api_get(
                "/auto-generate-plan",
                params={
                    "user_id": plan_user_id,
                    "weight": plan_weight,
                    "height": plan_height,
                    "age": plan_age,
                    "goal": goal_options[plan_goal_label],
                    "diet_type": diet_options[plan_diet_label],
                },
            )

            if response.status_code == 200:
                plan_data = response.json()
                st.success("Diet plan generated successfully!")

                st.metric("Recommended Calories", f"{plan_data.get('calories', 'N/A')}")

                meal_plan = plan_data.get("meal_plan", {})

                st.markdown("### Meal Plan")
                c1, c2 = st.columns(2)

                with c1:
                    st.success(f"Breakfast: {meal_plan.get('breakfast', 'N/A')}")
                    st.success(f"Lunch: {meal_plan.get('lunch', 'N/A')}")

                with c2:
                    st.success(f"Dinner: {meal_plan.get('dinner', 'N/A')}")
                    st.success(f"Snacks: {meal_plan.get('snacks', 'N/A')}")

                with st.expander("View full plan response"):
                    st.json(plan_data)

                st.info("Next step: go to the Progress tab and log user progress.")
            else:
                show_api_error(response)

        except RequestException as e:
            st.error(f"Could not connect to backend: {e}")


# -----------------------------
# TAB 3 - PROGRESS
# -----------------------------
with tab3:
    st.subheader("Log Progress & Get Adaptive Suggestion")
    st.caption("Step 3: Save progress and get verified adaptive guidance.")

    col1, col2 = st.columns(2)

    with col1:
        progress_user_id = st.number_input(
            "User ID",
            min_value=1,
            step=1,
            key="progress_user_id",
        )
        current_weight = st.number_input(
            "Current Weight (kg)",
            min_value=1.0,
            step=0.1,
            key="current_weight",
        )

    with col2:
        hunger_label = st.selectbox(
            "Hunger Level",
            list(level_options.keys()),
            key="hunger_level",
        )
        energy_label = st.selectbox(
            "Energy Level",
            list(level_options.keys()),
            key="energy_level",
        )
        adherence_score = st.slider(
            "Adherence Score",
            min_value=1,
            max_value=10,
            value=7,
        )

    col_btn1, col_btn2 = st.columns(2)

    with col_btn1:
        if st.button("Log Progress", use_container_width=True):
            payload = {
                "user_id": progress_user_id,
                "weight": current_weight,
                "hunger_level": level_options[hunger_label],
                "energy_level": level_options[energy_label],
                "adherence_score": adherence_score,
            }

            try:
                response = api_post("/progress", payload)

                if response.status_code == 200:
                    progress_data = response.json()
                    st.success("Progress logged successfully!")

                    with st.expander("View saved progress"):
                        st.json(progress_data)
                else:
                    show_api_error(response)

            except RequestException as e:
                st.error(f"Could not connect to backend: {e}")

    with col_btn2:
        if st.button("Get Adaptive Suggestion", use_container_width=True):
            try:
                response = api_get(
                    "/adaptive-suggestion",
                    params={"user_id": progress_user_id},
                )

                if response.status_code == 200:
                    suggestion_data = response.json()

                    if suggestion_data.get("status") == "error":
                        st.error(suggestion_data.get("message", "Unknown error"))

                    elif suggestion_data.get("message") == "No progress data found.":
                        st.warning("No progress data found for this user. Log progress first.")

                    else:
                        st.success("Adaptive suggestion fetched successfully!")

                        latest = suggestion_data.get("latest_progress", {})

                        st.markdown("### Latest Progress")
                        colp1, colp2 = st.columns(2)

                        with colp1:
                            st.metric("Weight", latest.get("weight", "N/A"))
                            st.metric("Hunger Level", latest.get("hunger_level", "N/A"))

                        with colp2:
                            st.metric("Energy Level", latest.get("energy_level", "N/A"))
                            st.metric("Adherence Score", latest.get("adherence_score", "N/A"))

                        st.markdown("### Reasoning Topic")
                        st.info(suggestion_data.get("topic_used", "N/A"))

                        st.markdown("### Adaptive Nutrition Guidance")
                        st.success(suggestion_data.get("adaptive_suggestion", "No suggestion available."))

                        display_confidence(suggestion_data.get("confidence_level", "medium"))

                        if suggestion_data.get("safety_note"):
                            st.markdown("### Safety Note")
                            st.warning(suggestion_data["safety_note"])

                        with st.expander("View full response"):
                            st.json(suggestion_data)

                else:
                    show_api_error(response)

            except RequestException as e:
                st.error(f"Could not connect to backend: {e}")


# -----------------------------
# TAB 4 - MEAL SWAP
# -----------------------------
with tab4:
    st.subheader("Swap a Meal")
    st.caption("Swap a meal based on meal type and diet preference.")

    col1, col2 = st.columns(2)

    with col1:
        meal_type = st.selectbox("Meal Type", ["breakfast", "lunch", "dinner", "snacks"])

    with col2:
        swap_diet_label = st.selectbox(
            "Diet Type",
            list(diet_options.keys()),
            key="swap_diet_type",
        )

    if st.button("Swap Meal", use_container_width=True):
        try:
            response = api_get(
                "/swap-meal",
                params={
                    "meal_type": meal_type,
                    "diet_type": diet_options[swap_diet_label],
                },
            )

            if response.status_code == 200:
                swap_data = response.json()
                st.success("Meal swapped successfully!")
                st.write(f"**Meal Type:** {swap_data.get('meal_type', meal_type).title()}")
                st.write(f"**Diet Type:** {swap_diet_label}")
                st.info(f"New Meal: {swap_data.get('new_meal', 'N/A')}")

                with st.expander("View full response"):
                    st.json(swap_data)
            else:
                show_api_error(response)

        except RequestException as e:
            st.error(f"Could not connect to backend: {e}")


# -----------------------------
# TAB 5 - KNOWLEDGE
# -----------------------------
with tab5:
    st.subheader("Verified Nutrition Knowledge")
    st.caption("Fetch approved, verified nutrition guidance from the knowledge engine.")

    topic_label = st.selectbox("Choose a topic", list(knowledge_topic_options.keys()))
    topic_key = knowledge_topic_options[topic_label]

    if st.button("Get Verified Guidance", use_container_width=True):
        try:
            response = api_get(
                "/verified-knowledge-response",
                params={"topic_key": topic_key},
            )

            if response.status_code == 200:
                data = response.json()

                if data.get("status") == "error":
                    st.error(data.get("message", "Unknown error"))
                else:
                    verified = data.get("verified_data", {})

                    st.success("Verified response generated successfully!")

                    st.markdown(f"## {verified.get('title', 'Verified Guidance')}")

                    st.markdown("### Expert Summary")
                    st.info(verified.get("summary", "No summary available."))

                    display_confidence(verified.get("confidence_level", "medium"))

                    st.markdown("### Verified Facts")
                    for fact in verified.get("facts", []):
                        st.write(f"• {fact}")

                    st.markdown("### Approved Actions")
                    for action in verified.get("approved_actions", []):
                        st.write(f"• {action}")

                    st.markdown("### Approved Foods")
                    approved_foods = verified.get("approved_foods", [])
                    st.write(", ".join(approved_foods) if approved_foods else "No foods listed.")

                    st.markdown("### Safety Note")
                    st.warning(verified.get("caution", "No caution provided."))

                    evidence = verified.get("evidence", [])
                    if evidence:
                        st.markdown("### Evidence Base")
                        for ev in evidence:
                            st.write(f"• {ev}")

                    with st.expander("View raw response"):
                        st.json(data)

            else:
                show_api_error(response)

        except RequestException as e:
            st.error(f"Could not connect to backend: {e}")
            