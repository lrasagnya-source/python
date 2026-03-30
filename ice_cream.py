import streamlit as st
st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSVMfpug1cxoHEuv9a40jgYDc34PzsbIsNKRQ&s");
        background-size: cover; 
        }
    </style>
    """, unsafe_allow_html=True

)
st.markdown(st.session_state.get("custom_css", ""), unsafe_allow_html=True)
st.title("Welcome to Ice Cream Castle!")
st.header("Indulge in our delicious ice cream flavors!")
col1, col2, col3 = st.columns(3)
with col1:
    st.subheader("🧊Flavors")
    flavors = ["Vanilla", "Chocolate", "Strawberry", "Mint Chocolate Chip", "Cookie Dough"]
    selected_flavor = st.selectbox("Select your flavor:", flavors)
    st.write(f"You selected: {selected_flavor}")
with col2:
    st.subheader("🧁Toppings")
    toppings = ["Sprinkles", "Chocolate Syrup", "Caramel Sauce", "Whipped Cream", "Chopped Nuts"]
    selected_toppings = st.multiselect("Select your toppings:", toppings)
with col3:
    st.subheader("Order Summary")
    st.write(f"Flavor: {selected_flavor}")
    st.write("Toppings:")
    for topping in selected_toppings:
        st.write(f"- {topping}")
    with st.form("order_form"):
        name = st.text_input("Enter your name")
        ice_cream_size = st.radio("Select size:", ["Small", "Medium", "Large"])
        submit = st.form_submit_button("Place Order")
        if submit:
            st.success(f"Congratulations, {name}! Your order has been placed successfully!")
            price = 0
            if ice_cream_size == "Small":
                price = 30
            elif ice_cream_size == "Medium":
                price = 50
            elif ice_cream_size == "Large":
                price = 70
            st.write(f"Total Price: ${price}")
