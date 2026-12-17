import random as rnd
import BstSet as bs

data = [23, 12, 37, 6, 15, 14, 7, 30, 32, 29, 29]

print("\nProvided")
bst = bs.BstSet()
for n in data:
    bst.add(n)
print("str", bst)


print("\nMandatory")
print("search(30)", bst.search(30))
print("search(31)", bst.search(31))
print("size", bst.size())
print("max_depth", bst.max_depth())

print("lr_inorder", bst.lr_inorder())
print("rl_postorder", bst.rl_postorder())


print(bst.dot())