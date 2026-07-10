import random

number_of_streaks = 0
for experiment_number in range(100000): #Run 100,000 experiments total.
    flips = []
    for i in range(100):
        flips.append(random.choice(['H', 'T']))
    
    #Code that checks if there is a streak of 6 heads or tails in a row
    
    for i in range(94):
        if flips[i] == flips[i+1] == flips[i+2] == flips[i+3] == flips[i+4] == flips[i+5]:
            number_of_streaks += 1
            break

print("Chance of streak: %s%%" % (number_of_streaks / 1000))