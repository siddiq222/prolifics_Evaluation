#Question 1 – Diamond Pattern

n=5
for i in range(1,n*2,2):
    for j in range(((n*2)-i)//2,0,-1):
        print(' ',end='')
    for k in range(i):
        print('*',end='')
    print()
for i in range((n*2)-3,0,-2):
    for j in range(((n*2)-i)//2,0,-1):
        print(' ',end='')
    for k in range(i):
        print('*',end='')
    print()

#Question 2 – Number Pattern

for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=' ')
    print()