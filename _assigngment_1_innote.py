import math


def idw(grid):
    
    # Return an empty list if the input grid is empty
    if not grid or not grid[0]:
        return []

    rows = len(grid)
    colus = len(grid[0])

    # Create a new 2D grid of the same dimensions to store the result
    new_grid = []
    for i in range(rows):
        new_grid.append([0] * colus)

    # Iterate over every cell (i, j) in the grid
    for i in range(rows):
        for j in range(colus):
            # Interpolate missing values represented as None
            if grid[i][j] is None:
                weighted_sum = 0
                weight_total = 0

                # Compare cell (i, j) against all other cells (k, l) in the grid
                for k in range(rows):
                    for l in range(colus):
                        # Skip unknown cells since only known values are used
                        if grid[k][l] is None:
                            continue

                        # Compute Euclidean distance between (i, j) and (k, l)
                        distance = math.sqrt((i - k) ** 2 + (j - l) ** 2)

                        # Calculated inverse-distance weight with power parameter p = 2
                        weight = 1 / (distance**2)

                        # Accumulated weighted known value and total weight
                        weighted_sum += weight * grid[k][l]
                        weight_total += weight

                # Assigned interpolated value if known points were found, else keep None
                if weight_total > 0:
                    new_grid[i][j] = weighted_sum / weight_total
                else:
                    new_grid[i][j] = None
            else:
                # Copy known values directly into the new grid
                new_grid[i][j] = grid[i][j]

    return new_grid

