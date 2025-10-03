''' 
Project: Daily Calorie Tracker
Name: Rakshit Rathour
Date: 03-10-2025
'''

#Introduction
print()
print("This tool tracks your calorie intake for the day and tells whether it's over the limit or not.")
print()

#task 2 

# make list and ask user for data
meals = []
calories = []

n_meals = int(input("How many meals would you eat? "))
print()

#input meal name and calorie intake
for i in range(n_meals):
    meal_n = input("Enter meal name: ")
    print()
    calories_intake = float(input("Enter the amount of calories you ate: "))
    print()

#adding them to the list
    meals.append(meal_n)
    calories.append(calories_intake)

# task 3

#sum() total calories
sum_calories = sum(calories)

#average
average_calories_per_meal = sum_calories / n_meals

#input calorie limit
daily_limit = float(input('Enter your daily calorie limit: '))

#check  calorie in limit?
if daily_limit < sum_calories:
    print("Warning!! Your daily calorie limit is exceeded")
else:
    print("You have eaten within limit today! Yay!!!")

#task 5
#make table
print("========== Daily Calorie Table ==========")
print(f"{'Meal Name':<15}{'Calories'}") 
print("-" * 25) 

for i in range(len(meals)):
    print(f"{meals[i]:<15}: {calories[i]}")  

print("-" * 25)
print()
print(f"{'Total= '}{sum_calories}")  
print(f"\nAverage= {average_calories_per_meal}") 
