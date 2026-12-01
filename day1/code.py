nums = {}

with open("numbers.txt", "r") as file:
    for num in file:
        num = int(num.strip(" \n"))
        if num not in nums:
            nums[num] = 0
        nums[num] += 1


# three most common
nums = list(sorted(nums, key=lambda n: nums[n], reverse=True))

# three least common
nums = list(sorted(nums, key=lambda n: nums[n]))

ans = nums[0]*nums[1]*nums[2]
print(ans)
