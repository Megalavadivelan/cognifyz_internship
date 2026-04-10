string = input("Enter the string to check palindrome:")

if string == string[::-1]:
    print(string , "is a plaindrome")
else:
    print(string , "is not a palindrome")