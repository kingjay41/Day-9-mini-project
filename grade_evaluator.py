name = input("enter your name: ")
score = int(input("enter what you scored: "))
if 90 <= score <= 100:
	grade = 'A'
elif 80 <= score <= 89:
		grade = 'B'
elif 70 <= score <= 79:
			grade = 'C'
elif 60 <= score <= 69:
				grade = 'D'
else:
						grade = 'F'
print(f"student: {name}")
print(f"score: {score}")
print(f"grade: {grade}")
