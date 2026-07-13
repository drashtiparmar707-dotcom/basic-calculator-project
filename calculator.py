import streamlit as st

st.title("GST Calculator")

amount = st.number_input("Enter Amount (₹)", min_value=0.0, format="%.2f")

gst = st.selectbox("Select GST Rate", [5, 12, 18, 28])

option = st.radio("Choose Calculation", ["Add GST", "Remove GST"])

if st.button("Calculate"):
    if option == "Add GST":
        gst_amount = amount * gst / 100
        total = amount + gst_amount

        st.success(f"GST Amount: ₹{gst_amount:.2f}")
        st.success(f"Total Amount: ₹{total:.2f}")

    else:
        original = amount * 100 / (100 + gst)
        gst_amount = amount - original

        st.success(f"Original Amount: ₹{original:.2f}")
        st.success(f"GST Amount: ₹{gst_amount:.2f}")