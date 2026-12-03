#GradeClassifier

scores = []
inputScores = input("Enter the scores followed by comma: ")
for i in inputScores.split(","):
    scores.append(int(i))

def gradeClassifier(score):
    if score >=90:
        return "A"
    elif score >=80 and score<=89:
        return "B"
    elif score >=70 and score<=79:
        return "C"
    elif score >=60 and score<=69:
        return "D"
    else:
        return "F"

print("\nScore:Grades")
for score in scores:
    result = gradeClassifier(score)
    print(f"{score}:{result}")
        



    
