#Simulation method

import numpy as np
import itertools

def get_all_move_combinations(men, moves):
    possible_states = []
    
    for assignment in itertools.product(range(5), repeat=len(moves)):
        new_men = list(men)
        for move_idx, man_idx in enumerate(assignment):
            new_men[man_idx] += moves[move_idx]
        possible_states.append(tuple(sorted(new_men)))
    return set(possible_states)

def has_blot(state):
    counts = {}
    for pos in state:
        if pos == 0: continue
        counts[pos] = counts.get(pos, 0) + 1
    return any(c == 1 for c in counts.values())

def sim_optimal():
    men = (0, 0, 0, 0, 0)
    rolls = 0
    while True:
        rolls += 1
        d1, d2 = np.random.randint(1, 3), np.random.randint(1, 3)
        moves = [d1, d2] if d1 != d2 else [d1, d1, d1, d1]
        
        all_possible_next_states = get_all_move_combinations(men, moves)
        
        safe_states = [s for s in all_possible_next_states if not has_blot(s)]
        
        if safe_states:
            men = safe_states[0] 
        else:
            return rolls

def main(num_trials):
    results = [sim_optimal() for _ in range(num_trials)]
    return np.mean(results)

print(f"{main(1000000):.6f}")