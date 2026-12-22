maximum_marks = 500

def total_marks(m,e,c,d,p):
    return m + e + c + d + p

def percentage():
    total = total_marks(math,eng,comp,db,py)
    return (total/maximum_marks)*100

def assign_grades():
    percent = percentage()
    if percent >= 90 or percent <= 100:
        return "A+"
    elif percent >= 80 or percent <= 89:
        return "A"
    elif percent >= 70 or percent <= 79:
        return "B"
    elif percent >= 60 or percent <= 69:
        return "C"
    elif percent >= 50 or percent <= 59:
        return "D"
    elif percent >= 40 or percent <= 50:
        return "E"
    else:
        return "F"

def is_m_pass(m):
    if m >= 40:
        return "Pass"
    else:
        return "Fail"
def is_e_pass(e):
    if e >= 40:
        return "Pass"
    else:
        return "Fail"
def is_c_pass(c):
    if c >= 40:
        return "Pass"
    else:
        return "Fail"
def is_d_pass(d):
    if d >= 40:
        return "Pass"
    else:
        return "Fail"
def is_p_pass(p):
    if p >= 40:
        return"Pass"
    else:
        return "Fail"

def overall_result():
    p = percentage()
    if p >= 40 and p <= 100:
        return "Pass"
    else:
        return "Fail"
        
def max_min(m,e,c,d,p):
    ls = [m, e, c, d, p]
    max = ls[0]
    min = ls[0]
    for value in ls:
        if value > max:
            max = value
        if value < min:
            min = value
    return min, max



# taking student info
name = input("Enter your name: ")
roll_no = int(input("Enter your roll-no: "))


# taking marks input
math = int(input("Enter your Mathematics marks: "))
if math < 0 or math > 100:
    print("Rejected")
    math = int(input("Enter your Mathematics marks again: "))

eng = int(input("Enter your English marks again: "))
if eng < 0 or eng > 100:
    print("Rejected")
    eng = int(input("Enter your English marks again: "))

comp = int(input("Enter your Computer marks again: "))
if comp < 0 or comp > 100:    
    print("Rejected")
    comp = int(input("Enter your Computer marks: "))

db = int(input("Enter your Database marks again: "))
if db < 0 or db > 100:
    print("Rejected")
    db = int(input("Enter your Database marks: "))

py = int(input("Enter your Python marks again: "))
if py < 0 or py > 100:
    print("Rejected")
    py = int(input("Enter your Python marks again: "))


min, max = (max_min(math, eng, comp, db, py))

# displaying final result report
print("\n====================================")
print("       Student Result Report       ")
print("====================================\n")


print(f"Student Name: {name}")
print(f"Roll Number: {roll_no}")


print("Subject                   Marks         Result")
print("-----------------------------------------------")
print(f"Phython                   {py}\t\t{is_p_pass(py)}")
print(f"Mathematics               {math}\t\t{is_m_pass(math)}")
print(f"Computer                  {comp}\t\t{is_c_pass(comp)}")
print(f"Database                  {db}\t\t{is_d_pass(db)}")
print(f"English                   {eng}\t\t{is_e_pass(eng)}")
print("-----------------------------------------------")

print(f"Total Marks:               {total_marks(math, eng, comp, db, py)}/500")
print(f"Percentage:                {percentage()}%")
print(f"Grade:                     {assign_grades()}")
print(f"Result:                    {overall_result()}\n\n")
print(f"Highest Marks:             {max}")
print(f"Lowest Marks:              {min}")
print("\n====================================")
