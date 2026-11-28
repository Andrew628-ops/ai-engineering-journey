def subtract(a, b):
    result = []
    for x, y in zip(a, b):
        result.append(x - y)
    return result

def dot(a, b):
    total = 0
    for x, y in zip(a, b):
        total = total + x * y
    return total

def project(v, d):
    denominator = dot(d, d)
    if denominator == 0:
        raise ValueError("Direction must be nonzero")
    t = dot(v, d) / denominator
    # return [t, 2*t]
    return [t * d[0], t * d[1]]

def orthogonalize(a, b):
    projection = project(b, a)
    return subtract(b, projection)

print(orthogonalize([1, 0], [3, 2]))
new_b = orthogonalize([1, 1], [4, 6])
print(dot([1, 1], new_b))