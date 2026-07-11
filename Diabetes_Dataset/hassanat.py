
def hassanat_distance(x, y):
    dist = 0.0

    for xi, yi in zip(x, y):
        mn = min(xi, yi)
        mx = max(xi, yi)

        if mn >= 0:
            d = 1 - ((1 + mn) / (1 + mx))
        else:
            d = 1 - ((1 + mn + abs(mn)) /
                     (1 + mx + abs(mn)))

        dist += d

    return dist