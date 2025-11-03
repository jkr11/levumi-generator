def circle_digit(s: str, i: int, space=True) -> str:
  sp = ' ' if space else ''
  l = len(s)
  ll = insert_in_list(list(s), i, '(', ')')
  if i == l - 1:
    res = sp.join(k for k in ll[:-1])
    res += ll[-1]
    return res
  elif i == 0:
    res = sp.join(k for k in ll[1:])
    res = ll[0] + res
    return res
  else:
    res1 = sp.join(k for k in ll[:i])
    res2 = sp.join(k for k in ll[i + 1 :])
    return res1 + ll[i] + res2


def insert_in_str(s: str, i: int, lo: str, hi: str) -> str:
  l = len(s)
  if i == l - 1:
    output = s[:i] + lo + s[-1] + hi
  elif i == 0:
    output = lo + s[i] + hi + s[i + 1 :]
  else:
    output = s[:i] + lo + s[i] + hi + s[i + 1 :]
  return output


def insert_in_list(s: list[str], i: int, lo: str, hi: str) -> list[str]:
  l = len(s)
  if i == l - 1:
    output = s[:i] + [lo + s[-1] + hi]
  elif i == 0:
    output = [lo + s[i] + hi] + s[i + 1 :]
  else:
    output = s[:i] + [lo + s[i] + hi] + s[i + 1 :]
  return output
