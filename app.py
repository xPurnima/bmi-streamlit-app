import streamlit as st

st.title('BMI CALCULATOR')

st.write('Here You can calculate your BMI')

Height=st.number_input('Enter your Height in cm: ')

Weight=st.number_input('Enter your Weight in kg:')

if st.button('Calculate BMI'):
    if Height>0 and Weight>0:
        bmi=Weight/(Height**2)*10000
        st.success(f"Your Bmi is: {bmi}")
        if bmi<18.5:
            st.warning('You are underweight')
        elif 18.5<=bmi<25:
            st.info('You are normal')
        else:
            st.warning('You are overweight')
else:
    st.error('Please enter valid height and weight! ')
