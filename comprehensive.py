students=[{'name':'LiSi','age':19},{'name':'WangWu','age':20},{'name':'ZhaoLiu','age':18}]

if __name__=='__main__':
    sum_age=0
    for student in students:
        sum_age+=student['age']
        print(f"学生姓名：{student['name']}，学生年龄：{student['age']}")
    ave_age=sum_age/len(students)
    print(f"平均学生年龄：{ave_age}")
