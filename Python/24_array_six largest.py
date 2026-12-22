"""Array VI - Largest Number"""
def largest_number(nums):
    from functools import cmp_to_key
    def compare(x, y):
        if x + y > y + x:
            return -1
        elif x + y < y + x:
            return 1
        else:
            return 0
    nums_str = list(map(str, nums))
    nums_str.sort(key=cmp_to_key(compare))
    largest = ''.join(nums_str)
    return '0' if largest[0] == '0' else largest