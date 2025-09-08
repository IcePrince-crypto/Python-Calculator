user_input = input ("Enter two or three numbers:")
user_input2 = input ("Enter the math expression (i.e. addition, subtraction, multiplication, division, exponents)")
user_input2 = user_input2.strip().lower()

numbers = user_input.replace(",", " ").split() # in case the user enters numbers like this "4 5 7" or " 4, 8"
numbers = [float(num) for num in numbers]  # Converts all to float

operations = {
    "addition": sum,
    "subtraction": lambda nums: nums[0] - nums[1] if len(nums) == 2 else nums[0] - nums[1] - nums[2],
    "multiplication": lambda nums: nums [0] * nums[1] if len(nums) == 2 else nums [0] * nums[1] * nums[2],
    "division": lambda nums: nums [0] / nums[1] if len(nums) == 2 else nums [0] / nums[1] / nums[2],
    "exponents": lambda nums: nums [0] ** nums[1] if len(nums) == 2 else nums [0] ** nums[1] ** nums[2]
}

result = operations[user_input2](numbers)
print(result)