class solution:
    def bb(self,n):
        if n==0:
            return 1
        else:
            return n*self.bb(n-1)
    
c=solution()
print(c.bb(5))

