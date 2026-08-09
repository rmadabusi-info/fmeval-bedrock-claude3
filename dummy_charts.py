import matplotlib.pyplot as plt
from io import BytesIO

# Data
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
sales = [10, 15, 12, 22, 28]

# Create figure
fig, ax = plt.subplots()

ax.plot(months, sales, color='blue', marker='o', linestyle='-')

# Customization
ax.set_title('Monthly Sales Performance')
ax.set_xlabel('Months')
ax.set_ylabel('Revenue ($1000s)')
ax.grid(True)

# Save plot to an in-memory PNG
buffer = BytesIO()
fig.savefig(buffer, format='png', bbox_inches='tight')
buffer.seek(0)

# Close the figure
plt.close(fig)

# `buffer` now contains the PNG image
return buffer