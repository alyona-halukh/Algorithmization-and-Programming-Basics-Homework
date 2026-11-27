def lower_bound(arr: list[int], target: int) -> int:
    left, right = 0, len(arr)
    while left < right:
        mid = left + (right - left) // 2
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid
    return left


def upper_bound(arr: list[int], target: int) -> int:
    left, right = 0, len(arr)
    while left < right:
        mid = left + (right - left) // 2
        if arr[mid] <= target:
            left = mid + 1
        else:
            right = mid
    return left


def count_occurrences(arr: list[int], target: int) -> int:
    return upper_bound(arr, target) - lower_bound(arr, target)


if __name__ == "__main__":
    arr = [1, 2, 4, 4, 4, 5, 6, 8, 9]
    target = 4
    print(f"Кількість входжень: {count_occurrences(arr, target)}")