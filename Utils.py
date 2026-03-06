def rec_bl(arr, val, low, high):
    if low > high:
        return low
    mid = (low + high) // 2
    if arr[mid][0] == val:
        return mid + 1
    elif arr[mid][0] > val:
        return rec_bl(arr, val, low, mid - 1)
    else:
        return rec_bl(arr, val, mid + 1, high)


def bin_limits(arr, val):
    return rec_bl(arr, val, 0, len(arr) - 1)
