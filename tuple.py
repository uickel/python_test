list1=[1,2,3,4,5]
tu1=set(list1)
tu2={6,7,8}
a={1,2,3,4}
b={3,4,5,6}
if __name__=='__main__':
    print(tu1)
    tu3=a&b
    tu4=a|b
    tu5=a-b
    print(tu3)
    print(tu4)
    print(tu5)