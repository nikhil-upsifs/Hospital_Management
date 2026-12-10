import streamlit as st 
import sys
import random 

st.title("Welcome to stone ,Paper and Scissor game ")
st.subheader("Developed by nikhil")

st.write("Enter how many times you want to play :")
n=st.number_input("Enter n:",min_value=1,max_value=100,step=1)


computerround=0
playerround=0
choice = ["Stone","Paper","Scissor"]

st.write("Enter your choice \n1.Stone \n2.paper \n3.Scissor")
with st.form("Enter choice"):
      playerchoice=st.selectbox("Choose",["Stone","Paper","Scissor"])
      submit = st.form_submit_button("Play")


   

if submit :
   for i in range(int(n)):
      st.write("Round:", i+1)
      st.write("You choose :",playerchoice)

      computerchoice = random.choice(["Stone","Paper","Scissor"])
      st.write("Computer choice :",computerchoice)


      if(computerchoice=="Paper"  and playerchoice=="Stone"):
         st.write("Computer won")
         computerround+=1
      elif (playerchoice=="Paper" and computerchoice=="Stone"):
         st.write("You Won !!!")
         playerround+=1

      elif(computerchoice=="Scissor"  and playerchoice=="Paper"):
               st.write("Computer won")
               computerround+=1
      elif (playerchoice=="Scissor" and computerchoice=="Paper"):
               st.write("You Won !!!")
               playerround+=1
      elif(playerchoice=="Scissor" and computerchoice=="Stone"):
         st.write("Computer won :(")
         computerround+=1
      elif(playerchoice=="Stone" and computerchoice=="Scissor"):
         st.write("You won :)")
         playerround+=1
      else:
         st.write("Match draw !..You both choosed same ")


if(n==0):
   st.write("Game over ... Look down for final result")


col1,col2=st.columns(2)

with col1:
   st.write("No of rounds Player won",playerround)
with col2:
   st.write("No of rounds computer won ",computerround)

if computerround > playerround:
    st.write("Computer Won!")
elif playerround > computerround:
    st.write("You Won!")
else:
    st.write("Match Draw!")  

