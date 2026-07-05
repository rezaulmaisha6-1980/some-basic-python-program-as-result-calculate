
# try: 
#     num = input("Enter your number: ")
#     num = int(num)

#     if num%2 == 0:
#         print(f"{num} number is even")
        
#     else:
#         print(f"{num} number is odd")
# except ValueError:
#     print("Enter valid number again")
    
    
    
    
# for i in range(2,101):
#     if i % 2 == 0:
#      print(i)
    
    
# i=2
# while i<=101:
#     print(i)
#     i=i+2
    
    
# count = 0

# sum = 0

# for i in range(6):
#     n = float(input())
    
#     if n > 0:
#         count += 1
#         sum += n 
        
#     elif n < 0:
        
#         count +=1
        
#         sum += n
            
        
        
# print(f"{count} positive")

# print (f'{count} negetive')
# print (f'{sum} sum of negetive numbers')

# avg = sum/count
# print (f"{avg:.1f}")

# for i in range(1, 6):
#     for j in range(1, i+1):
        
#         print(j, end='  ')
#     print()
    
    
list =  [ 11, 2, 4, 5, 8, 3, 9, 7]

print(len(list))
# tar = int(input("enter target"))
# for i in range(len(list)):
#     if tar == list[i]:
#         print(f"target found") 
#     else:
#         print(f"target not found")   
#     break

sum = 0 
for n in list:
    sum  += n
print(sum)
    
    
hi_value = 99999

for v in list:
    if v > hi_value:
        hi_value = v 
print(f"hi_value : {hi_value}")
    
print(max(list))
print(min(list))
    
    
    