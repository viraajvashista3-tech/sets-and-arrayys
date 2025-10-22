first = {"Green","Blue"}
second = {"Blue","Yellow"}
third = first.intersection(second)
print(third)
fourth = first.union(second)
print(fourth)
fifth = first.difference(second)
print(fifth)
sixth = second.difference(first)
print(sixth)
seventh = first.symmetric_difference_update(second)
print(seventh)