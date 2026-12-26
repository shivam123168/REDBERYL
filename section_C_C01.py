def breach_runs(values, threshold, min_length):
    if min_length <= 0:
        raise ValueError("min_length must be positive")

    result = []
    start = None

    for index, value in enumerate(values):
        if value > threshold:
            if start is None:
                start = index
        else:
            if start is not None:
                if index - start >= min_length:
                    result.append((start, index - 1))
                start = None

    if start is not None and len(values) - start >= min_length:
        result.append((start, len(values) - 1))

    return result

result=breach_runs([4,9,10,5,8,8,3,7,11,12],7,2)

print(result)

# the time complexcity of this code is O(n)
# the 