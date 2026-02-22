import itertools

def get_safe_next_states(state, dice):
    """Pre-calculates all unique safe normalized states for a specific roll."""
    moves = dice if len(dice) == 4 else [dice[0], dice[1]]
    possible_outcomes = set()
    
    # Check all permutations of assigning dice to men
    for assignment in itertools.product(range(5), repeat=len(moves)):
        new_positions = list(state)
        for i, man_idx in enumerate(assignment):
            new_positions[man_idx] += moves[i]
        
        # Blot Check
        counts = {}
        for pos in new_positions:
            counts[pos] = counts.get(pos, 0) + 1
        
        if not any(c == 1 for c in counts.values()):
            # Normalize to relative state
            low = min(new_positions)
            norm = tuple(sorted(p - low for p in new_positions))
            possible_outcomes.add(norm)
    return list(possible_outcomes)

def expedited_global_solver(sides=6):
    # 1. Setup dice outcomes
    outcomes = []
    for d1 in range(1, sides + 1):
        for d2 in range(1, sides + 1):
            outcomes.append((d1, d2) if d1 != d2 else (d1, d1, d1, d1))
    prob = 1.0 / (sides * sides)

    # 2. Discovery Phase: Find all reachable safe states
    # This prevents the loop from growing indefinitely
    initial_state = (0, 0, 0, 0, 0)
    visited_states = {initial_state}
    queue = [initial_state]
    transitions = {}

    print(f"Mapping state space for d{sides}...")
    while queue:
        curr = queue.pop(0)
        transitions[curr] = []
        for dice in outcomes:
            next_s = get_safe_next_states(curr, dice)
            transitions[curr].append(next_s)
            for ns in next_s:
                if ns not in visited_states:
                    visited_states.add(ns)
                    queue.append(ns)
    
    print(f"Total reachable safe states: {len(visited_states)}")

    # 3. Value Iteration Phase
    # V(s) is the expected number of rolls from state s
    V = {s: 0.0 for s in visited_states}
    
    for iteration in range(1, 1001):
        new_V = {}
        max_diff = 0
        
        for s in visited_states:
            expected_val = 1.0  # The current roll itself
            for next_states_for_roll in transitions[s]:
                if next_states_for_roll:
                    # GLOBAL OPTIMAL: Pick state with highest future value
                    best_future = max(V[ns] for ns in next_states_for_roll)
                    expected_val += prob * best_future
                else:
                    # No safe moves: future value is 0
                    expected_val += prob * 0.0
            
            new_V[s] = expected_val
            max_diff = max(max_diff, abs(new_V[s] - V[s]))
        
        V = new_V
        if iteration % 10 == 0:
            print(f"Iteration {iteration}, Convergence: {max_diff:.10f}")
        if max_diff < 1e-11:
            break

    return V[initial_state]

# Execute
result_d6 = expedited_global_solver(6)
print("-" * 30)
print(f"ABSOLUTE OPTIMAL EXPECTED VALUE (d6): {result_d6:.8f}")