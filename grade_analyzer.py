def process_scores(students):
    averages={}
    for key, value in students.items():
        marks = value
        total=0
        for m in marks:
            total+=m
        average=round(total/len(marks), 2)
        averages[key] = average
    print(averages)
    return averages

def classify_grades(averages):
    classified={}
    min_gradeA=90
    min_gradeB=75
    min_gradeC=60
    max_gradeF=60
    
    for key, value in averages.items():
        grade=""
        if(value>=min_gradeA):
            grade="A"
        elif(value>=min_gradeB):
            grade="B"
        elif(value>=min_gradeC):
            grade="C"
        elif(value<max_gradeF):
            grade="F"
        classified[key]=(value, grade)
    print(classified)
    return classified

def generate_report(classified, passing_avg=70):
    passCount=0;
    print("===== Student Grade Report =====")
    for key, value in classified.items():
        if(value[0]>=passing_avg):
            status="Pass"
            passCount += 1
        else: 
            status="Fail"
        print(f"{key}\t\t | Avg: {value[0]}\t\t | Grade: {value[1]}\t\t | Status: {status}")
    print(f"================================")
    return passCount

def main():
    students={"abcd": [90, 92, 100], "xyz": [77, 67, 85], "defx": [63, 68, 72], "aaa": [45, 65, 50]}
    averages = process_scores(students)
    classified = classify_grades(averages)
    passCount = generate_report(classified)
    print(f"Total Students : {len(classified)}")
    print(f"Passed         : {passCount}")
    print(f"Failed         : {len(classified) - passCount}")

if __name__ == "__main__":
    main()