# Given probabilities
PA = 0.6
PB_A = 0.02
PB_notA = 0.05

# Total probability
PB = (PB_A * PA) + (PB_notA * (1 - PA))

# Bayes theorem
posterior = (PB_A * PA) / PB

print("P(B):", PB)
print("P(A|B):", round(posterior, 4))
print("Posterior Probability:", round(posterior * 100, 2), "%")
