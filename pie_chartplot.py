'''
plt.plot(values, label='label name', color='color name or hex code', linestyle='dashed, dotted, solid, dashdot', linewidth=value, marker='o, s, ^, etc.',autopct='%1.1f%%')
'''

import matplotlib.pyplot as plt

regions = ['North', 'South', 'East', 'West']
market_share = [3000, 2000, 1500, 1000]

plt.pie(market_share, labels=regions, autopct='%1.1f%%', colors=['#ff9999','#66b3ff','#99ff99','#ffcc99'])
plt.title('Market Share by Region in 2026')
plt.show()
