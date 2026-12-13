#🍏 A set is a colection of non-repetitive elements. (Characteristics: Mutatable, unordered, no duplicates, mostly of one type)

a = {1,2,3,4,5,1,"1",True}

print(type(a))
print(a)    #{1, 2, 3, 4, 5, '1'}

# ------
b = {} #This will create Empty dictionary not set
print(type(b))

# ------
c = set() #This will create Empty set
print(type(c))

#🍏 Set Methods and Their Descriptions --------------------------------------------------------
# add()         - Adds an element to the set
# remove()      - Removes an element from the set. Raises KeyError if the element is not found.
# discard()     - Removes an element from the set if it is present. Does not raise an error if the element is not found.
# pop()         - Removes and returns an arbitrary element from the set. Raises KeyError if the set is empty.
# isSubset()    - Returns True if the set is a subset of another set.
# union()       - Returns a new set with elements from both sets.
# intersection()- Returns a new set with elements common to both sets.
# difference()  - Returns a new set with elements in the left set that are not in the right set.
# clear()       - Removes all elements from the set.


c.add(54)
c.add(9)
# c.add([1,2,5])        #u cannot add list in set
# c.add({1,2,5})        #u cannot add list or dictionary to set
c.add((1,2,5))          #u can add tuple in set
print("Added", c)
print("New Set :", c)

c.remove(54)
print("Removed:", c)

c.discard(9)
print("Discarded:", c)

c.pop()
print("Popped:", c)

d = {1, 2, 3}
subset = d.issubset(a)
print("Is subset:", subset)

union_set = a.union(d)
print("Union:", union_set)

intersection_set = a.intersection(d)
print("Intersection:", intersection_set)

difference_set = a.difference(d)
print("Difference:", difference_set)




c.clear()

#🍏 Iterations ---------------------------------------------------------------------------
for element in a:
    print(element)

# Sets dont have indices ([0], [1], etc.), so you cannot access elements by index. You have to iterate through the set to access its elements.
