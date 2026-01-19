import cv2
import numpy as np



canvas = np.zeros((300, 300, 3), np.uint8) * 255
pts = np.array([[50,130], [260,130], [90,250], [155,55], [220, 250]], np.int32)
img = cv2.polylines(canvas, [pts], True, (0,0,255), 5)
cv2.imshow('five', img)
cv2.waitKey()
cv2.destroyAllWindows()






######################################################

    # 创建决策变量
    # 1. 边选择变量x_ij(二进制)
    x = {}
    for i in range(n):
        for j in range(n):
            if i != j:
                x[i, j] = LpVariable(f"x_{i}_{j}", cat="Binary")

    # 2. 节点顺序变量 u_i (连续，用于消除子回路)
    u= {}
    for i in range(1, n):
        u[i] = LpVariable(f"u_{i}", lowBound=1, upBound=n-1, cat="Continuous")

    # 目标函数：最小化总距离
    prob += lpSum(dist_matrix[i][j] * x[i][j] for i in range(n) for j in range(n) if i!=j)

    # 约束条件
    # 1. 每个节点出度为1
    for i in range(n):
        prob += lpSum(x[i][j] for j in range(n) if i!=j) == 1, f"out_deg_{i}"

    # 2. 每个节点入读为1
    for j in range(n):
        prob += lpSum(x[i][j] for i in range(n) if i!=j) == 1, f"in_deg_{j}"

    # 3. MTZ约束：消除子回路（对非起点节点）
    for i in range(1, n):
        for j in range(1, n):
            if i != j:
                prob += u[i] - u[j] + n * x[i, j] <= n-1, f"MTZ_{i}_{j}"

    # 求解问题
    prob.solve(PULP_CBC_CMD(msg=False))

    # 结果分析
    if prob.status == 1:   # 检查是否找到最优解
        # 提取路径
        path = [0]  # 从起点0开始
        current = 0
        for _ in range(n-1):
            for j in range(n):
                if j != current and value(x[current, j]) == 1:
                    path.append(j)
                    current = j
                    break
        path.append(0)
        return value(porb.objective), path  # opt_distance, opt_path
    else:
        return None



# dijlstra算法代码实现

import heapq

def dijkstra(graph, start):
    dist = {node:float('inf') for node in graph}
    dist[start] = 0
    heap = [(0, start)]
    # 记录路径：prev[node] = 前驱节点
    prev = {node: None for node in graph}

    while heap:
        cur_dist, cur = heapq.heappop(heap)
        if cur_dist > dist[cur]:
            continue   # 跳过无效节点

        for neighbor, weight in graph[cur].items():
            new_dist = cur_dist + weight
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                prev[neighbor] = cur   # 更新路径
                heapq.heappush(heap, (new_dist, neighbor))

    return dist, prev
