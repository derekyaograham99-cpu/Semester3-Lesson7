# Homework:
# Complete the 2 exercises below.
# a website you can use to test out your code is: https://www.w3schools.com/python/trypython.asp?filename=demo_compiler


# Exercise one:
# print "Yum! Chocolate!" if flavour is "chocolate",
# print "Sweet! Strawberry!" if flavour is "strawberry",
# and print "Yuck!" if flavour is "banana"

flavour = "banana"
if flavour == "chocolate":
    print("Yum! Chocolate!")
if flavour == "strawberry":
    print("Yum! Strawberry!")
elif flavour == "banana":
    print("Yuck!")

# Exercise two:
# print "Weekend" if day is "Saturday" or "Sunday",
# print "Weekday" if day is neither "Saturday" or "Sunday".

day = "Sunday"
if day in ["Saturday", "Sunday"]:
    print("Weekend")
else:
    print("Weekday")


