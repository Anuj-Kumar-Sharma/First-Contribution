'''list_1=[1,2,3,4,5]
list_2=list_1
print('1: ',list_1,'2 :',list_2)
list_2[0]="Hello" # it will change list_1 too
print('1: ',list_1,'2 :',list_2)


# to avoid this conflict we use copy()

list_2=list_1.copy()
list_2[4]="Lenovo"
print('1: ',list_1,'2 :',list_2)
'''

a=[1,2,3,4]
b=[5,6,7,8]

a.extend(b)
b[2]=43
print(b)
print(a)