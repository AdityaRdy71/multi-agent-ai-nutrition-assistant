import streamlit as st
import requests

st.set_page_config(page_title="Dietician AI Prototype", layout="wide")

API_BASE_URL = "http://127.0.0.1:8000"


def show_api_error(response):
    try:
        data = response.json()
        if isinstance(data, dict) and "message" in data:
            st.error(data["message"])
        else:
            st.error(response.text)
    except Exception:
        st.error(response.text)


st.title("🥗 Dietician AI Prototype")
st.caption(
    "AI nutrition assistant for personalized diet plans, progress tracking, "
    "verified nutrition guidance, and adaptive suggestions."
)
st.markdown("---")

with st.sidebar:
    st.title("🥗 Dietician AI")
    st.markdown("### Hackathon Prototype")
    st.write("Multi-agent nutrition assistant with verified knowledge and adaptive guidance.")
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
    st.info("Grounded nutrition responses using approved knowledge, deterministic logic, and verification.")

tab0, tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Dashboard",
    "User Profile",
    "Diet Plan",
    "Progress",
    "Meal Swap",
    "Knowledge"
])

# -----------------------------
# TAB 0: DASHBOARD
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
# TAB 1: USER PROFILE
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

        goal_options = {
            "Fat Loss": "fat_loss",
            "Muscle Gain": "muscle_gain",
            "Maintenance": "maintenance"
        }
        goal_label = st.selectbox("Goal", list(goal_options.keys()))
        goal = goal_options[goal_label]

        diet_options = {
            "Vegetarian": "vegetarian",
            "Non Vegetarian": "non_vegetarian"
        }
        diet_label = st.selectbox("Diet Type", list(diet_options.keys()))
        diet_type = diet_options[diet_label]

    if st.button("Save User", use_container_width=True):
        payload = {
            "name": name,
            "age": age,
            "weight": weight,
            "height": height,
            "goal": goal,
            "diet_type": diet_type
        }

        try:
            response = requests.post(f"{API_BASE_URL}/users", json=payload)

            if response.status_code == 200:
                user_data = response.json()
                st.success(f"User saved successfully! User ID: {user_data['id']}")
                with st.expander("View saved user"):
                    st.json(user_data)
                st.info("Next step: go to the Diet Plan tab and generate a plan.")
            else:
                show_api_error(response)

        except Exception as e:
            st.error(f"Could not connect to backend: {e}")

# -----------------------------
# TAB 2: DIET PLAN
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
        plan_goal_options = {
            "Fat Loss": "fat_loss",
            "Muscle Gain": "muscle_gain",
            "Maintenance": "maintenance"
        }
        plan_goal_label = st.selectbox("Goal", list(plan_goal_options.keys()), key="plan_goal")
        plan_goal = plan_goal_options[plan_goal_label]

        plan_diet_options = {
            "Vegetarian": "vegetarian",
            "Non Vegetarian": "non_vegetarian"
        }
        plan_diet_label = st.selectbox("Diet Type", list(plan_diet_options.keys()), key="plan_diet")
        plan_diet_type = plan_diet_options[plan_diet_label]

        st.info("This will calculate calories, generate a meal plan, and save it.")

    if st.button("Generate Plan", use_container_width=True):
        try:
            response = requests.get(
                f"{API_BASE_URL}/auto-generate-plan",
                params={
                    "user_id": plan_user_id,
                    "weight": plan_weight,
                    "height": plan_height,
                    "age": plan_age,
                    "goal": plan_goal,
                    "diet_type": plan_diet_type
                }
            )

            if response.status_code == 200:
                plan_data = response.json()
                st.success("Diet plan generated successfully!")

                st.metric("Recommended Calories", f"{plan_data['calories']}")

                meal_plan = plan_data["meal_plan"]

                st.markdown("### Meal Plan")
                col1, col2 = st.columns(2)

                with col1:
                    st.success(f"Breakfast: {meal_plan['breakfast']}")
                    st.success(f"Lunch: {meal_plan['lunch']}")

                with col2:
                    st.success(f"Dinner: {meal_plan['dinner']}")
                    st.success(f"Snacks: {meal_plan['snacks']}")

                with st.expander("View full plan response"):
                    st.json(plan_data)

                st.info("Next step: go to the Progress tab and log user progress.")
            else:
                show_api_error(response)

        except Exception as e:
            st.error(f"Could not connect to backend: {e}")

