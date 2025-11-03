def digit(x: int, n: int) -> int:
  """
  Retunrs the nth digit of a number x.

  Params:
    x : int 
    n : int
  """
  if len(str(x)) > n:
    raise ValueError(f"x must have more than {n} digits but had {len(str(x))}")
  return x // 10**n % 10
