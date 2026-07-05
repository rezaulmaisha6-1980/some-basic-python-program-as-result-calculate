
try:
    age = int(input("Enter your age: "))
    
    if age >= 18:
        print(f"You are {age}. Now enter this site")
    else:
        print(f"You are {age}. Do not enter this site")

except ValueError:
    print("Invalid input! Please enter a number.")