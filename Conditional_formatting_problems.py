
# num  = int(input("Enter a number"))
# if num>0:
#     print("Positive number")


# write a program to check  whether a number is odd or even
# if num%2==0:
#     print("Number is even")
# else:
#     print("Number is odd")

# write a program to create area calculator



# write a program check whether the passed letter is a vowel or not

# word = input("Enter your word: ")
# if any(char.lower() in "aeiou" for char in word):
#     print("The word has a vowel")
# else:
#     print("The word has no vowel")


# write a program to check if a number is a single digit number,2 digit number and so on  .... up to 5 digits.

num = int(input("Enter a number: "))
while num <100000:
    if num < 10:
        print("Single digit number")
    elif num < 100:
        print("Two digit number")
    elif num < 1000:
        print("Three digit number")
    elif num < 10000:
        print("Four digit number")
    else:
        print("Five digit number")
    break



    