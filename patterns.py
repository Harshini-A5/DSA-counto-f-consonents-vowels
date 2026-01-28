#code for patterns
n=int(input(" enter value:"))
for i in range(n+1):
    for j in range(n+1):
        if i==0 or j==0 or i==n or j==n or i==n//2 or j==n//2 or i==j or i+j==n or j==0:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print("\n")

#square
#hallow square
#x
#sandglass
#butterfly
#+symbol
#diagonal
#reverse diagonal
#rightangle triangle
#symmetric rightangle triangle
#mirrow image
#reverse rightangle triangle
#mirrow image of rightangle triangle