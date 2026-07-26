import random
my_choice=int(input("Enter any number from 0,1,2: "))
"""Rock=0
Paper=1
Scissors=2"""
computer=random.randint(0,2)
print("Computer Choice =",computer)
if computer==my_choice:
  print("Once Again Play")
elif computer==0 and my_choice==1:
  print("User Win") 
elif computer==0 and my_choice==2:
  print("Computer Win")  
elif computer==1 and my_choice==0:
  print("Computer Win")  
elif computer==1 and my_choice==2:
  print("User Win")
elif computer==2 and my_choice==0:
  print("User Win")  
elif computer==2 and my_choice==1:
  print("Computer Win")   
else:
  print("Give any one number from this in next turn 0,1,2 ")     
