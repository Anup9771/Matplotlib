'''
ptl.plot(x, y)
color= 'color name or hex code' 
linestyle= 'dashed, dotted, solid, dashdot'
linewidth= value
marker= 'o, s, ^, etc.'
label='label name'
'''
#plt.xlabel('X-axis label')
#plt.ylabel('Y-axis label')
#plt.title('Title of the plot')
#plt.legend(loc='location', fontsize=value)
#plt.grid(color='color name or hex code', linestyle='dashed, dotted, solid, dashdot', linewidth=value)
#plt.xlim(min, max)
#plt.ylim(min, max)

import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
sales = [2200, 2500, 2700, 2200, 3200, 1500, 3700, 4000, 4200, 4500, 3000, 5000]
plt.plot(months, sales, color='blue', linestyle='--',linewidth = 2, marker='o', label='2025 Sales data')
plt.xlabel('Months of the Year')
plt.ylabel('Sales per Month')
plt.title('Company Sales Data for 2025')
plt.legend(loc='upper left', fontsize=10)
plt.grid(color='gray', linestyle=':', linewidth=1)

plt.show()