from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        def build_graph(m, pairs, pairs_to_nodes):
            nodes = [[1] for i in range(m)]
            in_deg = [0] * m

            for x, y in pairs:
                u = pairs_to_nodes[x]
                v = pairs_to_nodes[y]
                nodes[u].append(v)
                in_deg[v] += 1

            for neight in nodes:
                neight[1:] = sorted(neight[1:])

            return nodes, in_deg

        def euler(graph, in_deg):
            cur_node = 0
            for i, e in enumerate(graph):
                if (len(e) - 1) - in_deg[i] == 1:
                    cur_node = i
                    break

            euler_path = []
            stack = [cur_node]

            while stack:
                cur_node = stack[-1]
                if graph[cur_node][0] < len(graph[cur_node]):
                    next_node = graph[cur_node][graph[cur_node][0]]
                    graph[cur_node][0] += 1
                    stack.append(next_node)
                else:
                    last = stack.pop()
                    if stack:
                        euler_path.append([stack[-1], last])

            return euler_path[::-1]

        n = len(pairs)
        flatmap = [node for pair in pairs for node in pair]
        unique = set(flatmap)
        m = len(unique)
        nodes = list(unique)

        # 0:11
        nodes_to_pairs = {u: v for u, v in enumerate(nodes)}
        # 11:0
        pairs_to_nodes = {v: u for u, v in enumerate(nodes)}

        graph, in_deg = build_graph(m, pairs, pairs_to_nodes)
        euler_path = euler(graph, in_deg)
        result = map(
            lambda x: [nodes_to_pairs[x[0]], nodes_to_pairs[x[1]]],
            euler_path,
        )
        return list(result)
