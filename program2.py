num=input("enter a string to find palindrome or not: ")
rev="".join(reversed(num))
if num==rev:
    print(num, "is a palindrome!")       
else:    
    print(num, "is not a palindrome!")