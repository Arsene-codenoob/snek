import random
print("NEW VERSION")
x = 5
y = 5 
snake = [[5, 5]]
food_x = 2
food_y = 2 
score = 0

while True:
    #show the board
    print("Score:", score)
    for row in range(10):
        for col in range(10):
            if row == y and col == x:
                print("0", end=" ")
            elif row == food_y and col == food_x:
                print("*", end=" ")
            else:
                print(".", end=" ")
        print()

    move = input("Move (w/a/s/d): ")

    if move == "w":
        y = y - 1
    elif move == "s":
        y = y + 1 
    elif move == "a":
        x = x - 1
    elif move == "d":
        x = x + 1
    else:
        continue

    # hit the wall or yourself
    if x < 0 or x > 9 or y < 0 or y > 9 or [x, y] in snake:
        print("Game over! Your score:", score)
        break

    # move the snake forward
    snake.append([x, y])

    # eat the food 
    if x == food_x and y == food_y:
        score = score + 1 
        food_x = random.randint(0, 9)
        food_y = random.randint(0, 9)
    else:
        snake.pop(0)