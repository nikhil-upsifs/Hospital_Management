import streamlit as st 
import pandas as pd 
import mysql.connector


def generate_bill():
    st.title("Billing .....")
    with st.form("Patient details",clear_on_submit= True):
        Patient_name=st.text_input("Pateient name ")
        Patient_gender=st.selectbox("Gender",["Male","Female","Other"])
        Patient_age = st.number_input("Age", min_value=0, max_value=120, step=1)
        Patient_contact = st.text_input("Contacts:")
        Patient_Address=st.text_input("Address")
        Date_of_admit=st.date_input("Enter the date of admit")
        date_of_discharge=st.date_input("Disharge date")
        ref_by=st.selectbox("Ref. by doctor",["Self","Doctor","Other"])
        treating_by=st.input("Treating by doctor")
        submit = st.form_submit_button("Add Patient")

        if submit:
            if Patient_name and Patient_gender and Patient_contact and ref_by and email and salary:
        