'''
pie chart plot
plt.bar(x, height, color='color name or hex code', width=value, label='label name')

'''
import matplotlib.pyplot as plt

product = ['A', 'B', 'C', 'D', 'E']
sales = [1000, 1500, 800, 1200, 1700]
plt.bar(product, sales, color='green', width=1, label='Product Sales 2025')
plt.xlabel('Products')
plt.ylabel('Sales')
plt.title('Sales of Different Products in 2025')
plt.legend(loc='upper right', fontsize=9)
plt.show()