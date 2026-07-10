import random, sys, time

WIDTH = 70
#constant variables si de asta este cu CAPS

try:
    columns = [0] * WIDTH  # Initialize a list to keep track of the number of characters in each column
    while True:
        #loop for each column
        for i in range (WIDTH):
            if random.random() < 0.02:
                columns[i]=random.randint(4, 14)
            if columns[i] == 0:
                print(' ', end='')
            else:
                print(random.choice([0, 1]), end='')
                columns[i] -= 1
        print()  # Print a newline at the end of each row
        time.sleep(1)  # Add a small delay to control the speed of the 
                         # animation

except KeyboardInterrupt:
    sys.exit()  # Exit the program gracefully on Ctrl+C