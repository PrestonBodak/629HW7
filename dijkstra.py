import math

class Node:
    def __init__(self, name, dist):
        self.name = name
        self.dist = dist
        self.edges = []

class Edge:
    def __init__(self, weight, a, b):
        self.weight = weight
        self.a = a
        self.b = b

#For each edge, assign it to the edges list of each node that is within it
def initNodes(vertices, edges):
    for e in edges:
        for v in vertices:
            if e.a.name == v.name or e.b.name == v.name:
                v.edges.append(e)

#Given a list of vertices, return the node with the smallest dist and
#a new list without that node
def minNode(vertices):
    minNode = vertices[0]
    mindex = 0
    for i in range(0, len(vertices)):
        if vertices[i].dist < minNode.dist:
            minNode = vertices[i]
            mindex = i
    return minNode, vertices[0:mindex]+vertices[mindex+1:]

allVertices = [Node("1", 0)]

for i in range(2, 23):
    allVertices.append(Node("{}".format(i), math.inf))

allEdges = []
allEdges.append(Edge(1, allVertices[0], allVertices[10])) #1 to 11
allEdges.append(Edge(1, allVertices[0], allVertices[1])) #1 to 2
allEdges.append(Edge(1, allVertices[1], allVertices[2])) # 2 to 3
allEdges.append(Edge(2, allVertices[2], allVertices[7])) #3 to 8
allEdges.append(Edge(1, allVertices[1], allVertices[20])) #2 to 21
allEdges.append(Edge(1, allVertices[7], allVertices[8])) #8 to 9
allEdges.append(Edge(2, allVertices[8], allVertices[18])) #9 to 19
allEdges.append(Edge(2, allVertices[18], allVertices[17])) #19 to 18
allEdges.append(Edge(2, allVertices[17], allVertices[16])) #18 to 17
allEdges.append(Edge(2, allVertices[16], allVertices[15])) #17 to 16
allEdges.append(Edge(1, allVertices[15], allVertices[13])) #16 to 14
allEdges.append(Edge(1, allVertices[13], allVertices[14])) #14 to 15
allEdges.append(Edge(1, allVertices[13], allVertices[19])) #14 to 20
allEdges.append(Edge(2, allVertices[19], allVertices[20])) #20 to 21
allEdges.append(Edge(1, allVertices[19], allVertices[21])) #20 to 22
allEdges.append(Edge(2, allVertices[21], allVertices[20])) #22 to 21
allEdges.append(Edge(1, allVertices[21], allVertices[4])) #22 to 5
allEdges.append(Edge(1, allVertices[4], allVertices[6])) #5 to 7
allEdges.append(Edge(2, allVertices[4], allVertices[5])) #5 to 6
allEdges.append(Edge(1, allVertices[5], allVertices[6])) #6 to 7
allEdges.append(Edge(1, allVertices[4], allVertices[3])) #5 to 4
allEdges.append(Edge(1, allVertices[6], allVertices[7])) #7 to 8
allEdges.append(Edge(1, allVertices[3], allVertices[2])) #4 to 3
allEdges.append(Edge(1, allVertices[20], allVertices[12])) #21 to 13
allEdges.append(Edge(2, allVertices[12], allVertices[13])) #13 to 14
allEdges.append(Edge(2, allVertices[12], allVertices[11])) #13 to 12
allEdges.append(Edge(2, allVertices[11], allVertices[10])) #12 to 11
allEdges.append(Edge(1, allVertices[10], allVertices[16])) #11 to 17
allEdges.append(Edge(1, allVertices[10], allVertices[9])) #11 to 10
allEdges.append(Edge(1, allVertices[9], allVertices[8])) #10 to 9
allEdges.append(Edge(1, allVertices[9], allVertices[17])) #10 to 9

initNodes(allVertices, allEdges)

out = []

while len(allVertices) != 0:
    newMin, newList = minNode(allVertices)
    allVertices = newList

    #Append minimum to finalized list
    out.append(newMin)

    for e in newMin.edges:
        neighbor = 0

        #Extract neighbor from edge (the node that is not the minimum)
        if e.a.name == newMin.name:
            neighbor = e.b
        else:
            neighbor = e.a

        if newMin.dist + e.weight < neighbor.dist:
            #Relax neighbor
            neighbor.dist = newMin.dist + e.weight

for v in out:
    print("Node {} : Dist {}".format(v.name, v.dist))
