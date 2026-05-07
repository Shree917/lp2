import queue as Q

# Heuristic values (h(n))
dict_hn = {
    'Arad':336,'Bucharest':0,'Craiova':160,'Drobeta':242,'Eforie':161,
    'Fagaras':176,'Giurgiu':77,'Hirsova':151,'Iasi':226,'Lugoj':244,
    'Mehadia':241,'Neamt':234,'Oradea':380,'Pitesti':100,'Rimnicu':193,
    'Sibiu':253,'Timisoara':329,'Urziceni':80,'Vaslui':199,'Zerind':374
}

# Graph with costs (g(n))
dict_gn = {
    'Arad':{'Zerind':75,'Timisoara':118,'Sibiu':140},
    'Bucharest':{'Urziceni':85,'Giurgiu':90,'Pitesti':101,'Fagaras':211},
    'Craiova':{'Drobeta':120,'Pitesti':138,'Rimnicu':146},
    'Drobeta':{'Mehadia':75,'Craiova':120},
    'Eforie':{'Hirsova':86},
    'Fagaras':{'Sibiu':99,'Bucharest':211},
    'Giurgiu':{'Bucharest':90},
    'Hirsova':{'Eforie':86,'Urziceni':98},
    'Iasi':{'Neamt':87,'Vaslui':92},
    'Lugoj':{'Mehadia':70,'Timisoara':111},
    'Mehadia':{'Lugoj':70,'Drobeta':75},
    'Neamt':{'Iasi':87},
    'Oradea':{'Zerind':71,'Sibiu':151},
    'Pitesti':{'Rimnicu':97,'Bucharest':101,'Craiova':138},
    'Rimnicu':{'Sibiu':80,'Pitesti':97,'Craiova':146},
    'Sibiu':{'Rimnicu':80,'Fagaras':99,'Arad':140,'Oradea':151},
    'Timisoara':{'Lugoj':111,'Arad':118},
    'Urziceni':{'Bucharest':85,'Hirsova':98,'Vaslui':142},
    'Vaslui':{'Iasi':92,'Urziceni':142},
    'Zerind':{'Oradea':71,'Arad':75}
}

start = 'Arad'
goal = 'Bucharest'

def get_fn(path):
    cities = path.split('->')

    gn = 0
    for i in range(len(cities)-1):
        gn += dict_gn[cities[i]][cities[i+1]]
    
    hn = dict_hn[cities[-1]]

    return gn + hn 

def a_star():
    pq = Q.PriorityQueue()

    pq.put((get_fn(start),start))
    visited = set()

    while not pq.empty():
        (cost, path) = pq.get()

        current = path.split('->')[-1]

        if current == goal:
            print("path: ",path)
            print("cost: ",cost)
            return

        if current in visited:
            continue

        visited.add(current)

        for each_neighbour in dict_gn[current]:
            new_path = path + '->' + each_neighbour
            pq.put((get_fn(new_path),new_path))

a_star()
    