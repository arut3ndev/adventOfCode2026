from collections import deque
import sys

def read_data_from_file(fileName: str) -> dict[int, set[int]]:
    neighbourGraph: dict[int, set[int]] = {}
    with open(fileName) as file:
        for record in file:
            [key, connections] = record.split('-')
            key = int(key) 
            connections = [int(x) for x in connections.split(',')]
            for connection in connections:
                if key not in neighbourGraph.keys():
                    neighbourGraph[key] = set()
                neighbourGraph[key].add(connection)
                if connection not in neighbourGraph.keys():
                    neighbourGraph[connection] = set()
                neighbourGraph[connection].add(key)
    return neighbourGraph

def calculateDistanceFromTheEdge(neighbourGraph: dict[int, set[int]]):
    queue: deque[int] = deque()
    distanceMap: dict[int, int] = dict()
    # initial run to find all edges and add them to the queue
    for bulb in neighbourGraph.keys():
        if len(neighbourGraph[bulb]) < 4:
            queue.append(bulb)
            distanceMap[bulb] = 0
    # now we iterate until all bulbs positions are calculated
    while len(queue) > 0:
        currBulb: int = queue.popleft()
        for nextBulb in neighbourGraph[currBulb]:
            if nextBulb not in distanceMap.keys():
                distanceMap[nextBulb] = distanceMap[currBulb] + 1
                queue.append(nextBulb)
    return distanceMap

def findTheCenterBulb(distanceMap: dict[int, int]):
    return sorted(distanceMap.items(), key = lambda item: item[1], reverse=True)[0][0]
        
if __name__ == '__main__':
    fileName: str = sys.argv[1]
    neighbourGraph: dict[int, set[int]] = read_data_from_file(fileName)
    distanceMap: dict[int, int] = calculateDistanceFromTheEdge(neighbourGraph)
    print(findTheCenterBulb(distanceMap))
