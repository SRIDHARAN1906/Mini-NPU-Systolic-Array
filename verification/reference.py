"""Generate 4x4 matrix test vectors using unbounded Python integers."""
import json
from random import Random


def multiply(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4))
             for j in range(4)] for i in range(4)]


def cases():
    rng = Random(1906)
    a = [list(range(i, i + 4)) for i in range(0, 16, 4)]
    identity = [[int(i == j) for j in range(4)] for i in range(4)]
    zero = [[0] * 4 for _ in range(4)]
    yield "identity", a, identity, a
    yield "zero", a, zero, zero
    yield "reverse_columns", a, identity[::-1], [row[::-1] for row in a]
    ones = [[1] * 4 for _ in range(4)]
    yield "row_sums", a, ones, [[sum(row)] * 4 for row in a]
    for n in range(8):
        left, right = [[[rng.randrange(8) for _ in range(4)] for _ in range(4)]
                       for _ in range(2)]
        yield f"random_{n}", left, right, None


if __name__ == "__main__":
    for name, a, b, known in cases():
        result = multiply(a, b)
        if known is not None and result != known:
            raise AssertionError(name)
        print(json.dumps(dict(case=name, a=a, b=b, expected=result)))
