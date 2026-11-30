def solution(nums):
    choice = set(nums)
    if len(choice) >= len(nums) // 2:
        return len(nums) // 2
    else:
        return len(choice)