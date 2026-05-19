import streamlit as st
from planner import plan_trip

st.title("AI Travel Planner Agent")

city = st.text_input("Enter destination city")
days = st.number_input("Number of days", min_value=1, step=1)
budget = st.number_input("Budget (JD)", min_value=1)

if st.button("Generate Trip Plan"):

    result = plan_trip(city, days, budget)

    st.subheader("Hotel")
    st.write(result["hotel"]["name"])

    st.subheader("Recommended Places")

    for place in result["places"]:
        st.write(f"- {place['name']}")

    st.subheader("Trip Schedule")

    for day, activities in result["schedule"].items():

        st.write(f"### {day}")

        for activity in activities:
            st.write(f"- {activity}")

    st.subheader("Budget Summary")

    budget_details = result["budget_details"]

    st.write(f"Hotel Cost: {budget_details['hotel_cost']} JD")
    st.write(f"Food Cost: {budget_details['food_cost']} JD")
    st.write(f"Activities Cost: {budget_details['activities_cost']} JD")
    st.write(f"Total Cost: {budget_details['total_cost']} JD")

    if budget_details["total_cost"] > budget:
        st.error("Trip exceeds budget!")
    else:
        st.success("Trip is within budget!")