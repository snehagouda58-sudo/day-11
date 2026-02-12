import matplotlib.pyplot as plt

# Data
months = [1, 2, 3, 4, 5]
revenue = [2000, 4500, 4000, 7500, 9000]

# Create line plot with styling
plt.plot(months, revenue, marker='o', linestyle='-', linewidth=2)

# Add title and labels
plt.title("Monthly Revenue Growth", fontsize=14, fontweight='bold')
plt.xlabel("Month", fontsize=12)
plt.ylabel("Revenue in USD", fontsize=12)

# Show exact month values on x-axis
plt.xticks(months)

# Add grid
plt.grid(True)

# Adjust layout
plt.tight_layout()

# Show plot
plt.show()