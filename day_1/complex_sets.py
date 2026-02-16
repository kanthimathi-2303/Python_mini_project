#!/usr/bin/env python3

#COMPLEX SETS

# 16. Find elements unique to each set

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

only_in_A = A - B
only_in_B = B - A

print("Only in first:", only_in_A)
print("Only in second:", only_in_B)

# 17. Check if sets are disjoint

A = {1, 2, 3}
B = {4, 5, 6}

print(A.isdisjoint(B))

#18. Remove multiple elements at once

A = {1, 2, 3, 4, 5, 6}
remove_set = {2, 4, 6}

result = A - remove_set
print(result)

