import streamlit as st 
import sys
import random 

st.title("Welcome to stone ,Paper and Scissor game ")
st.subheader("Developed by nikhil")

choice = ["Stone","Paper","Scissor"]
st.write("Enter your choice \n1.Stone \n2.paper \n3.Scissor")
with st.form("Enter choice",clear_on_submit= True):
    playerchoice=st.selectbox("Choose",["Stone","Paper","Scissor"])
    submit = st.form_submit_button("Play")
if submit :
    st.write("You choosed :",playerchoice)

    computerchoice = random.choice(["Stone","Paper","Scissor"])
    st.write("Computer choice :",computerchoice)


    if(computerchoice=="Stone" ):
       st.write("Computer won")
    elif (playerchoice=="Stone"):
       st.write("You Won !!!")
    elif(playerchoice=="Stone" and computerchoice=="Stone"):
       st.write("Round Draw ...You both choosed same")
       st.write(" rematch ")
       sys.exit()

    elif(playerchoice=="Paper" and computerchoice=="Scissor"):
       st.write("Computer won :(")
    elif(playerchoice=="Scissor" and computerchoice=="Paper"):
       st.write("You won :)")
    else:
       st.write("Match draw !..You both choosed same ")
