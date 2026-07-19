# List
empty_list = []
nums = [1, 2, 3, 4, 5, 5, 5, 4, 5]
shopping_list = ['apple', 'kiwi', 'mango', 'pineapple']
user_items = ['Abe', 100, True]

print(len(empty_list))
print(len(nums))
print(len(shopping_list))
print(len(user_items))
print("========================")
print(nums[2])
print(shopping_list[-1])

print(nums[2:4])

skills = ['Python', 'Power Bi']
empty_list.extend (skills)

empty_list.append('SQL')
empty_list.append('Excel')
print(empty_list)


print('======== Tuples =============')
tup1 = (1,)
tup2 = (1,"abe", 3, [])
print(tup1)

tup2[3].append('Quinn')
print(tup2)

values = [35, 74, 663, 89, 98]

def min_and_max(args):
    """"
    Input: list or tuple
    Return tuple (int, int)
    """
    min = sorted(args)[0]
    max = sorted(args)[-1]
    return (min, max)

# Tuple Unpacking
min_value, max_value = min_and_max(values)
print(min_value)
print(max_value)

items = min_and_max(values)
print(items)
values_list = list(items)
print(values_list)

print(tuple(nums))

print(set(nums))