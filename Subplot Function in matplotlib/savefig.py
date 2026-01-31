'''
savefig('filename.png') function in matplotlib is used to save the current figure to a file.
savefig('filename.png', dpi=300,box_inches='tight')

'''
#savefig(name+ format)
#dpi values= contron image resolution 
#full form of dpi - dots per inch

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 30, 40]
# Create a simple line plot

plt.plot(x, y, marker='o', color='blue', label='Line Plot')
plt.xlabel('X-axis Label')
plt.ylabel('Y-axis Label')
plt.title('Simple Line Plot Example')
plt.savefig('line_plot.png', dpi=300, bbox_inches='tight')  # Save the figure # bbo_inches='tight' se extra white space remove ho jata h
plt.show()