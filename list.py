fruits=['apple','banana','orange']

if __name__=='__main__':
    fruits.append('grape')
    print(fruits)
    fruits.insert(1,'pear')
    print(fruits)
    fruits[3]='watermelon'
    print(fruits)
    del fruits[2]
    for fruit in fruits:
        print(fruit)


