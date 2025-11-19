import random

EMPTY_CHAR_U2003 = ' '
ONE_DIGIT_NUMS =    list(range(0, 10))
TWO_DIGIT_NUMS =    list(range(10, 100))
THREE_DIGIT_NUMS =  list(range(100, 1000))
FOUR_DIGIT_NUMS =   list(range(1000, 10000))

N_DIGIT_MAP = {
  1 : ONE_DIGIT_NUMS,
  2 : TWO_DIGIT_NUMS, 
  3 : THREE_DIGIT_NUMS, 
  4 : FOUR_DIGIT_NUMS, 
}

import random

def sample_digits_weighted(weight_map, n_list, n):
    """
    weight_map: {digit_length: weight}  OR None for equal weights.
    n_list:     digit lengths to sample from.
    n:          number of values to generate.
    """

    if weight_map is None:
        weights = [1] * len(n_list)
    else:
        weights = [weight_map[d] for d in n_list]

    results = []

    for _ in range(n):
        digit_len = random.choices(n_list, weights=weights, k=1)[0]

        pool = N_DIGIT_MAP[digit_len]
        results.append(random.choice(pool))

    return results



if __name__ == "__main__":
  weight_map = {1 : 0.25, 2 : 0.25, 3 : 0.25, 4 : 0.25}
  print(sample_digits_weighted(weight_map, n_list = [1,2,3,4], n = 20))
