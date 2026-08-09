import matplotlib.pyplot as plt

# Data
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
sales = [10, 15, 12, 22, 28]

# Create line plot
plt.plot(months, sales, color='blue', marker='o', linestyle='-')

# Customization
plt.title('Monthly Sales Performance')
plt.xlabel('Months')
plt.ylabel('Revenue ($1000s)')
plt.grid(True)

# Display chart
plt.show()