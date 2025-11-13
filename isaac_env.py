import gymnasium as gym
from gymnasium import spaces
import numpy as np

class IsaacGymEnv(gym.Env):
    metadata = {"render.modes": ["human"]}

    def __init__(self):
        super().__init__()
        self.action_space = spaces.Discrete(4)
        self.observation_space = spaces.Box(low=0, high=1, shape=(4, 4), dtype=np.float32)
        self.reset()

    def reset(self):
        self.grid = np.zeros((4, 4))
        self.agent_pos = [0, 0]
        self.grid[0, 0] = 1  # Agent position
        self.grid[3, 3] = 0.5  # Goal
        return self.grid.copy(), {}

    def step(self, action):
        if action == 0 and self.agent_pos[0] > 0:  # up
            self.agent_pos[0] -= 1
        elif action == 1 and self.agent_pos[0] < 3:  # down
            self.agent_pos[0] += 1
        elif action == 2 and self.agent_pos[1] > 0:  # left
            self.agent_pos[1] -= 1
        elif action == 3 and self.agent_pos[1] < 3:  # right
            self.agent_pos[1] += 1

        self.grid = np.zeros((4, 4))
        self.grid[self.agent_pos[0], self.agent_pos[1]] = 1
        self.grid[3, 3] = 0.5

        reward = -0.1
        done = False
        if self.agent_pos == [3, 3]:
            reward = 10
            done = True

        return self.grid.copy(), reward, done, {}

    def render(self):
        print(self.grid)

    def close(self):
        pass

# TEST
if __name__ == "__main__":
    env = IsaacGymEnv()
    env.render()  # <-- STAMPA LA GRIGLIA
    obs, reward, done, _ = env.step(3)  # right
    env.render()
