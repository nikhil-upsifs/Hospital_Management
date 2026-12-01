import streamlit as st
import mysql.connector
from mysql.connector import errorcode
import datetime as datetime 
from database import connection
import pandas as pd
import patients as pt
import doctor as dc
import billing as bl
import appointment as ap

st.set_page_config(
    page_title="Hospital Management System",
    page_icon="🏥",
    layout="centered",
    initial_sidebar_state="expanded"
)



st.title("🏥 Hospital Management System")

st.sidebar.write("Welcome to Hospital Management System")
st.sidebar.caption("Developed by Nikhil")

if "page" not in st.session_state:
    st.session_state.page = "Home"
if "sidebar_page" not in st.session_state:
    st.session_state.sidebar_page = "Home"
def navigate(page_name):
    st.session_state.page = page_name
    st.session_state.sidebar_page = page_name
def sidebar_changed():
    st.session_state.page = st.session_state.sidebar_page


st.sidebar.radio(
    "Menu",
    ["Home", "Patients", "Doctors", "Appointments", "Billing", "Show Patient"],key="sidebar_page",on_change=sidebar_changed)
page = st.session_state.page



if page == "Home":
    st.title(" Hospital Dashboard")
    col1,col2=st.columns(2)
    with col1:
        with st.container(border=True, height=200):
         st.subheader("1. Patients Management")
         st.write("Add, view, and manage patient records.")
         st.button("1. Patients Management",use_container_width=True,on_click=navigate,args=("Patients",))
        with st.container(border=True, height=200):
         st.subheader("1. Doctors Management")
         st.write("Add, view, and manage doctor records.")
         st.button("2. Doctors Management",use_container_width=True,on_click=navigate,args=("Doctors",))

    with col2:
        with st.container(border=True, height=200):
         st.subheader("3. Appointments Management")
         st.write("Schedule, view, and manage appointments.")
         st.button("3. Appointments Management",use_container_width=True,on_click=navigate,args=("Appointments",))

        with st.container(border=True, height=200):
         st.subheader("4. Billing Management")
         st.write("Generate and view patient bills.")
         st.button("4. Billing Management",use_container_width=True,on_click=navigate,args=("Billing",))


elif page == "Patients":
    pt.Patients_entry()

elif page == "Show Patient":
    pt.show_patients()
    pt.delete_patient()

elif page == "Doctors":
    dc.doctors()
    col1,col2=st.columns(2)
    with col1:
        dc.show_doctors()
    with col2:
        dc.delete_doctor()
elif page == "Billing":
    bl.generate_bill()
    bl.show_bills()
elif page == "Appointments":
    ap.appointments()
    

    

    