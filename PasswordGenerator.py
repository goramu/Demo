import random 
letters=['a','b','c','d','e','f','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
numbers=['1','2','3','4','5','6','7','8','9','0']
symbols=['!','@','#','$','%','^','&','*','(',')','+']
print("Welcome to the Password Generator")
a=int(input("How many letters woul you like in your Password?"))
b=int(input("How many symbols would you like?"))
c=int(input("How many numbers would you like?"))
Password=[]
for i in range(1,a+1):
  char=random.choice(letters)
  Password+=char
for i in range(1,b+1):
  sym=random.choice(symbols) 
  Password+=sym
for i in range(1,c+1):
  num=random.choice(numbers)  
  Password+=num  
print(Password)  
random.shuffle(Password)
print(Password)  
password=""
for i in Password:
 password+=i
print(password) 
