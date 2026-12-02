import streamlit as st 
import pandas as pd 
import mysql.connector
from database import connection


def appointments():
    st.title("Appointment Section .....")
    col1,col2=st.columns(2)
    with col1:
      with st.form("Appointment details",clear_on_submit= True):

        cnx=connection()
        cursor=cnx.cursor()

        query="""SELECT doctor_name,specialisation FROM doctor"""
        cursor.execute(query)
        doctor_options = [row[0] + " - " + row[1] for row in cursor.fetchall()]

        patient_name=st.text_input("Patient Name")
        doctor_name=st.selectbox("Doctor Name",doctor_options)
        appointment_date=st.date_input("Appointment Date")
        appointment_time=st.time_input("Appointment Time")
        submit = st.form_submit_button("Add Appointment")

        if submit:
            if patient_name and doctor_name and appointment_date and appointment_time:
                try:
                    cnx=connection()
                    cursor=cnx.cursor()
                    query = """
                    INSERT INTO Appointment
                    (patient_name, doctor_name, appointment_date, appointment_time)
                    VALUES (%s, %s, %s, %s)
                    """

                    values = (
                        patient_name,
                        doctor_name,
                        appointment_date,
                        appointment_time
                    )
                    cursor.execute(query, values)
                    cnx.commit()
                    st.success("Appointment added successfully!")
                except mysql.connector.Error as err:
                    st.error(f"Error adding appointment: {err}")
                finally:
                    cursor.close()
                    cnx.close()

    with col2:
      st.subheader("Delete Appointment")
      with st.form("Delete Appointment", clear_on_submit=True):
        st.write("Enter the appointment ID to delete:")
        appointment_id = st.text_input("Appointment ID")
        delete_submit = st.form_submit_button("Delete Appointment")

        if delete_submit and appointment_id:
            try:
                cnx=connection()
                cursor=cnx.cursor()
                query = "DELETE FROM Appointment WHERE appointment_id = %s"
                cursor.execute(query, (appointment_id,))
                cnx.commit()
                st.success("Appointment deleted successfully!")
            except mysql.connector.Error as err:
                st.error(f"Error deleting appointment: {err}")
            finally:
                cursor.close()
                cnx.close()


    st.subheader("View Appointments")


   
    try:
         cnx=connection()
         cursor=cnx.cursor()
         query = "SELECT * FROM Appointment"
         cursor.execute(query)
         appointments = cursor.fetchall()

         if appointments:
           df = pd.DataFrame(appointments, columns=["appointment_id", "appointment_date", "doctor_name","patient_name" , "appointment_time"])
           st.dataframe(df)
         else:
           st.info("No appointments found.")
    except mysql.connector.Error as err:
          st.error(f"Error fetching appointments: {err}")
    finally:
        cursor.close()
        cnx.close()