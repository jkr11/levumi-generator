def digit(x: int, n: int) -> int:
  """
  Retunrs the nth digit of a number x.

  Params:
    x : int
    n : int
  """
  if len(str(x)) > n:
    raise ValueError(f'x must have more than {n} digits but had {len(str(x))}')
  return x // 10**n % 10


SEQUENCE_TYPES = {
  'arithmetic': lambda start, step, n: [start + i * step for i in range(n)],
  'geometric': lambda start, ratio, n: [start * (ratio**i) for i in range(n)],
  'quadratic': lambda start, step, n: [(start + i * step) ** 2 for i in range(n)],
  'cubic': lambda start, step, n: [(start + i * step) ** 3 for i in range(n)],
  'square_plus_one': lambda start, step, n: [(start + i * step) ** 2 + 1 for i in range(n)],
  'custom': lambda func, xs: [func(x) for x in xs],
}


def generate_sequence(seq_type: str, n_terms: int = 3, **kwargs) -> list[int]:
  if seq_type not in SEQUENCE_TYPES:
    raise ValueError(f'Unknown sequence type: {seq_type}')

  func = SEQUENCE_TYPES[seq_type]

  if seq_type == 'custom':
    return func(kwargs['func'], kwargs['xs'])

  start = kwargs.get('start', 1)
  step = kwargs.get('step', 1)
  return func(start, step, n_terms)