# def name(a,b):
#     s=a+b
#     return s

# print(name(2,3))



# def hello():
#     print("hello beautiful lady")
# hello()
# hello()

# # averag eof 3 numbers

# def average(a,b,c):
#     average=(a+b+c)/3
#     print(average)
#     return average


# average(3,4,5)
# average(2,4,5)
# average(4,4,5)



# l=[2,4,5,6,7,4]
# def length(l):
    
#     print(len(l))
#     return length
# length(l)
# # print(l[0],end="")
# # print(l[1],end="")
# # print(l[2],end="")
# # print(l[3],end="")
# # print(l[4],end="")
# # print(l[5])
# l=[2,4,5,6,7,4]
# def mylist(list):
#     for x in list:
#         print(x,end="")
# mylist(l)






def factorial(n):
 fact=1
 for i in range(1,n+1):
     
     fact*=i
    
     return fact
result=factorial(5)
print(result)