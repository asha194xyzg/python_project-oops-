# #User function Template for python3
# class Solution:
#     def __init__(self, arr, target):
#         self.arr=arr
#         self.target=target
#     def Start_end(self):
#         start=0
#         sum=0
#         n=len(self.arr)
#         for end in range(n):
#             sum=sum+self.arr[end]
#             while sum>self.target:
#                 sum-=self.arr[start]
#                 start+=1
                
#             if sum==self.target:
#                 return [start+1,end+1]
                
#         return [-1]
    
# s=Solution([1,2,4,6,8,9],12)
# print(s.Start_end())


# #User function Template for python3
# a =str(input())
# b =str(input())
# c = str(input())
# p=a*int(a)
# q=b*int(b)
# # Write your code below that prints a a times and b b times, seperated by c

########### Write your code below ###############

# Write Code to Swap

########### Write your code above ###############
# def printIncreasingPower(x):
#    for i in range(1,x):
#        if i**2<x:
#            print(i*i)

# n=int(input())
# for i in range(1,n+1):
#     if i==1:
#         print("*")
#     elif i==n:
#         print("* "*n)
# #     else:
# #         print("*"+" "*(2*i-3)+"*")
# n1=n+1
# while n1>0:
#     n1-=1
#     print("* "*n1)
    
#User function Template for python3
# n = int(input())

# # Your code here
# fact=1
# for i in range(1,n+1):
#     fact*=i
# # print(fact)
# class Solution:
#     def print_divisors(self, n):
#         # code here
#         for i in range(1,n+1):
#             if n%i==0:
#                 print(i)
# c=Solution()
# c.print_divisors(12)
#User function Template for python3
# n = int(input("Enter n: "))

# if n <= 1:
#     print("Not Prime")
# else:
#     is_prime = True
#     for i in range(2, int(n**0.5) + 1):   # sqrt(n) পর্যন্ত check করলেই যথেষ্ট
#         if n % i == 0:
#             is_prime = False
#             break
#     if is_prime:
#         print("Prime")
#     else:
#
def firstDigit(n):
    #code here
    while n > 9:
        n = n // 10
    return n
print(firstDigit(4567))
class Solution:    
    def printNos(self,n):
        #Code here
        if n==0:
            return
       
        self.printNos(n-1)
        print(n,end=" ")
d=Solution()
print(d.printNos(9))
c=Solution()
# c.printNos(7)
def power_with_its_reverse_str(n):
    rev = int(str(n)[::-1])
    return pow(n, rev)
print(power_with_its_reverse_str(200))
class Solution:    
    def printNos(self,n):
        #Code here
        if n==0:
            return
       
        self.printNos(n-1)
        print(n,end=" ")
c=Solution()
print(c.printNos(5))