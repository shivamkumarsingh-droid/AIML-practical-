attendance = float(input("Enter attendance percentage: "))
marks = float(input("Enter internal marks: "))

if attendance >= 75 and marks >= 40:
    print("Prediction: Eligible and Good Performance")

elif attendance >= 75 and marks < 40:
    print("Prediction: Eligible but Needs Improvement")

elif attendance < 75:
    print("Prediction: Attendance Shortage")

else:
    print("Prediction: Check Student Record")
