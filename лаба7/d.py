
n = int(input())

price = list(map(int, input().split()))

m = int(input())

graph = [[] for _ in range(n)]

for i in range(m):
    a, b = map(int, input().split())
    a -= 1
    b -= 1

    graph[a].append(b)
    graph[b].append(a)

dist = [float('inf')] * n
visited = [False] * n

dist[0] = 0

for i in range(n):
    min_dist = float('inf')
    min_index = -1

    for j in range(n):
        if not visited[j] and dist[j] < min_dist:
            min_dist = dist[j]
            min_index = j

    if min_index == -1:
        break

    visited[min_index] = True

    for neighbor in graph[min_index]:
        new_dist = dist[min_index] + price[min_index]

        if new_dist < dist[neighbor]:
            dist[neighbor] = new_dist

if dist[n - 1] == float('inf'):
    print(-1)
else:
    print(dist[n - 1])
