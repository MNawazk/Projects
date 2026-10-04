import random
from collections import deque

class ReplayMemory():

    def __init__(self,max_len,seed=None):
        self.memory=deque([],maxlen=max_len)
    
    # to add experience in experience Replay
    def append(self,new_exp):
        self.memory.append(new_exp)

    # to get sample
    def sample(self,sample_size):
        return random.sample(self.memory,sample_size)
    
    # to get len

    def __len__(self):
        return len(self.memory)