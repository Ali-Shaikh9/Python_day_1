markSheet = {}

def system():
    username = input("Enter Your Name : ")

    for i in range(1,4):
        subject = input("Enter A Subject : ")
        marks = int(input("Enter Marks for the Subject : "))

        for key in markSheet:
            if(key==subject):
                print("Subject Already Exists!")
                return 
            
        markSheet[subject] = marks

    avg = avgMarks()

    print(avg)

def avgMarks():
    total = 0
    for key in markSheet:
        total += markSheet[key]
    avg = total / len(markSheet)
    return avg

system()

print(markSheet)