print("=== Smart School Day Planner ===")
print("Answer 3 quick questions and I will plan your day!\n")
day = input("What day is it? (Monday to Sunday): ").strip().capitalize()
weather = input("What is the weather? (sunny / rainy / cloudy): ").strip().lower()
homework = input("Is your homework done? (yes / no): ").strip().lower()
print()
print(f"Plan for your {day}")
print("*" *35) 
if day in ("Friday" ,"Saturday" ):
    print("enjoy your weekend")
elif day=="Sunday":
    print("study well")
elif day in("Monday","Tuesday","Wednesday"):
    print("stay focused")         
elif day =="Thursday":
    print("almost a weekend") 
else:
    print("wrong spelling pls try again")
if weather =="sunny"and homework=="yes":
    print("go outside and enjoy the sun!")
if weather =="rainy" or weather == "cloudy":
    print("do take your umbrella") 
if not homework=="yes":
    print("finish your homework")