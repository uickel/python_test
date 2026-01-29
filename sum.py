def add_sum(a,b):
    c=a+b
    return c

def is_instance(a,b):
    if (type(a)==int or type(a)==float) and (type(b)==int or type(b)==float):
        return True
    else:
        return False

def add_sum1(a,b):
    if is_instance(a,b):
        c=a+b
        print(c)
    else:
        print("参数必须为数字")

def is_instance1(num):
    if type(num)==int or type(num)==float:
        return True
    else:
        return False
def calc_average(l1):
    sum=0
    num=0
    if len(l1)==0:
        print("列表为空")
    else:
        for key in l1:
            if is_instance1(key):
                sum+=key
                num+=1
        avg=sum/num
        print(avg)


if __name__=="__main__":
    c = add_sum(1, 3)
    print(c)
    list1=[]
    list2=[1,2,3,4.5,'a']
    calc_average(list1)
    calc_average(list2)



