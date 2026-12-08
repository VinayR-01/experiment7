def displayStudent():
    name = "Vinay"
    roll  = 1
    print("Name :", name)
    print("Roll :", roll)
def getGrade(marks):
    if(marks >= 80):
        print("O")
    elif(marks >= 50):
        print("A")
    else:
        print("F")

displayStudent()
getGrade(int(input("Enter the marks: ")))
