import numpy as np
import matplotlib.pyplot as plt

# Parameters
initial_nav = 100
years = 5
trading_days = 252
simulations = 100

mu = 0.12
sigma = 0.18

days = years * trading_days

results = np.zeros((days, simulations))

for sim in range(simulations):
    prices = [initial_nav]

    for _ in range(days - 1):
        daily_return = np.random.normal(mu / trading_days,
                                        sigma / np.sqrt(trading_days))
        prices.append(prices[-1] * (1 + daily_return))

    results[:, sim] = prices

plt.figure(figsize=(10,6))

for sim in range(simulations):
    plt.plot(results[:, sim], linewidth=0.7)

plt.title("Monte Carlo Simulation - 5 Year NAV Projection")
plt.xlabel("Trading Days")
plt.ylabel("NAV")
plt.grid(True)

plt.savefig("simulation/monte_carlo_projection.png")

plt.show()

print("Monte Carlo simulation completed successfully.")
print("Chart saved as simulation/monte_carlo_projection.png")