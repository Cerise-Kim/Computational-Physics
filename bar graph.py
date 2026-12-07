import os

import matplotlib.pyplot as plt

x = ['China', 'US', 'Germany', 'India', 'Spain', 'UK', 'France', 'Brazil', 'Canada', 'Italy']
y = [221.0, 96.4, 59.3, 35.0, 23.0, 21.7, 15.3, 14.5, 12.8, 10.0]

plt.bar(x, y, color='g')
plt.xticks(rotation=45)
plt.grid(True)
plt.xlabel('Country')
plt.ylabel('Wind Power Capacity (GW)')
plt.title('2021 Year - Global Wind Power Capacity by Country')
plt.show()