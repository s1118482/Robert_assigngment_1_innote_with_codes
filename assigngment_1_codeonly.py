import math
def idw(grid):

    rows = len(grid)
    colus = len(grid[0])
    new_grid = []

    for i in range(rows):
        new_grid.append([0] * colus)

    for i in range(rows):

        for j in range(colus):

            if grid[i][j] is None:
                weighted_sum = 0
                weight_total = 0

                for k in range(rows):
                    for l in range(colus):
                        if grid[k][l] is None:
                            continue
                        distance = math.sqrt((i - k)**2 + (j - l)**2)
                        weight = 1 / (distance ** 2)
                        weighted_sum += weight * grid[k][l]
                        weight_total += weight
                new_grid[i][j] = weighted_sum / weight_total
            else:

                new_grid[i][j] = grid[i][j]

    return new_grid
