import random

# rand_list =

# list_comprehension_below_10 =

# list_comprehension_below_10 =

rand_list = [random.randint(1, 20) for _ in range(10)]

list_comprehension_below_10 = [n for n in rand_list if n < 10]

list_comprehension_below_10_filter = list(filter(lambda n: n < 10, rand_list))

assert list_comprehension_below_10 == list_comprehension_below_10_filter

print(rand_list)
print(list_comprehension_below_10)
print(list_comprehension_below_10_filter)
