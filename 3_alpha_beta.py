def alpha_beta(node, depth, alpha, beta, player):
    if depth == 0 or type(node) != list:
        return node

    if player:
        best = -float("inf")
        for c in node:
            value = alpha_beta(c, depth - 1, alpha, beta, False)

            if value > best:
                best = value
            if best > alpha:
                alpha = best
            if alpha >= beta:
                break

    else:
        best = float("inf")
        for c in node:
            value = alpha_beta(c, depth - 1, alpha, beta, True)
            if value < best:
                best = value
            if best < beta:
                beta = best
            if alpha >= beta:
                break
    return best


def build_tree(depth):
    if depth == 0:
        return int(input("enter element: "))
    left = build_tree(depth - 1)
    right = build_tree(depth - 1)

    return [left, right]

depth = int(input("Enter tree depth: "))

tree = build_tree(depth)

ans = alpha_beta(tree, depth, -float("inf"), float("inf"), True)

print("Optimal answer:", ans)