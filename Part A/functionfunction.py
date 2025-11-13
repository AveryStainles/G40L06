def add_num(increment: float, all_nums: list[int]):
    def add_inc(nums: list[int]):
        return [num+increment for num in nums]
    
    return add_inc(all_nums)

def mult_num(multiply: float, all_nums: list[int]):
    def mult_vals(nums: list[int]):
        return [num*multiply for num in nums]
    
    return mult_vals(all_nums)


# Additions
def add_2(nums: list[int]) -> list[int]:
    return [num+2 for num in nums]


def add_3(nums: list[int]) -> list[int]:
    return add_num(3, nums)


def add5_25(nums: list[int]) -> list[int]:
    return add_num(5.25, nums)


def add_42(nums: list[int]) -> list[int]:
    return add_num(42, nums)


# Multiplications
def mult_2(nums: list[int]) -> list[int]:
    return mult_num(2, nums)


def mult_3(nums: list[int]) -> list[int]:
    return mult_num(3, nums)


def mult5_25(nums: list[int]) -> list[int]:
    return mult_num(5.25, nums)


def mult_42(nums: list[int]) -> list[int]:
    return mult_num(42, nums)



my_nums = [1, 5, 23, 2]
print(add_2(my_nums))
print(add_3(my_nums))
print(add5_25(my_nums))
print(add_42(my_nums))

print(mult_2(my_nums))
print(mult_3(my_nums))
print(mult5_25(my_nums))
print(mult_42(my_nums))
