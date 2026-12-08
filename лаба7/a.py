
# Дейкстра с кучей
import heapq

INF = 10**6
N, start, end = map(int, input().split())

graph = {i: {} for i in range(1, N+1)}

for i in range(1, N+1):
    weights = list(map(int, input().split()))
    for j, w in enumerate(weights):
        if w != -1:
            graph[i][j+1] = w

pq = []
dist = {node: INF for node in graph}
dist[start] = 0

heapq.heappush(pq, (0, start))  # в куче храним пару: (расстояние, номер вершины)

while pq:
    cur_dist, cur_vertex = heapq.heappop(pq)

    if cur_vertex == end:
        break

    if cur_dist > dist[cur_vertex]:
        continue

    for neighbor, weight in graph[cur_vertex].items():
        d = cur_dist + weight
        if d < dist[neighbor]:
            dist[neighbor] = d
            heapq.heappush(pq, (d, neighbor))

if dist[end] == INF:
    print(-1)
else:
    print(dist[end])
