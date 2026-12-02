import streamlit as st 
from database import connection
import pandas as pd
import mysql.connector

def doctors():
    st.title("Doctors Management ")
    st.subheader(" ADD NEW DOCTOR")
    st.write("Please fill in the details of the doctor below:")
    with st.form("doctor_form", clear_on_submit=True):   
        doctor_name = st.text_input("Doctor Name")
        specialization = st.text_input("Specialization")
        phone = st.text_input("Phone Number")
        address = st.text_area("Address")
        email = st.text_input("Email")
        salary = st.number_input("Salary", min_value=0, step=1000)
        
        submit = st.form_submit_button("Add Doctor")
        if submit:
            if doctor_name and specialization and phone and address and email and salary:
                try:
                    cnx=connection()
                    cursor=cnx.cursor()
                    query = """
                    INSERT INTO Doctor
                    (doctor_name, specialisation, phone, Address, email, salary)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    """
                    values = (
                        doctor_name,
                        specialization,
                        phone,
                        address,
                        email,
                        salary
                    )
                    cursor.execute(query, values)
                    cnx.commit()
                    st.success("Doctor added successfully! ✅")
                except mysql.connector.Error as err:
                    st.error(f"Error: {err}")
            else:
                st.warning("Please fill all the required fields.")



def show_doctors():
    st.subheader("ALL REGISTERED Doctors")
    try:
        cnx = connection()
        df = pd.read_sql("SELECT * FROM doctor", cnx)
        st.dataframe(df, use_container_width=True)
        cnx.close()
    except Exception as e:
        st.error(f"Error: {e}")


def delete_doctor():
    st.title("Delete Doctor records")
    st.write("Enter the name of doctor to delete")
    
    doctor_name = st.text_input(
        "Doctor Name",
        placeholder="Enter Doctor name"
    )
    if st.button("🔍 Search Doctor"):
        if doctor_name.strip():
            try:
                cnx = connection()
                cursor = cnx.cursor(dictionary=True)

                query = """
                SELECT * FROM doctor
                WHERE doctor_name LIKE %s
                """

                cursor.execute(
                    query,
                    (f"%{doctor_name.strip()}%",) #parameterised query to prevent sql injection
                )

                doctor = cursor.fetchall()

                cursor.close()
                cnx.close()

                if doctor:
                    st.session_state["delete_results"] = doctor # way of rembring data betwenn app rerun
                    st.success(f"{len(doctor)} matching record(s) found!")

                else:
                    st.session_state["delete_results"] = []
                    st.warning("No doctor found!")

            except mysql.connector.Error as err:
                st.error(f"Database Error: {err}")

        else:
            st.warning("Please enter a doctor name.")

    # Display matching doctor
    doctor = st.session_state.get("delete_results", [])

    if doctor:

        st.subheader("Matching Doctor Records")
        for doctor in doctor:
            with st.container(border=True):
                st.write(
                    f"**Doctor Name:** {doctor['doctor_name']}"
                )
                st.write(
                    f"**Phone:** {doctor['phone']}"
                )
                st.write(
                    f"**Address** {doctor['Address']}"
                )
                st.write(
                    f"**Specialization:** {doctor['specialisation']}"
                )
                doctor_id = doctor["docter_id"]
                confirm = st.checkbox(
                    f"Confirm deletion of {doctor['doctor_name']} "
                    f"(ID: {doctor_id})",
                    key=f"confirm_{doctor_id}"
                )

                if st.button(
                    "🗑️ Delete Record",
                    key=f"delete_{doctor_id}",
                    type="primary"
                ):
                    if confirm:

                        try:
                            cnx = connection()
                            cursor = cnx.cursor()

                            query = """
                            DELETE FROM doctor
                            WHERE docter_id = %s
                            """
                            cursor.execute(query, (doctor_id,))
                            cnx.commit()

                            cursor.close()
                            cnx.close()

                            st.success("Doctor deleted successfully!")

                            st.session_state["delete_results"] = []
                            st.rerun()

                        except mysql.connector.Error as err:
                            st.error(f"Database Error: {err}")
                    else:
                        st.warning("Please confirm deletion first.")


