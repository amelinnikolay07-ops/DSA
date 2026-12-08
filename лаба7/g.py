
N = int(input())

dist = []
for i in range(N):
    dist.append(list(map(int, input().split())))

# Алгоритм Флойда — Уоршелла
for k in range(N):
    for i in range(N):
        for j in range(N):
            if dist[i][j] > dist[i][k] + dist[k][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

# Проверяем отрицательные циклы
has_cycle = False

for i in range(N):
    if dist[i][i] < 0:
        has_cycle = True
        break

if has_cycle:
    print(-1)
else:
    min_dist = float('inf')

    for i in range(N):
        for j in range(N):
            if i != j and dist[i][j] < min_dist:
                min_dist = dist[i][j]

    print(min_dist)
