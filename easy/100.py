# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSameTree(self, p, q):
        """
        :type p: Optional[TreeNode]
        :type q: Optional[TreeNode]
        :rtype: bool
        """
        # if p is None and q is None:
        #     return True
        
        # if  (p is None or q is None) or p.val != q.val:
        #     return False   
              
        
        # if p.val == q.val:
        #     return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        
        # return False
        stackp = []
        stackq = []

        while p is not None or len(stackp) > 0:
            while p is not None:
                stackp.append(p)
                p = p.left

                stackq.append(q)
                q = q.left
                
            if len(stackq) != len(stackp):
                return False

            p = stackp.pop()
            q = stackq.pop()
            
            if p.val != q.val:
                return False

            p = p.right
            q = q.right
    
        return True