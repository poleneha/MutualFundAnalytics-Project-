from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Read CSV
df = pd.read_csv(BASE_DIR.parent / "fund_scorecard.csv")

# Use first 5 funds
returns = df["CAGR (%)"].head(5).values / 100

risk = np.random.uniform(0.10, 0.30, 5)

portfolio_returns = []
portfolio_risks = []

for i in range(1000):
    weights = np.random.random(5)
    weights /= np.sum(weights)

    port_return = np.sum(weights * returns)
    port_risk = np.sqrt(np.sum((weights * risk) ** 2))

    portfolio_returns.append(port_return)
    portfolio_risks.append(port_risk)

plt.figure(figsize=(10,6))
plt.scatter(portfolio_risks, portfolio_returns, alpha=0.5)
plt.xlabel("Risk")
plt.ylabel("Expected Return")
plt.title("Markowitz Efficient Frontier")
plt.grid(True)

output = BASE_DIR / "simulation" / "efficient_frontier.png"
plt.savefig(output)
plt.show()

print("Efficient Frontier created successfully.")
print("Saved at:", output)