import collections

import data

# "X is at 123,456"
# "Y is -2,+8 from X" : 121,464
# "Z is between X and Y": 122, 460

# So it's a dependency tree
# Nodes will be absolute locations (do these first)
# Then relative locations

EXAMPLE_DATA = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

SHOVEL = "SHOVEL"

class Node:
    def __init__(self, id:int):
        self.id = id
        self.x = None
        self.y = None
        self.diff_x = None
        self.diff_y = None
        self.children = [] # This provides for which nodes
        self.parents  = [] # This requires information from which nodes

def read_data_get_nodes(data:str):
    nodes = dict()
    parents = list()
    for line in data.splitlines():
        if "is at" in line:
            # A is at 10606,13707
            line_split = line.split(" is at ")
            id = line_split[0]

            line_split = line_split[1].split(",")
            x = int(line_split[0])
            y = int(line_split[1])
            
            print(f"Creating/Updating parent node {id} @ {x}, {y}")
            if id in nodes:
                new_node = nodes[id]
            else:
                new_node = Node(id)
                nodes[id] = new_node

            new_node.x = x
            new_node.y = y

            parents.append(id)

        elif "from" in line:
            # B is +17,-161 from A
            line_split = line.split(" is ")
            id = line_split[0]

            line_split = line_split[1].split(" from ")
            parent = line_split[1]

            line_split = line_split[0].split(",")
            diff_x = int(line_split[0])
            diff_y = int(line_split[1])

            print(f"Creating/Updating child node {id} from parent {parent} diffs: {diff_x}, {diff_y}")
            if id in nodes:
                new_node = nodes[id]
            else:
                new_node = Node(id)
                nodes[id] = new_node
            new_node.diff_x = diff_x
            new_node.diff_y = diff_y
            new_node.parents.append(parent)

            print(f"Creating/Updating the parent {parent} to have child {id}")
            if parent in nodes:
                parent_node = nodes[parent]
            else:
                parent_node = Node(parent)
                nodes[parent] = parent_node
            parent_node.children.append(id)

        else:
            # "Z is between X and Y": 122, 460
            line_split = line.split(" is between ")
            id = line_split[0]

            line_split = line_split[1].split(" and ")
            parent_a = line_split[0]
            parent_b = line_split[1]

            print(f"Creating/Updating node {id} to be between {parent_a} and {parent_b}")
            if id in nodes:
                new_node = nodes[id]
            else:
                new_node = Node(id)
                nodes[id] = new_node
            new_node.parents.append(parent_a)
            new_node.parents.append(parent_b)

            for p in (parent_a, parent_b):
                print(f"Creating/Updating the parent {p} to have child {id}")
                if p in nodes:
                    parent_node = nodes[p]
                else:
                    parent_node = Node(p)
                    nodes[p] = parent_node
                parent_node.children.append(id)

    return nodes, parents


def get_shovel(nodes):    
    to_do = collections.deque()

    # We could do a dependency tree analysis?
    # Work our way up from SHOVEL and go through all parents creating a queue
    queue_creation = collections.deque()
    queue_creation.append(SHOVEL)
    while queue_creation:
        node: Node = nodes[queue_creation.popleft()]

        to_do.append(node.id)

        for p in node.parents:
            queue_creation.append(p)

    while to_do:
        node: Node = nodes[to_do.pop()]
        # If we don't need to do anything (got x and y), great!
        if node.x and node.y:
            continue

        print(f"Handling node {node.id}")

        # If we can figure this node out, great
        done = False
        if len(node.parents) == 1:
            p = nodes[node.parents[0]]
            if p.x and p.y:
                node.x = p.x + node.diff_x
                node.y = p.y + node.diff_y
                done = True
        elif len(node.parents) == 2:
            pa = nodes[node.parents[0]]
            pb = nodes[node.parents[1]]
            if pa.x and pa.y and pb.x and pb.y:
                node.x = int((pa.x + pb.x)/2)
                node.y = int((pa.y + pb.y)/2)
                done = True
        else:
            print(f"Error with node: {node.id}: {node.__dict__}")
            raise Exception(node)

        # This does mean we cycle through the whole to_do queue... 
        if not done:
            print(f"Inefficiency with node {node.id}")
            to_do.appendleft(node.id)

    return nodes[SHOVEL]

def main():
    # Read through all instructions
    # Each node should have:
    # - id
    # - co-ords
    # - parents
    # - dependencies
    nodes, _ = read_data_get_nodes(data.DAY_7_DATA)

    shovel_node = get_shovel(nodes)
    print(f"Shovel @ {shovel_node.x},{shovel_node.y}")
    

if __name__ == "__main__":
    main()