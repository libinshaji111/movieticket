import streamlit as st

st.title("Movie Ticket Booking System")

customer_name = st.text_input("Enter Customer Name")

movie = st.selectbox(
    "Select Movie",
    ["Leo", "Jailer", "Kalki 2898 AD", "KGF", "Vikram"]
)

show_time = st.radio(
    "Select Show Timing",
    ["Morning", "Afternoon", "Evening", "Night"]
)

tickets = st.number_input(
    "Number of Tickets",
    min_value=1,
    max_value=10,
    value=1
)

seat_type = st.select_slider(
    "Select Seat Type",
    options=["Silver", "Gold", "Platinum"]
)

snacks = st.multiselect(
    "Choose Snacks",
    ["Popcorn", "Cold Drink", "Nachos", "Burger"]
)

terms = st.checkbox(
    "Agree to Terms and Conditions"
)

if st.button("Book Ticket"):

    if terms:
        st.balloons()

        st.success("Ticket Booking Successful!")

        st.markdown("## Booking Confirmation")

        st.markdown(f"**Customer Name:** {customer_name}")
        st.markdown(f"**Movie:** {movie}")
        st.markdown(f"**Show Timing:** {show_time}")
        st.markdown(f"**Number of Tickets:** {tickets}")
        st.markdown(f"**Seat Type:** {seat_type}")
        st.markdown(f"**Snacks:** {', '.join(snacks)}")

    else:
        st.warning("Please accept the Terms and Conditions.")