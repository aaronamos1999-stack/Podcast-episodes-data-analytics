import pandas as pd
import matplotlib.pyplot as plt

# Sample podcast episode data
data = {
    "title": ["Episode 1", "Episode 2", "Episode 3", "Episode 4", "Episode 5"],
    "day": ["Monday", "Wednesday", "Wednesday", "Friday", "Wednesday"],
    "duration_minutes": [38, 42, 45, 40, 48]
}

df = pd.DataFrame(data)

print("Average duration:", df["duration_minutes"].mean(), "minutes")
print(df["day"].value_counts())

# Chart 1: Episodes by day
df["day"].value_counts().plot(kind="bar", color="purple")
plt.title("Episodes Released by Day")
plt.xlabel("Day")
plt.ylabel("Number of Episodes")
plt.tight_layout()
plt.savefig("episodes_by_day.png")
plt.close()

# Chart 2: Episode duration
plt.plot(df["title"], df["duration_minutes"], marker="o")
plt.title("Episode Duration Over Time")
plt.xlabel("Episode")
plt.ylabel("Duration (minutes)")
plt.tight_layout()
plt.savefig("episode_duration.png")
plt.close()

print("Charts saved successfully")
