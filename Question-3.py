class saveetha:
    def setvalues(self,a,b):
        while True:
            choice=int(input())
            if choice==1:
                print("Result: ",a+b)
            elif choice==2:
                print("Result: ",a//b)
            elif choice==0:
                print("Exiting!")
                break
            else:
                print("invalid choice")
a=int(input()) 
b=int(input())
d=saveetha()
d.setvalues(a,b)
                
