from collections import defaultdict

def left_factor(grammar):
    new_grammar = {}
    
    for nt, productions in grammar.items():
        prefix_map = defaultdict(list)

        for prod in productions:
            prefix_map[prod[0]].append(prod)

        new_productions = []
        
        for prefix, group in prefix_map.items():
            if len(group) > 1:
                new_nt = nt + "'"
                new_productions.append(prefix + new_nt)

                suffix_list = []
                for g in group:
                    suffix = g[1:] if len(g) > 1 else "ε"
                    suffix_list.append(suffix)

                new_grammar[new_nt] = suffix_list
            else:
                new_productions.append(group[0])

        new_grammar[nt] = new_productions

    return new_grammar
n = int(input("Enter number of productions: "))
grammar = {}
for i in range(n):
    prod = input("Enter production: ")
    left, right = prod.split("->")
    grammar[left] = right.split("|")
factored = left_factor(grammar)
print("\nLeft Factored Grammar:")
for nt in factored:
    print(nt + " -> " + " | ".join(factored[nt]))