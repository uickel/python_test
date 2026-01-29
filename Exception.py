from sum import add_sum

if __name__=="__main__":
    try:
       a=10
       b=2
       c=add_sum(a,b)
    except(ZeroDivisionError,TypeError):
        print("输入参数类型错误，请传入数字")
    else:
        print(c)