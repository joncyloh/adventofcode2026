import collections
import math

import data

EXAMPLE_DATA = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

# Construct the grid - large square grid
# Figure out how to get to the "middle"
# Create an adjacency list?
# Corners (a type of vertex in this grid) only have two connections
# - Remove vertices with two or one connections
# - After their removal, these will be connected to other vertices with only two or one connection
# - So keep on removing them
# - Central vertex will be the last to remove, and only one to remove

"""
4--9--2--a--h
|  |  |  |  |
1--6--5--b--i
|  |  |  |  |
3--8--7--c--j
|  |  |  |  |
e--f--g--d--k
|  |  |  |  |
l--m--n--o--p
"""

"""
4--9--2--a--h
|  |  |  |  |
1--6--5--b--i
|  |  |  |  |
3--8--7--c--j
|  |  |  |  |
e--f--g--d--k
|  |  |  |  |
l--m--n--o--p
"""

def create_vertices(data: str):
    vertices = collections.defaultdict(set) # id: Connections

    for line in data.splitlines():
        i = line.split("-")[0]
        nbrs = line.split("-")[1]
        for nbr in nbrs.split(","):
            vertices[i].add(nbr)
            vertices[nbr].add(i)

    return vertices
            
def main():
    # Construct the vertices from the data
    # Keep track of vertices which have only two connections
    vertices = create_vertices(data.DAY_6_DATA) # id: Connections

    small_vertices = collections.deque(  
        [i for i in vertices if len(vertices[i]) <= 2] # Just the IDs
    )

    while small_vertices:
        i = small_vertices.popleft()

        for j in vertices[i]:
            # print(f"Removing {i} from {j}")
            vertices[j].discard(i)
            if j not in small_vertices:
                small_vertices.append(j)

    # The final i is the central vertex
    print(i)

    # Part 2:
    # 1 -> 11, 20
    # 2 -> 10, 22
    # 3 -> 12, 20
    # ..therefore:
    # 7 -> 12, 22
    # From my grid, what is co-ord of 2026?

    # ====================================================================
    # Plan:
    # Create the grid in arbitrary coords system
    # Record what r,c is 1, 2 and 3
    # vector 1->2 (A), 1->3 (B) and 1->2026 (C)
    # (A) = -18, +29
    # (B) = +9, +5
    # Calculate what vectors A' and B' are (equivalent vectors in my grid)
    # Get C' and express it in multiples of A' and B'
    # C' = a * A' + b * B', C = a * A + b * B
    # Location 1 + vector C == location of 2026
    # ====================================================================

    # Construct the grid:
    vertices = create_vertices(data.DAY_6_DATA) # id: Connections
    # vertices = create_vertices(EXAMPLE_DATA)
    square_len = round(math.sqrt(len(vertices)))
    grid = [list() for _ in range(square_len)]
    coords = dict()

    # Check your corners? - Cpt. Price
    corners = sorted([i for i in vertices if len(vertices[i]) <= 2])
    top_left_corner = corners[0]
    # BFS to get to 2 corners, then take the smallest ID of the two as top_right, next one as bottom left
    queue = collections.deque(((top_left_corner, tuple()),))
    seen = set()
    new_corners = []
    while queue:
        node, path = queue.popleft()
        if node in seen:
            continue
        seen.add(node)

        if node in corners and node != top_left_corner:
            new_corners.append((node, path))
            continue

        for nbr in vertices[node]:
            if nbr not in seen and nbr not in queue and not new_corners:
                new_path = path + (node, )
                print(f"adding {nbr}")
                queue.append((nbr, new_path))

    new_corners.sort()
    top_right_corner = new_corners[0][0]
    path_to_tr_corner = new_corners[0][1]

    for i, n in enumerate(path_to_tr_corner):
        grid[0].append(n)
        coords[n] = (0, i)
    grid[0].append(top_right_corner)
    coords[top_right_corner] = (0, square_len - 1)

    # With the first row written down, we loop through the remaining rows
    # new top left, new top right corners
    # get the shortest path from these (bfs again)
    curr_row = 0
    while curr_row < square_len - 1:
        for n in vertices[grid[curr_row][0]]:
            if n not in coords:
                new_top_left_corner = n

        for n in vertices[grid[curr_row][square_len - 1]]:
            if n not in coords:
                new_top_right_corner = n

        # Now we're working with the next row
        curr_row += 1

        # Don't backtrack to previous rows
        seen = {n for n in grid[curr_row]}
        queue = collections.deque([(new_top_left_corner, tuple())])
        while queue:
            node, path = queue.popleft()
            if node in seen:
                continue
            seen.add(node)

            if node == new_top_right_corner:
                break

            for nbr in vertices[node]:
                if vertices[node] not in seen:
                    new_path = path + (node, )
                    queue.append((nbr, new_path))

        for i, n in enumerate(path):
            grid[curr_row].append(n)
            coords[n] = (curr_row, i)  
        grid[curr_row].append(node)
        coords[node] = (curr_row, square_len - 1)

    # At this point the grid and coords should be done
    # A' and B' 
    # vector 1->2 (A), 1->3 (B) and 1->2026 (C)
    a_prime = (coords["2"][0] - coords["1"][0], coords["2"][1] - coords["1"][1])
    b_prime = (coords["3"][0] - coords["1"][0], coords["3"][1] - coords["1"][1])
    c_prime = (coords["2026"][0] - coords["1"][0], coords["2026"][1] - coords["1"][1])

    # AI tells me that using Cramer's rule will let me do this simultaneous eq programatically:
    determinant = (a_prime[0] * b_prime[1]) - (a_prime[1] * b_prime[0])
    a = ((c_prime[0] * b_prime[1]) - (c_prime[1] * b_prime[0])) / determinant
    b = ((a_prime[0] * c_prime[1]) - (a_prime[1] * c_prime[0])) / determinant

    # 1 is at 47,30
    # (A) = -18, +29
    # (B) = +9, +5
    C = (a * -18 + b * 9, a * 29 + b * 5)
    result = 47 + C[0], 30 + C[1]
    
    print(result)
    

if __name__ == "__main__":
    main()