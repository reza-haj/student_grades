import csv

def load_students(path):
    students = {}
    with open(path, 'r', encoding='utf-8', newline='')as csvfile:
        reader = csv.DictReader(csvfile)
        for raw in reader:
            name = raw['نام']
            students[name] = {
                'ریاضی':int(raw['ریاضی']),
                'علوم': int(raw['علوم']),
                'ادبیات':int(raw['ادبیات'])}
    return students


def student_average(students):
    average = {}
    for name, grades in students.items() :
        average[name] = sum(grades.values())/ 3
    return average
        


def best_and_worst(students, subject):
    subject_student = {}
    for name, grades in students.items():
        subject_student[name] = grades[subject]
    best = max(subject_student, key=subject_student.get)
    worst = min(subject_student, key=subject_student.get)
    return best, worst

def menu():
    try:
        students = load_students('students.csv')
    except FileNotFoundError:
            print('students.csv not found')
            return 
    while True:
        print('\n' + '=' * 35)
        print('       STUDENT GRADE ANALYZER')
        print('=' * 35)

        print('1. Show students average')
        print('2. Show best student by subject')
        print('3. Show worst student by subject')
        print('4. Show all students grades')
        print('5. Exit')

        print('-' * 35)

        choice = input('Please select an option: ')

        if choice == '1':
            result = student_average(students)

            for name, avg in result.items():
                print(f'{name}: {avg:.2f}')

        elif choice in ('2', '3'):
            subject = input(
                'Enter subject (ریاضی، علوم، ادبیات): '
            )

            if subject not in ('ریاضی', 'علوم', 'ادبیات'):
                print('Invalid subject!')
                continue

            best, worst = best_and_worst(students, subject)

            if choice == '2':
                print(f'Best student: {best}')
                print(f'Grade: {students[best][subject]}')
            else:
                print(f'Worst student: {worst}')
                print(f'Grade: {students[worst][subject]}')

        elif choice == '4':
            for name, grades in students.items():
                print(f'\n{name}')
                for subject, grade in grades.items():
                    print(f'  {subject}: {grade}')

        elif choice == '5':
            print('Goodbye!')
            break

        else:
            print('Invalid choice! Try again.')


if __name__ == '__mail__':
    menu()
        




