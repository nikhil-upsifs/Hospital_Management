import streamlit as st 
import pandas as pd 
import mysql.connector
from database import connection


def generate_bill():
    st.title("Billing Section .....")

    tab1,tab2=st.tabs(["Add Patient","Delete Bill"])

    with tab1:
        st.subheader("Add Patient")
    
        with st.form("Patient details",clear_on_submit= True):
         bill_id=st.text_input("Bill ID")
         Patient_name=st.text_input("Patient name ")
         Patient_gender=st.selectbox("Gender",["Male","Female","Other"])
         Patient_age = st.number_input("Age", min_value=0, max_value=120, step=1)
         Patient_contact = st.text_input("Contacts:")
         Patient_Address=st.text_input("Address")
         Date_of_admit=st.date_input("Enter the date of admit")
         date_of_discharge=st.date_input("Disharge date")
         ref_by=st.selectbox("Ref. by doctor",["Self","Doctor","Other"])
         treating_by=st.text_input("Treating by doctor")

         st.write("Enter the charges details below:")

         medicine_charges=st.number_input("Medicine charges",min_value=0,step=100)
         room_charges=st.number_input("Room charges",min_value=0,step=100)
         doctor_charges=st.number_input("Doctor charges",min_value=0,step=100)
         other_charges=st.number_input("Other charges",min_value=0,step=100)
         total_charges=medicine_charges+room_charges+doctor_charges+other_charges
         payment_method=st.selectbox("Payment method",["Cash","Card","UPI"])

         submit = st.form_submit_button("Generate Bill", use_container_width=True)

         if submit:
             if Patient_name and Patient_gender and Patient_contact and ref_by :
                try:
                    cnx=connection()
                    cursor=cnx.cursor()
                    query = """
                    INSERT INTO hospital_bill
                    (patient_name, gender, age, phone, address, date_of_admit, date_of_discharge, ref_by,treating_by,
                    medicine_charges, room_charges, doctor_charges, miscellaneous_charges, total_amount,Mode_of_payment,bill_id)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,%s)
                    """

                    values = (
                        Patient_name,
                        Patient_gender,
                        Patient_age,
                        Patient_contact,
                        Patient_Address,
                        Date_of_admit,
                        date_of_discharge,
                        ref_by,
                        treating_by,
                        medicine_charges,
                        room_charges,
                        doctor_charges,
                        other_charges,
                        total_charges,
                        payment_method,
                        bill_id
                    )

                    cursor.execute(query, values)
                    cnx.commit()
                    

                except mysql.connector.Error as err:
                    st.error(f"Error: {err}")

    with tab2:
       st.subheader("Delete Bill")
       with st.form("Bill details",clear_on_submit= True):
          Delete_bill_id = st.text_input("Enter the Bill ID to delete the bill")
          submit_delete = st.form_submit_button("Delete Bill", use_container_width=True)

          if submit_delete:
            try:
                cnx=connection()
                cursor=cnx.cursor()
                query = """
                DELETE FROM hospital_bill
                WHERE bill_id=%s
                """

                cursor.execute(query, (Delete_bill_id,))
                cnx.commit()

                st.success("Bill deleted successfully! ✅")

            except mysql.connector.Error as err:
                st.error(f"Error: {err}")




def show_bills():
    st.title("View Patient Bills")
    cnx = None
    cursor = None
    try:
        cnx = connection()
        cursor = cnx.cursor()

        query = "SELECT * FROM hospital_bill"

        cursor.execute(query)

        bills = cursor.fetchall()

        if bills:

            df = pd.DataFrame(
                bills,
                columns=[desc[0] for desc in cursor.description]
            )

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No bills found.")

    except mysql.connector.Error as err:
        st.error(f"Database Error: {err}")
    finally:
        if cursor:
            cursor.close()

        if cnx:
            cnx.close()