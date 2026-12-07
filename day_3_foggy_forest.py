import data

# 1 Square
DATA_1 = """#...#
.....
.....
.....
#...#"""

DATA_2 = """#.###
.##.#
##.##
.#.#.
.##.#"""

# 2 Squares
DATA_3 = """#..#
.##.
.##.
#..#"""

DATA_4 = """.##..
.##.#
.....
#.##.
..##."""

# 5 Squares
DATA_5 = """#.#.#
.....
#.#.#
.....
#.#.#"""

# 30 Squares
DATA_6 = """#####
#####
#####
#####
#####"""

# 1 Square
DATA_7 = """.#...
....#
.....
#....
...#."""

DATA_8 = """..#..
.....
#...#
.....
..#.."""

DATA_9 = """....#..
.......
#......
.......
......#
.......
..#...."""

# 6 SQUARES

DATA_10 = """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#"""

DATA_11 = """..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""

# 5 SQUARES

DATA_12 = """#.###
.##.#
##.##
.#.#.
.##.#"""

# 196 SQUARES

DATA_13 = """#######
#######
#######
#######
#######
#######
#######"""

def interpret_data(raw_data):
    lines = raw_data.splitlines()
    # Each item is a list, for each row
    # Each row is a list of indexes (column indexes) for each "#"
    data = [[] for _ in range(len(lines))]
    for r, row in enumerate(lines):
        for i, c in enumerate(row):
            if c == "#":
                data[r].append(i)
    return data

def get_squares(data):
    data = interpret_data(data)
    # Uses interpreted data from interpret_data()
    square_count = 0
    for rn, row in enumerate(data):
        if not row or rn == len(data) - 1:
            # Ignore empty rows and last rows
            continue

        for cn, col in enumerate(row):
            if cn == len(row) - 1:
                # Ignore the last # in a row
                continue

            # Could avoid using a slice to optimise time/mem, but
            # leaving here for readability
            for rem_col in row[cn + 1:]:
                # Get a square len and check the other points exist
                square_len = rem_col - col
                new_rn = rn + square_len
                if new_rn < len(data) and col in data[new_rn] and rem_col in data[new_rn]:
                    print(f"Found square: {rn}, {col} to {new_rn}, {rem_col}")
                    square_count += 1        

    return square_count

class Vertex:
    def __init__(self, r, c):
        self.r = r
        self.c = c
        self.children = []

def interpret_squares(data):
    lines = data.splitlines()
    grid = []
    vertices = []

    for rn, row in enumerate(lines):
        grid.append([None for _ in range(len(row))])
        for cn, char in enumerate(row):
            if char == "#":
                new_vertex = Vertex(rn, cn)
                grid[rn][cn] = new_vertex
                # This could be made more efficient... but it does cut
                # unnecessary row searching
                for v in vertices:
                    if v.r <= rn and v.c < cn:
                        v.children.append(new_vertex)
                vertices.append(new_vertex)

    return grid, vertices


def get_rotated_squares(data):
    # Each vertex - consider points to the right and below
    # Get a vector to said new point
    # Use the vector to determine the two other points and check if they exist
    
    # Could this be a tree? - i.e. grid rotated 45 deg for faster searching, probably overkill for this
    # cba...
    # O(2n) solution ?
    # - create classes for each vertex as a forward pass in a grid of None and class_Vertex
    # - backward pass through the grid, update each class_Vertex with more children to check
    # - for each Vertex, check each child to make a potential rotated square
    grid, vertices = interpret_squares(data)
    square_count = 0
    for v in vertices:
        # Get a vector for each child
        # Then check if there is vertex at each variation of the vector
        for c in v.children:
            # Vectors will be positive in grid coords
            vec_r = c.r - v.r
            vec_c = c.c - v.c
            # Check for new vertices a and b
            new_vert_a_r = v.r + vec_c
            new_vert_a_c = v.c - vec_r

            new_vert_b_r = c.r + vec_c
            new_vert_b_c = c.c - vec_r
            if (
                0 <= new_vert_a_r < len(grid) and 
                0 <= new_vert_a_c < len(grid[0]) and 
                0 <= new_vert_b_r < len(grid) and 
                0 <= new_vert_b_c < len(grid[0]) and 
                grid[new_vert_a_r][new_vert_a_c] is not None and 
                grid[new_vert_b_r][new_vert_b_c] is not None
            ):
                square_count += 1
                print(f"Found square for: {v.r} {v.c}")

    return square_count


def main():
    print(get_rotated_squares(data.DAY_3_DATA))

if __name__ == "__main__":
    main()