correct_application_number=1234567890
correct_password="HONEY@123"

application_number = int(input("enter your applcation number: "))
password = input("enter your password: ")

if password==correct_password:
    if correct_application_number:
     print("log in successfully!") 
    else:
       print("incorrect_application_number")    
else:
    print("incorrect password,enter correct password")