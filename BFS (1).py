# BFS: 
graph1 = {
    'A': ['B','C','E'],
    'B': ['A','D','E'],
    'C': ['A','F','G'],
    'D': ['B'],
    'E': ['A','B','D'],
    'F': ['C'],
    'G': ['C'],            
}

def bfs(graph1,initial):
    visited = []
    queue = [initial]

    while queue:
        node = queue.pop(0)

        if node not in visited:
            visited.append(node)
            neighbours = graph1[node]

            for neighbour in neighbours:

                if neighbour not in visited:
                    queue.append(neighbour)

    return visited

print(bfs(graph1, 'A'))


# DFS: 
def dfs(graph2,start,visited=None):
    if visited is None:
        visited = set()
        
    visited.add(start)
    print(start)

    for next in graph2[start] - visited:
        dfs(graph2, next, visited)

    return visited

graph2 = {'0': set(['1','2']),
         '1': set(['0','3','4']),   
         '2': set(['0']),   
         '3': set(['1']),   
         '4': set(['2','3']),   
}

dfs(graph2,'0')