# plt.bar(x,y,color="color_name",width=value,label="label_name")

import matplotlib.pyplot as plt
# vertical Bar chart:-
product=['A','B','C','D']
sales=[1000,1500,500,2500]
plt.bar(product,sales,color='orange',label='Sales 2026')
plt.xlabel("Product")
plt.ylabel("Sales")
plt.title("Product Sales Comparison")
plt.legend()
plt.show()

# Horizontal Bar chart:-
product=['A','B','C','D']
sales=[1000,1500,500,2500]
plt.barh(product,sales,color='orange',label='Sales 2026')
plt.xlabel("Product")
plt.ylabel("Sales")
plt.title("Product Sales Comparison")
plt.legend()
plt.show()

