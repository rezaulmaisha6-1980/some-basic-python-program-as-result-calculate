
# input two data 
# check data is identity 


x = input(" Enter data1: ")

y = input(" Enter data2: ")

x1 = id(x)

y1 = id(y)


try:
    if x1 == y1:
     print(f" {x} location id {x1} and {y} location id {y1} are same")
    else:
     print(f" {x} location id {x1} and {y} location id {y1} are not same")
except:
    
     print('An exception occurred')