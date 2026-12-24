import numpy as np
from sklearn.preprocessing import MinMaxScaler
from sklearn.preprocessing import StandardScaler

# Dataset
data = np.array([
    [10],
    [20],
    [30],
    [40],
    [50]
])

# Min-Max Scaling
minmax = MinMaxScaler()
scaled_data = minmax.fit_transform(data)

print("Min-Max Scaling:")
print(scaled_data)

# Standardization
standard = StandardScaler()
standard_data = standard.fit_transform(data)

print("\nStandardization:")
print(standard_data)
