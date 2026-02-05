import gymnasium as gym
import numpy as np
import matplotlib.pyplot as plt

# Discretize state space
position_bins = np.linspace(-1.2, 0.6, 20)  # 20 bins for position
velocity_bins = np.linspace(-0.07, 0.07, 20)  # 20 bins for velocity

def discretize_state(state):
    """Convert continuous state into discrete state."""
    position, velocity = state
    position_idx = np.digitize(position, position_bins) - 1
    velocity_idx = np.digitize(velocity, velocity_bins) - 1
    return position_idx, velocity_idx

# Initialize Q-table
num_states = (len(position_bins), len(velocity_bins))
num_actions = 3  # MountainCar has 3 possible actions
q_table = np.zeros(num_states + (num_actions,))

# Epsilon-greedy policy
def epsilon_greedy_action(state, epsilon):
    """Select action using epsilon-greedy policy."""
    if np.random.rand() < epsilon:
        return np.random.choice(num_actions)  # Explore
    else:
        return np.argmax(q_table[state])  # Exploit

# Hyperparameters
alpha = 0.1  # Learning rate
gamma = 0.99  # Discount factor
epsilon = 1.0  # Initial exploration rate
epsilon_decay = 0.995  # Decay rate for epsilon
min_epsilon = 0.1  # Minimum epsilon
num_episodes = 10000  # Total episodes

# Track progress
rewards = []
steps_per_episode = []

# Training loop
env = gym.make("MountainCar-v0")
for episode in range(num_episodes):
    state, info = env.reset()
    state = discretize_state(state)

    total_reward = 0
    for t in range(200):
        # Choose action
        action = epsilon_greedy_action(state, epsilon)

        # Take action, observe next state and reward
        next_state, reward, terminated, truncated, _ = env.step(action)
        next_state = discretize_state(next_state)

        # Update Q-value
        best_next_action = np.argmax(q_table[next_state])
        q_table[state][action] += alpha * (
            reward + gamma * q_table[next_state][best_next_action] - q_table[state][action]
        )

        state = next_state
        total_reward += reward

        if terminated or truncated:
            break

    rewards.append(total_reward)
    steps_per_episode.append(t + 1)
    epsilon = max(min_epsilon, epsilon * epsilon_decay)  # Decay epsilon

    if episode % 100 == 0:
        print(f"Episode {episode}: Total Reward = {total_reward}, Steps = {t+1}")

env.close()

# Visualization
def moving_average(data, window_size=100):
    """Compute the moving average for smoothing."""
    return np.convolve(data, np.ones(window_size) / window_size, mode="valid")

plt.figure(figsize=(12, 6))

# Rewards over episodes
plt.subplot(2, 1, 1)
plt.plot(moving_average(rewards), label="Rewards (Smoothed)")
plt.title("Rewards Over Episodes")
plt.xlabel("Episode")
plt.ylabel("Total Reward")
plt.legend()

# Steps per episode
plt.subplot(2, 1, 2)
plt.plot(moving_average(steps_per_episode), label="Steps Per Episode (Smoothed)")
plt.title("Steps Over Episodes")
plt.xlabel("Episode")
plt.ylabel("Steps")
plt.legend()

plt.tight_layout()
plt.show()

# Watch the trained agent
env = gym.make("MountainCar-v0", render_mode="human")
state, info = env.reset()
state = discretize_state(state)

for t in range(200):
    action = epsilon_greedy_action(state, epsilon=0.0)  # Use learned policy
    next_state, _, terminated, truncated, _ = env.step(action)
    state = discretize_state(next_state)

    if terminated or truncated:
        break

env.close()
