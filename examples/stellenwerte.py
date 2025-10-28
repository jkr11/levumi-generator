import random
from levumi.items import multipleChoiceItem
from levumi.math import digit
import levumi.items as li
import levumi.constants as lc


NUMPAD = False

output_file = 'SWZ4test2.csv'

STELLEN = ['E', 'Z', 'H', 'T']


DIGIT_TO_INDEX = {
  'E': 0,
  'Z': 1,
  'H': 2,
  'T': 3,
}

N = 2
if NUMPAD:
  N = 81
  output_file = 'SWZ4Numpad.csv'

zahlen = list(range(10, 100))
random.shuffle(zahlen)


def stelle(x: int, s: str):
  s = s.lower()
  if s == 'e':
    return digit(x, 0)
  elif s == 'z':
    return digit(x, 1)
  elif s == 'h':
    return digit(x, 2)
  elif s == 't':
    return digit(x, 3)
  else:
    raise ValueError(f'{s} not supported')


def stellen(n):
  z = digit(n, 1)
  e = digit(n, 0)
  return z, e


def item(num : int, stelle : int) -> multipleChoiceItem:
  z, e = stellen(num)
  kat = 'Kat1' if stelle == 'e' else 'Kat2'
  if stelle == 'e':
    question = f"Welche Ziffer hat den Stellenwert Einer? <br> <b class='levumi-7xl'>{z} {e}</b>"
    correct = li.anonymous_index_answer(2)
    false = li.anonymous_index_answer(1)
  else:
    question = f"Welche Ziffer hat den Stellenwert Zehner? <br> <b class='levumi-7xl'>{z} {e}</b>"
    correct = li.anonymous_index_answer(1)
    false = li.anonymous_index_answer(2)

  return li.multipleChoiceItem(kat, question=question, correct_answer=correct, false_answers=false)


def numpad(num, stelle):
  z, e = stellen(num)
  kat = 'Kat1' if stelle == 'e' else 'Kat2'
  corr_str = ''
  if stelle == 'e':
    question = f"Welche Ziffer hat den Stellenwert Einer? <br> <b class='levumi-7xl'>{z} {e}</b>"
    correct = str(e)
    corr_str = f'{z}({e})'
  else:
    question = f"Welche Ziffer hat den Stellenwert Zehner? <br> <b class='levumi-7xl'>{z} {e}</b>"
    correct = str(z)
    corr_str = f'({z}){e}'

  return [kat, question, corr_str, correct]


def insert_in_str(s: str, i: int, lo: str, hi: str) -> str:
  output = s[:i] + lo + s[i] + hi + s[i + 1 :]
  return output


def insert_in_list(s: list[str], i: int, lo: str, hi: str) -> list[str]:
  s.reverse()  # todo: fix
  output = s[:i] + [lo + s[i] + hi] + s[i + 1 :]
  output.reverse()
  return output


def multiitem(num, s = None) -> multipleChoiceItem:
  if s is None:
    s = random.choice(STELLEN)
  numstr = list(str(num))
  index = DIGIT_TO_INDEX[s]
  numlist = insert_in_list(numstr, index, '(', ')')
  formatted = ' '.join([k for k in numlist])

  question = f"Welche Stelle ist eingekreist: <br> <b class='levumi-7xl'>{formatted}</b>"
  false_answers = STELLEN.copy()
  false_answers.remove(s)
  correct_answer = s
  return multipleChoiceItem("?", question=question, correct_answer=correct_answer, false_answers=false_answers)


def build(num, stelle):
  if NUMPAD:
    return numpad(num, stelle)
  else:
    return item(num, stelle)


einer = []
zehner = []

for i in range(0, N):
  einer.append(build(random.choice(lc.TWO_DIGIT_NUMS), 'e'))
  zehner.append(build(random.choice(lc.TWO_DIGIT_NUMS), 'z'))

all_items = einer + zehner
random.shuffle(all_items)

filename = "examples/test_muli.csv"

for i in range(5):
  it = multiitem(random.choice(lc.FOUR_DIGIT_NUMS))
  it.write(filename)
