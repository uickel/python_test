student={'name':'zhangsan','age':20,'id':'2026001'}

if __name__=="__main__":
    print(student)
    print(student['name'])
    student['gender']='male'
    print(student)
    student['age']=21
    print(student)
    del student['id']
    print(student)
    for key,value in student.items():
        print(f"{key}:{value}")