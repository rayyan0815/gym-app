import streamlit as st

# --------------------------------------------------------------------
# DATABASES
# --------------------------------------------------------------------
foods_database = {
    # Fruits
    "apple": 52, "banana": 89, "orange": 47, "grapes": 69, "strawberries": 33,
    "blueberries": 57, "pineapple": 50, "mango": 60, "pear": 57, "peach": 39, "kiwi": 61,

    # Vegetables
    "broccoli": 34, "carrot": 41, "potato": 77, "sweet potato": 86, "spinach": 23,
    "lettuce": 15, "cucumber": 16, "tomato": 18, "onion": 40,

    # Meats
    "chicken breast": 165, "beef steak": 271, "pork chop": 231, "bacon": 541,
    "salmon": 208, "tuna": 132, "turkey": 135, "chicken": 239, "beef": 288,

    # Grains & Carbs
    "rice": 130, "pasta": 131, "bread": 80, "oats": 389, "quinoa": 120,
    "tortilla": 140, "bagel": 250, "beans": 120,

    # Snacks
    "chips": 536, "popcorn": 387, "chocolate": 546, "granola bar": 120, "protein bar": 200,

    # Drinks
    "cola": 42, "orange juice": 45, "milk": 42, "coffee (with sugar)": 30, "protein shake": 120,

    # Fast food
    "burger": 295, "cheeseburger": 303, "pizza slice": 285, "fries": 312, "chicken nuggets": 290,

    # Desserts
    "ice cream": 207, "cookie": 160, "cake slice": 250
}

exercises_database = {
    # Bodyweight
    "pushups": "bodyweight", "pullups": "bodyweight", "situps": "bodyweight",
    "burpees": "bodyweight", "plank": "bodyweight", "squats": "bodyweight",
    "lunges": "bodyweight", "jumping jacks": "bodyweight",
    "mountain climbers": "bodyweight",

    # Cardio
    "running": "bodyweight", "jogging": "bodyweight", "cycling": "bodyweight",
    "swimming": "bodyweight", "walking": "bodyweight", "elliptical": "bodyweight",
    "rowing machine": "bodyweight", "skipping rope": "bodyweight",

    # Weighted
    "bench press": "weighted", "deadlift": "weighted", "squat (weighted)": "weighted",
    "shoulder press": "weighted", "overhead press": "weighted",
    "bicep curls": "weighted", "tricep extensions": "weighted",
    "lat pulldown": "weighted", "leg press": "weighted", "cable rows": "weighted",
    "hip thrust": "weighted",

    # Sports
    "football": "bodyweight", "basketball": "bodyweight", "boxing": "bodyweight",
    "tennis": "bodyweight", "martial arts": "bodyweight"
}

exercise_calories = {
    "pushups": 7, "pullups": 9, "situps": 6, "burpees": 10, "plank": 3, "squats": 8,
    "lunges": 6, "jumping jacks": 8, "mountain climbers": 10,

    "running": 12, "jogging": 8, "cycling": 7, "swimming": 9, "walking": 4,
    "elliptical": 6, "rowing machine": 7, "skipping rope": 13,

    "bench press": 8, "deadlift": 9, "squat (weighted)": 10, "shoulder press": 7,
    "overhead press": 6, "bicep curls": 5, "tricep extensions": 5,
    "lat pulldown": 6, "leg press": 8, "cable rows": 6, "hip thrust": 7,

    "football": 8, "basketball": 8, "boxing": 10, "tennis": 7, "martial arts": 11
}

# --------------------------------------------------------------------
# SESSION STATE
# --------------------------------------------------------------------
if "foods_eaten" not in st.session_state:
    st.session_state.foods_eaten = []

if "exercise_done" not in st.session_state:
    st.session_state.exercise_done = []

if "total_calories" not in st.session_state:
    st.session_state.total_calories = 0

if "total_calories_burned" not in st.session_state:
    st.session_state.total_calories_burned = 0

