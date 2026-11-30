"""Educational Banker's algorithm safety check (no external dependencies)."""

def safety_sequence(allocation, maximum, available):
    n, m = len(allocation), len(available)
    if len(maximum) != n or any(len(row) != m for row in allocation + maximum):
        raise ValueError("Inconsistent matrix dimensions")
    if any(x < 0 for row in allocation + maximum + [available] for x in row):
        raise ValueError("Resources must be nonnegative")
    need = [[maximum[i][j] - allocation[i][j] for j in range(m)] for i in range(n)]
    if any(x < 0 for row in need for x in row):
        raise ValueError("Allocation exceeds maximum")
    work = available[:]
    remaining = set(range(n))
    sequence = []
    while remaining:
        eligible = next((i for i in sorted(remaining)
                         if all(need[i][j] <= work[j] for j in range(m))), None)
        if eligible is None:
            return None
        remaining.remove(eligible)
        sequence.append(eligible)
        work = [work[j] + allocation[eligible][j] for j in range(m)]
    return sequence

if __name__ == "__main__":
    print(safety_sequence([[1], [1]], [[2], [3]], [1]))
