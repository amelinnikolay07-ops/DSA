
n = int(input())
start, end = map(int, input().split())
r = int(input())

graph = [[] for _ in range(n + 1)]

for i in range(r):
    a, departure, b, arrival = map(int, input().split())
    graph[a].append((b, departure, arrival))

dist = [float('inf')] * (n + 1)
visited = [False] * (n + 1)

dist[start] = 0

for i in range(n):
    min_dist = float('inf')
    min_index = -1

    for j in range(1, n + 1):
        if not visited[j] and dist[j] < min_dist:
            min_dist = dist[j]
            min_index = j

    if min_index == -1:
        break

    visited[min_index] = True

    for neighbor, departure, arrival in graph[min_index]:
        if departure >= dist[min_index]:
            if arrival < dist[neighbor]:
                dist[neighbor] = arrival

if dist[end] == float('inf'):
    print(-1)
else:
    print(dist[end])
