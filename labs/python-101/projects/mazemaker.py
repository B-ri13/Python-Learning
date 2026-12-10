# Challenge yourself and practice learning from outside resources
# by following this tutorial to build a maze generator:
# https://medium.com/swlh/fun-with-python-1-maze-generator-931639b4fb7e
#
#
#

import random

# Set the maze dimensions
height = 11
width = 27

# Define the maze symbols
cell = "c"
wall = "w"
unvisited = "u"

# Create an empty maze
maze = []

for i in range(height):
    row = []

    for j in range(width):
        row.append(unvisited)

    maze.append(row)

# Define the four possible directions
directions = [
    [-1, 0],
    [1, 0],
    [0, -1],
    [0, 1]
]

# Create an empty list for walls
walls = []

# Add neighboring walls to the list
def add_walls(row, col):
    for dr, dc in directions:
        r = row + dr
        c = col + dc

        if 0 < r < height - 1 and 0 < c < width - 1:
            if maze[r][c] == unvisited:
                maze[r][c] = wall
                walls.append([r, c])

# Choose a random starting position
row = random.randint(1, height - 2)
col = random.randint(1, width - 2)

# Mark the starting position as a passage
maze[row][col] = cell

# Add the surrounding walls
add_walls(row, col)

# Generate the maze
while walls:

    # Select a random wall
    row, col = random.choice(walls)

    # Remove the selected wall from the list
    walls.remove([row, col])

    surrounding_cells = 0
    can_open = False

    # Check the surrounding cells
    for dr, dc in directions:
        if maze[row + dr][col + dc] == cell:
            surrounding_cells += 1

            if maze[row - dr][col - dc] == unvisited:
                can_open = True

    # Turn the wall into a passage
    if surrounding_cells == 1 and can_open:
        maze[row][col] = cell
        add_walls(row, col)

# Turn remaining unvisited spaces into walls
for i in range(height):
    for j in range(width):
        if maze[i][j] == unvisited:
            maze[i][j] = wall

# Create the entrance
for i in range(width):
    if maze[1][i] == cell:
        maze[0][i] = cell
        break

# Create the exit
for i in range(width - 1, 0, -1):
    if maze[height - 2][i] == cell:
        maze[height - 1][i] = cell
        break

# Display the completed maze
print("Welcome to the Random Maze Generator!")
print()

for row in maze:
    for block in row:
        if block == wall:
            print("██", end="")
        else:
            print("  ", end="")

    print()