import matplotlib.pyplot as plt
hours_studies=[1,2,3,4,5,6,7,8]
exam_scores=[50,55,60,65,70,75,80,85]
plt.scatter([1,2,3,4,5],[50,55,60,65,70],color="blue",marker="^",label="Student Data1")
plt.scatter([1,2,3,4,5],[90,45,70,60,85],color="green",marker="o",label="Student Data2")
plt.xlabel("Hours Studied")
plt.ylabel("Exam Scores")
plt.title("Comparison between two Data sets")
plt.legend()
plt.grid(True)
plt.show()
