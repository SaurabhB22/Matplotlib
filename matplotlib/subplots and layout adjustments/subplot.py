# plt.subplot(nrows,ncols,index)
import matplotlib.pyplot as plt
x=[1,2,3,4]
y=[10,20,15,25]
# 1 row,2 column, 1st subplot
plt.subplot(1,2,1)
plt.plot(x,y)
plt.title("Line Chart")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()

# 1 row,2 column, 1st subplot
plt.subplot(1,2,2)
plt.bar(x,y)
plt.title("Bar Chart")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.tight_layout()
plt.show()
