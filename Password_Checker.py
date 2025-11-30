import re
#Simple password checker app

password = input("Please enter you password:")

correct = True

#Length
if len(password) > 8:
    print("Good password length!")
else:
    print("Make your password longer.")
    correct = False

#Lowercase
if re.search(r"[a-z]", password):
    print("You're password has a lowercase letter!")
else:
    print("Your password needs a lowercase letter.")
    correct = False

#Uppercase
if re.search(r"[A-Z]", password):
    print("You're password has a upper case letter!")
else:
    print("You password needs an uppercase letter.")
    correct = False

#Number
if re.search(r"[1-9]", password):
    print("Your password has a number!")
else:
    print("Your password needs a number.")
    correct = False

#Special Character
if re.search(r"[!@$%&*]", password):
    print("Your password has a special character!")
else:
    print("Add a special character to your password.")
    correct = False

if correct:
    print("Your password is strong bud.")


