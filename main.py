fruits = ["apple", "banana", "cantaloupe","dragonfruit"]
for fruit in fruits:
    print(fruit)
user_fruit = input("what is your favorite fruit? ")
if user_fruit in fruits:
    print("good job, that's a fruit!")
else:
    print("sorry, that's not a fruit. there are only 4 fruits, " + str(fruits))
