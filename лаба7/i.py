
n, m = map(int, input().split())

INF = float('inf')

dist = [[INF] * n for _ in range(n)]

for i in range(n):
    dist[i][i] = 0

for i in range(m):
    a, b, w = map(int, input().split())
    a -= 1
    b -= 1

    dist[a][b] = w
    dist[b][a] = w

# Алгоритм Флойда — Уоршелла
for k in range(n):
    for i in range(n):
        for j in range(n):
            dist[i][j] = min(
                dist[i][j],
                dist[i][k] + dist[k][j]
            )

min_dist = INF
answer = 1

for i in range(n):
    max_dist = max(dist[i])

    if max_dist < min_dist:
        min_dist = max_dist
        answer = i + 1

print(answer)
