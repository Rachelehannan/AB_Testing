

#####################################
# Paired Sample T-Test
####################################

# Import required packages

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import ttest_rel, norm

# Create Mock Data

before = norm.rvs(loc = 500, scale = 100, size = 100, random_state = 42).astype(int)

np.random.seed(42)
after = before + np.random.randint(low = -50, high = 75, size = 100)



plt.hist(before, density = True, alpha = 0.5, label = "Before")
plt.hist(after, density = True, alpha = 0.5, label = "After")
plt.legend()
plt.show()

before_mean = before.mean()
after_mean = after.mean()
print(before_mean, after_mean)

# Set the Hypotheses & Acceptance Criteria

null_hypothesis = "The mean of the Before Sample is equal to the mean of the After Sample"
alternate_hypothesis = "The mean of the Before Sample is different to the mean of After Sample"
acceptance_criteria = 0.05


# Execute the hypotesis test

t_statisic, p_value = ttest_rel(before, after)
print(t_statisic, p_value)

# Print the Results (p-value)

if p_value <= acceptance_criteria:
    print(f"As our p_value of {p_value} is lower than our acceptance_criteria of {acceptance_criteria} - we reject the null hypothesis, and conclude that : {alternate_hypothesis}")
else:
    print(f"As our p_value of {p_value} is higher than our acceptance_criteria of {acceptance_criteria} - we retain the null hypothesis, and conclude that : {null_hypothesis}")



