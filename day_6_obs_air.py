import collections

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
    # Construct the vertices fr5om the data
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

if __name__ == "__main__":
    main()