total = 1000
sick = 100
healthy = 900

positive_sick = 90
positive_healthy = 45

prior = sick / total

conditional = positive_sick / sick

healthy_conditional = positive_healthy / healthy

evidence = (conditional * prior) + (healthy_conditional * (healthy / total))

posterior = (conditional * prior) / evidence

print("Prior Probability:", prior)
print("Conditional Probability:", conditional)
print("Evidence:", evidence)
print("Posterior Probability:", posterior)

