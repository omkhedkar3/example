import streamlit as st
st.title("make a simple calculator app")

num1=st.number_input("Enter first number")
num2=st.number_input("Enter second number")

operation =st.selectbox("Select operation",["Addition","Subtraction","Multiplication","Division"])

if st.button("Calculate"):
    if operation == "Addition":
        st.write("Sum is", num1 + num2)
    elif operation == "Subtraction":
        st.write("Difference is", num1 - num2)
    elif operation == "Multiplication":
        st.write("Product is", num1 * num2)
    elif operation == "Division":
        if num2 != 0:
            st.write("Quotient is", num1 / num2)
        else:
            st.write("Error: Division by zero")

            st.write("calculator app by om khedkar")