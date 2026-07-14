name=input("enter yor name")
score=int(input("enter yor score"))

print("/n----score card----")
print("Name:",name)
print("Score:",score)

if score > 100 :
  print("invalid score")

elif score >=95:
  print("secured first position")

elif score >=90:
  print("secured second position")

elif score >=85:
  print("secured third position")

elif score >=40:
  print("pass")

else:
  print("fail")