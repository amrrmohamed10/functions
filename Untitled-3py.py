#####1#######
#Keep asking the user for a password until they enter the correct one.

password=""
while password != "hello12345":
     password=input("enter the password :")
     if password!="hello12345":
         print("trt again")
print("password scusseful")
################
#Calculate the factorial of a given number.
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact


num = int(input("Enter a number: "))
print("Factorial =", factorial(num))



########
# 	Create a guessing game where the correct number is 7.
correct_number = 7

while True:
    guess = int(input("Guess the number: "))

    if guess == correct_number:
        print("Correct! 🎉")
        break
    else:
        print("Wrong! Try again.")





##############
#Check whether a number is prime or not.

def is_prime(n):
    if n <= 1:
        return False
    
    for i in range(2, n):
        if n % i == 0:
            return False
    
    return True


num = int(input("Enter a number: "))

if is_prime(num):
    print("Prime number ")
else:
    print("Not a prime number ")

