try:
    number = float(input("Enter the number: "))
    if number>0:
      print(f"{number} is positive.")
    elif number < 0: 
      print(f"{number} is negative.") 
    else:
        print(f"{number} is zero" ) 
except:
  print(f"Pleace enter a number")