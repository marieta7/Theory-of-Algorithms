def compute_transition(pattern, alphabet):
    m = len(pattern)
    transition = {}
    for state in range(m + 1):
        transition[state] = {}
        for char in alphabet:
            k = min(m + 1, state + 2)
            current = pattern[:state] + char
            while True:
                k -= 1
                if current.endswith(pattern[:k]):
                    break
            transition[state][char] = k
    return transition
def finite_automata(text, pattern):
    alphabet = set(text) | set(pattern)
    transition = compute_transition(pattern, alphabet)
    state = 0
    m = len(pattern)
    for i in range(len(text)):
        state = transition[state][text[i]]
        if state == m:
            print("Pattern found at index:", i - m + 1)

text = input("Enter text: ")
pattern = input("Enter pattern: ")
finite_automata(text, pattern)



# Finite Automata String Matching
# Preprocessing Time Complexity: O(m^3 * |Σ|)
# Matching Time Complexity: O(n)
# Space Complexity: O(m * |Σ|) for the transition table
