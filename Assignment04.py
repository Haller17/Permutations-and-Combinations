# Discrete Structures (CSCI 220)
# July 2024
# Assignment 4 - Permutations and Combinations
# Andrew Haller

import texttable


def my_fact(n):
    if n < 0:
        return 1
    elif n == 0:
        return 1
    elif n == 1:
        return 1
    else:
        return n * my_fact(n - 1)


def my_perm(n, r):
    if r > n:
        return 0
    else:
        return int(my_fact(n) / my_fact(n - r))


def my_comb(n, r):
    if r > n:
        return 0
    else:
        return int(my_perm(n, r) / my_perm(r, r))


def print_table(title, headers, data, alignments):
    rows = [headers] + data
    tt = texttable.Texttable(0)
    tt.set_cols_align(alignments)
    tt.add_rows(rows, header=True)
    table = title + "\n" + tt.draw()
    print(table)


def print_perm_comb_table(title, n, func):
    headers = [""] + [f"r={r}" for r in range(n + 1)]
    data = [[f"n={i}"] + [func(i, j) for j in range(n + 1)] for i in range(n + 1)]
    alignments = ['l'] + (['r'] * (n + 1))
    print_table(title, headers, data, alignments)


def main():
    n = 10
    title = "Permutations"
    print_perm_comb_table("Permutations", n, my_perm)
    print_perm_comb_table("Combinations", n, my_comb)


if __name__ == "__main__":
    main()
