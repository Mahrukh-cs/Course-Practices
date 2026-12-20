name = input("Enter your name: ")
roll_no = input("Enter your roll-no: ")



math = int(input("Enter your math marks: "))
eng = int(input("Enter your english marks: "))
sci = int(input("Enter your science marks: "))
urdu = int(input("Enter your urdu marks: "))
phy = int(input("Enter your physics marks: "))

def total_marks(m,e,s,u,p):
    return m + e + s + u + p

def percentage():
    total = total_marks(math,eng,sci,urdu,phy)
    return (total/500)*100


def assign_grades():
    percent = percentage()
    if percent > 95 and percent <= 100:
        print("A+")
    elif percent >= 90 and percent <= 95:
            print("A")
    elif percent >= 80 and percent <= 89:
            print("B")
    elif percent >= 70 and percent <= 79:
            print("C")
    elif percent >= 60 and percent <= 69:
            print("D")
    else:
          print("F")

    