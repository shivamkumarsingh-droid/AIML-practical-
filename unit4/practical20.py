# Probability values
P_B = 0.001
P_E = 0.002

P_A_BE = 0.95
P_A_B_notE = 0.94
P_A_notB_E = 0.29
P_A_notB_notE = 0.001

# Calculate probability of Alarm
P_A = (
    P_A_BE * P_B * P_E
    + P_A_B_notE * P_B * (1 - P_E)
    + P_A_notB_E * (1 - P_B) * P_E
    + P_A_notB_notE * (1 - P_B) * (1 - P_E)
)

# Joint probability of Burglary and Alarm
P_BA = (
    P_A_BE * P_B * P_E
    + P_A_B_notE * P_B * (1 - P_E)
)

print("P(Alarm):", round(P_A, 6))
print("P(Burglary and Alarm):", round(P_BA, 6))

print("P(Burglary | Alarm):",
      round(P_BA / P_A, 4))
