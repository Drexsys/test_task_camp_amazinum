PROBABILITY = [0.12, 0.27, 0.21, 0.96]
FLIPS_RESULT = ['H', 'H', 'H', 'T', 'H', 'T', 'H', 'H', 'H']

def solve_coin_probability():
    p = [0.25, 0.25, 0.25, 0.25]
    result = []

    for res in FLIPS_RESULT:
        post_p = []

        for (i, prob) in enumerate(PROBABILITY):
            post_p.append(p[i] * (prob if res == 'H' else 1.0 - prob))

        p = [p / sum(post_p) for p in post_p]

        h_probability = 0
        for (p_el, prob) in zip(p, PROBABILITY):
            h_probability += p_el * prob

        result.append(round(h_probability, 2))

    return result

if __name__ == '__main__':
    print(solve_coin_probability())
