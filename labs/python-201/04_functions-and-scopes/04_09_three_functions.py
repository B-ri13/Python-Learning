# Write a program with three functions. Each function must call
# at least one other function and use the return value
# of that function to do something with it. You can have more
# than three functions, and they don't need to call each other
# in a circular way.
#
#
#

# Calculate the players average score
def calculate_average(scores):
    
    average = sum(scores) / len(scores)
    
    return average


# Calculate the players bonus points
def calculate_bonus(scores):
    
    average = calculate_average(scores)
    
    if average >= 10:
        bonus = 5 
    else:
        bonus = 0
        
    return bonus

# Calculate the players total score
def calculate_total(scores):
    
    bonus = calculate_bonus(scores)
    
    total = sum(scores) + bonus
    
    return total


# Create the players final report
def create_report(scores):
    
    average = calculate_average(scores)
    bonus = calculate_bonus(scores)
    total = calculate_total(scores)
    
    report = (
        f"Player Score Report\n"
        f"-------------------\n"
        f"Average Score: {average:.2f}\n"
        f"Bonus Points: {bonus}\n"
        f"Total Score: {total}"
    )
    
    return report

# Create a list ofd player scores
player_scores = [12, 17, 22, 7, 27]

# Call the function
report = create_report(player_scores)

# Display the final report
print(report)