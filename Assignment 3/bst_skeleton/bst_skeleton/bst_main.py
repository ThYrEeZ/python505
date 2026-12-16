import random as rnd
import BstSet as bs

data = [23, 12, 37, 6, 15, 14, 7, 30, 32, 29, 29]

print("\nProvided")
bst = bs.BstSet()
for n in data:
    bst.add(n)
print("__str__", bst)


print("\nMandatory")
print("dot printout")
print(bst.dot())
print("search(30)", bst.search(30))
print("search(31)", bst.search(31))
print("size", bst.size())
print("max_depth", bst.max_depth())

print("lr_inorder", bst.lr_inorder())
print("rl_postorder", bst.rl_postorder())




# Coide below is related to VG exercises
print("\nVG Exercise")
print("\ndelete(6)", bst.delete(6))
print("delete(8)", bst.delete(8))
print("delete(37)", bst.delete(37))
print("delete(23)", bst.delete(23))
print("size", bst.size())
print("max_depth", bst.max_depth())
print("dot printout after delete")
print(bst.dot())

print("pretty dot printout")
print(bst.pretty_dot())

# Test pretty print
data = [rnd.randint(1, 100) for i in range(20)]
bst = bs.BstSet()
for n in data:
    bst.add(n)
print(bst.pretty_dot())
