# plt.hist(data,bins=number_of_bins,color="color_name",edgecolor="black")

import matplotlib.pyplot as plt
scores=[45,67,89,56,77,66,75,82,90,87,68,98,67,87,88,99,56,76]
plt.hist(scores,bins=5,color="purple",edgecolor="black")
plt.title("Score Distribution of Students")
plt.xlabel("Scores")
plt.ylabel("Frequency")
plt.show()