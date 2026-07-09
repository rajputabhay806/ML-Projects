# Complete Streamlit app template for Daily Calorie Requirement Predictor
import streamlit as st
import joblib
import numpy as np

st.set_page_config(page_title="Daily Calorie Requirement Predictor", page_icon="🍎", layout="wide")

st.markdown("""
<style>
.main-title{text-align:center;font-size:38px;font-weight:bold;color:#2E8B57;}
.result{background:#E8F8F5;padding:20px;border-radius:10px;font-size:26px;font-weight:bold;text-align:center;}
footer{visibility:hidden;}
</style>
""", unsafe_allow_html=True)

model = joblib.load("Daily_Cal_Prediction.pkl")

gender_map={"Female":0,"Male":1}
activity_map={"Active":0,"Light":1,"Moderate":2,"Sedentary":3,"Very Active":4}
goal_map={"Gain":0,"Lose":1,"Maintain":2}
diet_map={"Jain":0,"Non-Veg":1,"Veg":2,"Vegan":3}

st.sidebar.title("About")
st.sidebar.info("Daily Calorie Requirement Predictor")

st.markdown("<div class='main-title'>🍎 Daily Calorie Requirement Predictor</div>", unsafe_allow_html=True)

c1,c2=st.columns(2)

with c1:
    age=st.number_input("Age",1,120,25)
    gender=st.selectbox("Gender",list(gender_map.keys()))
    height=st.number_input("Height (cm)",50.0,250.0,170.0)
    weight=st.number_input("Weight (kg)",10.0,300.0,65.0)
    activity=st.selectbox("Activity Level",list(activity_map.keys()))

with c2:
    sleep=st.number_input("Sleep Hours",0.0,24.0,8.0,0.5)
    water=st.number_input("Water Intake (L)",0.0,10.0,2.5,0.1)
    goal=st.selectbox("Goal",list(goal_map.keys()))
    diet=st.selectbox("Diet Type",list(diet_map.keys()))

if st.button("Predict Daily Calories", use_container_width=True):
    X=np.array([[
        age,
        gender_map[gender],
        height,
        weight,
        activity_map[activity],
        sleep,
        water,
        goal_map[goal],
        diet_map[diet]
    ]])
    pred=model.predict(X)[0]
    st.markdown(f"<div class='result'>Estimated Daily Calories<br>{pred:.2f} kcal/day</div>", unsafe_allow_html=True)

st.markdown("---")
st.caption("Developed using Streamlit & Machine Learning")
