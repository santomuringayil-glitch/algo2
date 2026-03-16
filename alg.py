# Maximum Revenue from Advertising Campaigns
# Using Dynamic Programming (0/1 Knapsack)

campaigns = [
    ("Campaign A", 3, 25),
    ("Campaign B", 2, 20),
    ("Campaign C", 4, 40),
    ("Campaign D", 5, 50)
]

budget = 6

names = [c[0] for c in campaigns]
cost = [c[1] for c in campaigns]
profit = [c[2] for c in campaigns]

n = len(campaigns)

# DP table
dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

# Build DP table
for i in range(1, n + 1):
    for w in range(budget + 1):
        if cost[i-1] <= w:
            dp[i][w] = max(
                profit[i-1] + dp[i-1][w - cost[i-1]],
                dp[i-1][w]
            )
        else:
            dp[i][w] = dp[i-1][w]

# Find selected campaigns
w = budget
selected = []

for i in range(n, 0, -1):
    if dp[i][w] != dp[i-1][w]:
        selected.append(names[i-1])
        w -= cost[i-1]

selected.reverse()

# Display Campaign Table
print("\nCampaign List")
print("--------------------------------")
print("Name\t\tCost\tProfit")
for c in campaigns:
    print(f"{c[0]}\t{c[1]}\t{c[2]}")

print("\nAvailable Budget:", budget)

print("\nDP Table:")
for row in dp:
    print(row)

print("\nSelected Campaigns:", selected)

print("Maximum Revenue:", dp[n][budget])

print("\nTime Complexity: O(n * budget)")

# Save output to file
with open("advertising_revenue_output.txt", "w") as f:
    f.write("Campaign List\n")
    f.write("Name\tCost\tProfit\n")
    
    for c in campaigns:
        f.write(f"{c[0]}\t{c[1]}\t{c[2]}\n")

    f.write(f"\nAvailable Budget: {budget}\n")

    f.write("\nDP Table:\n")
    for row in dp:
        f.write(str(row) + "\n")

    f.write(f"\nSelected Campaigns: {selected}\n")
    f.write(f"Maximum Revenue: {dp[n][budget]}\n")
    f.write("\nTime Complexity: O(n * budget)\n")

print("\nOutput saved to advertising_revenue_output.txt")