for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=" ")   
    for k in range(i+1,6):
        print(end="  ")          
    for j in range(i+1,6):
        if(j!=5):
            print(end="  ")  
    for k in range(i,0,-1):
        if(k!=5):
            print(k,end=" ")
    print()     