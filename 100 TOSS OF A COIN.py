import random
import matplotlib.pyplot as plt

def coin_toss_simulation(num_tosses):
    results = []
    heads_count = 0
    tails_count = 0

    for _ in range(num_tosses):
        # 0 for tails, 1 for heads
        toss = random.randint(0, 1)
        results.append("Heads" if toss == 1 else "Tails")
        if toss == 1:
            heads_count += 1
        else:
            tails_count += 1
            
    return results, heads_count, tails_count

num_tosses = 100
simulation_results, total_heads, total_tails = coin_toss_simulation(num_tosses)

print(f"Total Heads: {total_heads}")
print(f"Total Tails: {total_tails}")
# ... (previous code for simulation) ...

# Visualization
labels = ['Heads', 'Tails']
sizes = [total_heads, total_tails]
colors = ['skyblue', 'lightcoral']
explode = (0.1, 0)  # Explode the 'Heads' slice slightly

plt.figure(figsize=(7, 7))
plt.pie(sizes, explode=explode, labels=labels, colors=colors, autopct='%1.1f%%',
        shadow=True, startangle=140)
plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
plt.title(f'Coin Toss Results ({num_tosses} Tosses)')
plt.show()

# Optional: Bar chart for counts
plt.figure(figsize=(8, 5))
plt.bar(labels, sizes, color=colors)
plt.xlabel('Outcome')
plt.ylabel('Count')
plt.title(f'Coin Toss Counts ({num_tosses} Tosses)')
plt.show()

