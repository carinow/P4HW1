# Name: Wayne Carino
# Date: 4/12/2026
# Assignment: P4HW1
# Description: Create a program that allows the user to enter grades for each module and to display the results using a while loop instaed of individual statements.

# Create an empty list
grades = []

print()
num_scores = int(input("How many scores would you like to enter? "))
print()

# Use a while loop to ensure we get the exact amount of valid scores
while len(grades) < num_scores:
    score_input = input(f"Enter grade for Score {len(grades) + 1}: ")
    score = float(score_input)
    
    if 0 <= score <= 100:
        grades.append(score)
    else:
        print()
        print("Invalid score. Please enter a value between 0 and 100.")
        print()

# Check for minimum score and drop it from the list, then calculate the average and letter grade based on the remaining scores.
if grades:
    min_value = min(grades)
    
    # Remove the lowest score from the list.
    grades.remove(min_value)
    
    # Calculate the average and letter grade based on the remaining scores.
    if len(grades) > 0:
        average = sum(grades) / len(grades)
        
        if average >= 90:
            letter_grade = 'A'
        elif average >= 80:
            letter_grade = 'B'
        elif average >= 70:
            letter_grade = 'C'
        elif average >= 60:
            letter_grade = 'D'
        else:
            letter_grade = 'F'

# Print the results. 
        print("\n-------------------- Results --------------------\n")
        print(f"{'Lowest Grade Dropped:':<30}{min_value}")
        print(f"{'Remaining Grades:':<30}{grades}")
        print(f"{'Average:':<30}{average:.2f}")
        print(f"{'Letter Grade:':<30}{letter_grade}")
        print("\n-------------------------------------------------\n")
        print()
    else:
        print("Not enough scores to calculate an average after dropping the lowest.")


# Pseudocode 

# 1. Create an empty list to store scores.
# 2. Ask user for the total number of scores to enter.

# 3. Create a while loop that runs until we have enough valid scores:
#    - Get score input from user
#    - If score is between 0 and 100:
#        - Add score to the list
#    - Else:
#        - Display an error message (score won't be added)

# 4. Find the lowest score in the list and store it in a variable
# 5. Remove the lowest score from the list (the "drop")

# 6. Calculate the average of the remaining scores:
#    - Sum of list divided by length of list

# 7. Determine the letter grade based on the average:
#    - 90 or above = A
#    - 80 to 89 = B
#    - 70 to 79 = C
#    - 60 to 69 = D
#    - Below 60 = F

# 8. Print the final results (lowest grade dropped, remaining grades, average, and letter grade)