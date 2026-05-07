INF = 9999999

# No. of vertices: 
N = 5

# Initialize Matrix:
G = [
    [0, 9, 75,  0,  0],
    [9, 0, 95, 19, 42],
    [75, 95, 0, 51, 66],
    [0, 19, 51,  0, 31],
    [0, 42, 66, 31,  0]
]

# List of selected verticers from the graph
selected_nodes = [False]*N

# Selecting a start node:
selected_nodes[0] = True

# Counter to maintain the count of edges:
count = 0

print("Edge  : Weight")
# Iterate through all of the edges:
while count < N-1:
    minimum = INF

# considering source and destination as 0
    a = 0
    b = 0

    for m in range(N):
        if selected_nodes[m]:
            for n in range(N):
                if(not selected_nodes[n] and G[m][n]):
                    if minimum > G[m][n]:
                        minimum = G[m][n]
                        a = m
                        b = n
    print(f"{a} - {b} : {G[a][b]} ")
    selected_nodes[b] = True 
    count += 1


print("No of edges: ",count)
print("total edge weight of MST: ",minimum)