# -----------------------------
# TAB 3: PROGRESS
# -----------------------------
with tab3:
    st.subheader("Log Progress & Get Adaptive Suggestion")
    st.caption("Step 3: Save progress and get verified adaptive guidance.")

    col1, col2 = st.columns(2)

    with col1:
        progress_user_id = st.number_input("User ID", min_value=1, step=1, key="progress_user_id")
        current_weight = st.number_input("Current Weight (kg)", min_value=1.0, step=0.1, key="current_weight")

    with col2:
        hunger_options = {
            "Low": "low",
            "Medium": "medium",
            "High": "high"
        }
        hunger_label = st.selectbox("Hunger Level", list(hunger_options.keys()))
        hunger_level = hunger_options[hunger_label]

        energy_options = {
            "Low": "low",
            "Medium": "medium",
            "High": "high"
        }
        energy_label = st.selectbox("Energy Level", list(energy_options.keys()))
        energy_level = energy_options[energy_label]

        adherence_score = st.slider("Adherence Score", min_value=1, max_value=10, value=7)

    col_btn1, col_btn2 = st.columns(2)

    with col_btn1:
        if st.button("Log Progress", use_container_width=True):
            payload = {
                "user_id": progress_user_id,
                "weight": current_weight,
                "hunger_level": hunger_level,
                "energy_level": energy_level,
                "adherence_score": adherence_score
            }

            try:
                response = requests.post(f"{API_BASE_URL}/progress", json=payload)

                if response.status_code == 200:
                    progress_data = response.json()
                    st.success("Progress logged successfully!")
                    with st.expander("View saved progress"):
                        st.json(progress_data)
                else:
                    show_api_error(response)

            except Exception as e:
                st.error(f"Could not connect to backend: {e}")

    with col_btn2:
        if st.button("Get Adaptive Suggestion", use_container_width=True):
            try:
                response = requests.get(
                    f"{API_BASE_URL}/adaptive-suggestion",
                    params={"user_id": progress_user_id}
                )

                if response.status_code == 200:
                    suggestion_data = response.json()

                    if suggestion_data.get("status") == "error":
                        st.error(suggestion_data.get("message", "Unknown error"))
                    elif "message" in suggestion_data and suggestion_data["message"] == "No progress data found.":
                        st.warning("No progress data found for this user. Log progress first.")
                    else:
                        st.success("Adaptive suggestion fetched successfully!")

                        latest = suggestion_data["latest_progress"]

                        st.markdown("### Latest Progress")
                        colp1, colp2 = st.columns(2)
                        with colp1:
                            st.metric("Weight", latest["weight"])
                            st.metric("Hunger Level", latest["hunger_level"])
                        with colp2:
                            st.metric("Energy Level", latest["energy_level"])
                            st.metric("Adherence Score", latest["adherence_score"])

                        st.markdown("### Topic Used")
                        st.info(suggestion_data.get("topic_used", "N/A"))

                        st.markdown("### Adaptive Suggestion")
                        st.success(suggestion_data["adaptive_suggestion"])

                        with st.expander("View full response"):
                            st.json(suggestion_data)
                else:
                    show_api_error(response)

            except Exception as e:
                st.error(f"Could not connect to backend: {e}")

# -----------------------------
# TAB 4: MEAL SWAP
# -----------------------------
with tab4:
    st.subheader("Swap a Meal")
    st.caption("Swap a meal based on meal type and diet preference.")

    col1, col2 = st.columns(2)

    with col1:
        meal_type = st.selectbox("Meal Type", ["breakfast", "lunch", "dinner", "snacks"])

    with col2:
        swap_diet_options = {
            "Vegetarian": "vegetarian",
            "Non Vegetarian": "non_vegetarian"
        }
        swap_diet_label = st.selectbox("Diet Type", list(swap_diet_options.keys()), key="swap_diet_type")
        swap_diet_type = swap_diet_options[swap_diet_label]

    if st.button("Swap Meal", use_container_width=True):
        try:
            response = requests.get(
                f"{API_BASE_URL}/swap-meal",
                params={
                    "meal_type": meal_type,
                    "diet_type": swap_diet_type
                }
            )

            if response.status_code == 200:
                swap_data = response.json()
                st.success("Meal swapped successfully!")
                st.write(f"**Meal Type:** {swap_data['meal_type'].title()}")
                st.write(f"**Diet Type:** {swap_diet_label}")
                st.info(f"New Meal: {swap_data['new_meal']}")

                with st.expander("View full response"):
                    st.json(swap_data)
            else:
                show_api_error(response)

        except Exception as e:
            st.error(f"Could not connect to backend: {e}")

# -----------------------------
# TAB 5: KNOWLEDGE
# -----------------------------
with tab5:
    st.subheader("Verified Nutrition Knowledge")
    st.caption("Fetch approved, verified nutrition guidance from the knowledge engine.")

    topic_options = {
        "High Hunger": "high_hunger",
        "Low Energy": "low_energy",
        "Fat Loss": "fat_loss",
        "Vegetarian Protein": "vegetarian_protein"
    }

    topic_label = st.selectbox("Choose a topic", list(topic_options.keys()))
    topic_key = topic_options[topic_label]

    if st.button("Get Verified Guidance", use_container_width=True):
        try:
            response = requests.get(
                f"{API_BASE_URL}/verified-knowledge-response",
                params={"topic_key": topic_key}
            )

            if response.status_code == 200:
                data = response.json()

                if data.get("status") == "error":
                    st.error(data.get("message", "Unknown error"))
                else:
                    verified = data["verified_data"]
                    final_resp = data["final_verified_response"]

                    st.success("Verified response generated successfully!")
                    st.markdown(f"## {verified['title']}")

                    st.markdown("### Verified Facts")
                    for fact in verified["facts"]:
                        st.write(f"- {fact}")

                    st.markdown("### Approved Actions")
                    for action in verified["approved_actions"]:
                        st.write(f"- {action}")

                    st.markdown("### Approved Food Examples")
                    st.write(", ".join(verified["approved_foods"]))

                    st.markdown("### Caution")
                    st.warning(verified["caution"])

                    st.markdown("### Final Verified Response")
                    if isinstance(final_resp, dict):
                        st.info(final_resp.get("corrected_response", "No corrected response found."))
                    else:
                        st.info(final_resp)

                    with st.expander("View full response"):
                        st.json(data)
            else:
                show_api_error(response)

        except Exception as e:
            st.error(f"Could not connect to backend: {e}")
            