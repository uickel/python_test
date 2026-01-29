try:
    students=[]
    valid_count=0
    while valid_count<5:
        print(f"请输入学生的姓名：")
        name=input()
        print(f"请输入学生的成绩：")
        score=float(input("请输入数字（0-100）："))
        if score>=0 and score <=100:
            students.append({"name": name, "score": score})
            valid_count+=1
        else:
            print(f"成绩输入超出范围请重新输入！")
            continue
    score=[]
    HG_num=0
    for student in students:
        score.append(student['score'])
    for i in score:
        if i>60:
            HG_num+=1
    avg=sum(score)/len(score)
    print(f"学生的平均成绩为：{avg}")
    print(f'学生的最高成绩为：{max(score)}')
    print(f"学生的最低成绩为：{min(score)}")
    print(f"合格人数为：{HG_num}")
except (ValueError,TypeError):
    print("成绩输入有误！")
else:
    print("完成！")

