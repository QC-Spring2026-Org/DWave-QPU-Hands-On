import dimod
from neal import SimulatedAnnealingSampler

#My attempt at a altruistic game theory model
#Lets find the optimal number of rude, altruistic, and neutral people
#Rude fights with Rude giving a score of 1
#Neutral with Neutral gives a score of 0
#Altruistic and another altruistic benefit -1
#Rude + altruistic = 2 (not favored)
#Neutral + Altruistic = -.5
#Rude + neutral = .5
# 0 = alt | 1 = neutral | 2 = rude

# P1 = {(0,0): -1, (0,1): -.5, (0,2): 2, (1,1): 0, (1,2): .5, (2,2): 1}

# sampler = SimulatedAnnealingSampler()
# sampleset = sampler.sample_qubo(Q) 
# print(sampleset)

# Issue-concept of how it works is right, the concept is wrong for QUBO...

#----
# ChatGPT Help Under This:
Q = {}
P = 10 # Pentalty weight 

# This tells us that person 1 can choose only 1 response
Q[(0, 0)] = -P
Q[(1, 1)] = -P
Q[(2, 2)] = -P

Q[(0, 1)] = 2*P
Q[(0, 2)] = 2*P
Q[(1, 2)] = 2*P

# Person 2 can choose a certain response
Q[(3, 3)] = -P
Q[(4, 4)] = -P
Q[(5, 5)] = -P

Q[(3, 4)] = 2*P
Q[(3, 5)] = 2*P
Q[(4, 5)] = 2*P


# Interactions I previously listed:
# altruistic – altruistic
Q[(0, 3)] = -1

# neutral – altruistic
Q[(1, 3)] = -0.5
Q[(0, 4)] = -0.5

# rude – altruistic
Q[(2, 3)] = 2
Q[(0, 5)] = 2

# rude – neutral
Q[(2, 4)] = 0.5
Q[(1, 5)] = 0.5

# rude – rude
Q[(2, 5)] = 1

sampler = SimulatedAnnealingSampler()
sampleset = sampler.sample_qubo(Q, num_reads=20)

print(sampleset)