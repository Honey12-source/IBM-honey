age = int(input("Enter your age: "))
salary = int(input("Enter your monthly salary: "))
credit_score = int(input("Enter your credit score: "))

if age >= 18 or age <=35:
    if salary >= 30000:
        if credit_score >= 700:
            print("Congratulations! Your loan is approved.")
        else:
            print("Loan rejected due to low credit score.")
    else:
        print("Loan rejected due to insufficient salary.")
else:
    print("Loan rejected. Applicant must be at least 18 years old.")