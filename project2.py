special_characters = list("!@#$%^&*()-_+=?/\\.,:;<>[]{}")

rating = 0

password = input("Enter your password: ")

is_upper = False
is_lower = False
is_digit = False

print()
# checking if the length of password is greater than or equals to 8.
if len(password)>=8:
    # updating rating by 1
    rating+=1
    print("it contains at leat 8 characters.")

for char in password:
    # checking if any character contains an uppercase character.
    if char.isupper():
        is_upper = True
    # checking if any character contains a lowercase character.
    if char.islower():
        is_lower = True
    # checking if any character contains a number.
    if char.isdigit():
        is_digit = True
    # checking if any character contains a special character, if so updating rating by 1.
    if char in special_characters:
        rating+=1
        print("it contains a special character.")

if is_upper:
    # updating rating by 1
    rating+=1
    print("it contains an uppercase character.")
if is_lower:
    # updating rating by 1
    rating+=1
    print("it contains a lowercase character.")
if is_digit:
    # updating rating by 1
    rating+=1
    print("it contains a number.")

if 0<=rating<=2:
    print()
    print("Strength: WEAK")

elif 2<=rating<=4:
    print()
    print("Strength: MEDIUM")

else:
    print()
    print("Strength: STRONG")


print(f"Your password rating is {rating}/5.")