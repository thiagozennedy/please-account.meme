
class Node:
    __slots__=("k","l","r")
    def __init__(self,k): self.k, self.l, self.r = k, None, None

class BST:
    def __init__(self): self.root=None

    def insert(self,k):
        def rec(n,k):
            if not n: return Node(k)
            if k < n.k: n.l = rec(n.l,k)
            elif k > n.k: n.r = rec(n.r,k)
            return n
        self.root = rec(self.root,k)

    def find(self,k):
        n=self.root
        while n:
            if k==n.k: return n
            n = n.l if k<n.k else n.r
        return None

    def _min_node(self,n):
        while n and n.l: n=n.l
        return n

    def delete(self,k):
        def rec(n,k):
            if not n: return None
            if k < n.k: n.l = rec(n.l,k)
            elif k > n.k: n.r = rec(n.r,k)
            else:
                if not n.l: return n.r
                if not n.r: return n.l
                s = self._min_node(n.r)     
                n.k = s.k
                n.r = rec(n.r, s.k)
            return n
        self.root = rec(self.root,k)

    def inorder(self):
        out=[]
        def dfs(n):
            if not n: return
            dfs(n.l); out.append(n.k); dfs(n.r)
        dfs(self.root); return out


import unittest
from bst import BST

class TestBST(unittest.TestCase):
    def test_ops(self):
        t = BST()
        for k in [5,3,7,2,4,6,8]: t.insert(k)
        self.assertEqual(t.inorder(), [2,3,4,5,6,7,8])
        self.assertIsNotNone(t.find(6))
        t.delete(3)
        self.assertEqual(t.inorder(), [2,4,5,6,7,8])
        t.delete(5)
        self.assertEqual(t.inorder(), [2,4,6,7,8])

if __name__ == "__main__":
    unittest.main()
