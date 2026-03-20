def second_largest(nums):
    if len(nums) < 2:
        return None

    largest = second = 0

    for num in nums:
        if num > largest:
            second = largest
            largest = num
        elif largest > num > second:
            second = num

    return second if second != 0 else None


numbers = [10, 45, 23, 89, 67]
result = second_largest(numbers)

if result is not None:
    print("Second largest element:", result)
else:
    print("No second largest element found.")

