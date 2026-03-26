numbers = [2, 4, 6, 7, 9, 12, 15]

# Using filter and lambda
# Condition 1: n % 2 == 0 
# Condition 2: n > 5
even_gt_5 = list(filter(lambda n: n % 2 == 0 and n > 5, numbers))

print(even_gt_5)