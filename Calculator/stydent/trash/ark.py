def xqc(a,b,*ark,**kwargs):
    if 'age'in kwargs:
        if kwargs['age']>=18:
            print("yoou can vote")
        else:
            print("You cannt vote")


    # sum=a+b
    # print(sum)
    # return sum
xqc(1,2,3,4,age=19)
    