import csv

def load_data():
    students = []
    with open("students.csv") as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append(row)
    return students

def calculate_average(scores):
    return sum(scores) / len(scores)

def analyze(students):

    math_scores = []
    science_scores = []
    english_scores = []

    for s in students:
        math_scores.append(int(s["Math"]))
        science_scores.append(int(s["Science"]))
        english_scores.append(int(s["English"]))

    print("\nAverages")
    print("Math:", calculate_average(math_scores))
    print("Science:", calculate_average(science_scores))
    print("English:", calculate_average(english_scores))

def main():
    students = load_data()
    analyze(students)

main()