# Personal Records
if "pr_database" not in st.session_state:
    st.session_state.pr_database = {}

# --------------------------------------------------------------------
# TITLE
# --------------------------------------------------------------------
st.title("💪 Fitness Tracker Web App")

# --------------------------------------------------------------------
# ADD FOOD
# --------------------------------------------------------------------
st.header("🍎 Add Food")

food = st.text_input("Food name:")

if st.button("Add Food"):
    f = food.lower()
    if f in foods_database:
        cal = foods_database[f]
        st.session_state.total_calories += cal
        st.session_state.foods_eaten.append(f"{food} - {cal} kcal")
        st.success(f"Added {food} ({cal} kcal)")
    else:
        st.error("Food not found!")

# --------------------------------------------------------------------
# ADD EXERCISE (UPDATED)
# --------------------------------------------------------------------
st.header("🏋️ Add Exercise")

exercise = st.text_input("Exercise name:")

if st.button("Add Exercise"):
    ex = exercise.lower()

    if ex not in exercises_database:
        st.error("Exercise not found!")
    else:
        ex_type = exercises_database[ex]

        # Minutes always required
        minutes = st.number_input("Minutes exercised:", min_value=1.0, key="minutes_input")

        # BODYWEIGHT → optional extra weight
        if ex_type == "bodyweight":
            extra_weight_choice = st.radio(
                "Did you use extra weight?",
                ["No", "Yes"],
                key="extra_weight_radio"
            )

            if extra_weight_choice == "Yes":
                weight = st.number_input("Extra weight used (kg):", min_value=1.0, key="extra_weight_input")
            else:
                weight = 0

        # WEIGHTED → must enter weight
        else:
            weight = st.number_input("Weight used (kg):", min_value=1.0, key="weighted_input")

        # Calories calculation
        burn = exercise_calories[ex] * minutes
        st.session_state.total_calories_burned += burn

        # Save log
        if ex_type == "bodyweight" and weight == 0:
            st.session_state.exercise_done.append(
                f"{ex} - bodyweight only - {minutes} min - {burn:.1f} kcal burned"
            )
        elif ex_type == "bodyweight" and weight > 0:
            st.session_state.exercise_done.append(
                f"{ex} - {weight}kg added - {minutes} min - {burn:.1f} kcal burned"
            )
        else:
            st.session_state.exercise_done.append(
                f"{ex} - {weight}kg - {minutes} min - {burn:.1f} kcal burned"
            )

        st.success(f"Exercise added! Burned ~{burn:.1f} kcal")

# --------------------------------------------------------------------
# PERSONAL RECORD TRACKER
# --------------------------------------------------------------------
st.header("🏆 Personal Records (1RM)")

pr_exercise = st.selectbox("Select exercise:", list(exercises_database.keys()))
pr_weight = st.number_input("Enter your PR weight (kg):", min_value=1.0)

if st.button("Save PR"):
    current = st.session_state.pr_database.get(pr_exercise, 0)

    if pr_weight > current:
        st.session_state.pr_database[pr_exercise] = pr_weight
        st.success(f"New PR saved! {pr_exercise} → {pr_weight}kg")
    else:
        st.warning(f"Not a PR. Your current PR for {pr_exercise} is {current}kg")

st.subheader("Your Personal Records:")
st.write(st.session_state.pr_database)

# --------------------------------------------------------------------
# STATS
# --------------------------------------------------------------------
st.header("📊 Stats")

net = st.session_state.total_calories - st.session_state.total_calories_burned

st.write(f"**Total Calories EATEN:** {st.session_state.total_calories}")
st.write(f"**Total Calories BURNED:** {st.session_state.total_calories_burned}")
st.write(f"**Net Calories:** {net}")

st.subheader("Foods Eaten:")
st.write(st.session_state.foods_eaten)

st.subheader("Exercises Done:")
st.write(st.session_state.exercise_done)
