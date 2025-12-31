def show(n):
    if(n==0):
        return
    print(n)
    show(n-1)

show(10)


def fact(n):
    if(n==0 or n==1):
        return 1
    else:
        return n * fact(n-1)
print(fact(10))


def natura (n):
    if(n==0):
        return 0

    return natura (n-1) + n
print(natura(5))


fruit=["apple","mango","kiwi"]
def recursion(list,index=0):
    if(index==len(list)):
        return
    else:
        print(fruit[index])
        recursion(fruit,(index+1))

recursion(fruit)        