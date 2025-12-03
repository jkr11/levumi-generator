import random
from levumi.math import digit
import levumi.items as li
import levumi.constants as lc
import levumi.util as lu
from levumi.util import bold_index
import levumi.html_utils as lhtml

OUTPUT_PATH = 'examples/bilder/stellenwerte/'

ALL_NUMS = lc.TWO_DIGIT_NUMS + lc.THREE_DIGIT_NUMS + lc.FOUR_DIGIT_NUMS

STELLEN_DEZIMAL_1 = ['Zehntel']
STELLEN_DEZIMAL_2 = STELLEN_DEZIMAL_1 + ['Hundertstel']
STELLEN_DEZIMAL_3 = STELLEN_DEZIMAL_2 + ['Tausendstel']
STELLEN_DEZIMAL_4 = STELLEN_DEZIMAL_3 + ['Zehntausendstel']

DEZIMAL_TO_INDEX = {
  'Z': 1,
  'H': 2,
  'T': 3,
}

STELLEN_2_LANG = ['Einer', 'Zehner']
STELLEN_3_LANG = STELLEN_2_LANG + ['Hunderter']
STELLEN_4_LANG = STELLEN_3_LANG + ['Tausender']

STELLEN_2 = ['E', 'Z']
STELLEN_3 = STELLEN_2 + ['H']
STELLEN_4 = STELLEN_3 + ['T']

LEN_TO_DIGITS = {
  2: STELLEN_2,
  3: STELLEN_3,
  4: STELLEN_4,
}


DIGIT_TO_INDEX = {
  'E': 0,
  'Z': 1,
  'H': 2,
  'T': 3,
}

DIGIT_TO_STR_INDEX: dict[int, int] = {3: 0, 2: 1, 1: 2, 0: 3}


def stelle(x: int, s: str) -> int:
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


def stellen(n) -> tuple[int, int]:
  z = digit(n, 1)
  e = digit(n, 0)
  return z, e


@DeprecationWarning
def item(num: int, stelle: int) -> li.multipleChoiceItem:
  z, e = stellen(num)
  kat = 'Kat1' if stelle == 'e' else 'Kat2'
  if stelle == 'e':
    question = f"Welche Ziffer hat den Stellenwert Einer? <br> <b class='levumi-7xl'>{z} {e}</b>"
    correct = li.Buttons.empty_button(2)
    false = li.Buttons.empty_button(1)
  else:
    question = f"Welche Ziffer hat den Stellenwert Zehner? <br> <b class='levumi-7xl'>{z} {e}</b>"
    correct = li.Buttons.empty_button(1)
    false = li.Buttons.empty_button(2)

  return li.multipleChoiceItem(kat, question=question, correct_answer=correct, false_answers=false)


# TODO: convert to multiitem answer
def numpad(num, stelle) -> li.textaufgabeItem:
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

  return li.textaufgabeItem(kat, question, corr_str, correct)


# ------------------- Ganzzahlig Stelle von markierung bestimmen -------------------
def multiitem(num, s=None, image=True, use_long=False) -> li.multipleChoiceItem:
  STELLEN_MAP = {
    2: (STELLEN_2_LANG if use_long else STELLEN_2),
    3: (STELLEN_3_LANG if use_long else STELLEN_3),
    4: (STELLEN_4_LANG if use_long else STELLEN_4),
  }
  numstr = str(num)
  L = len(numstr)
  STELLEN = STELLEN_MAP[L]
  stellen = range(1, L + 1)
  if s is None:
    s = random.choice(stellen)
  index = L - 1 - s

  question = 'Welche Stelle ist eingekreist?'

  false_answers, correct_answer = li.false_answer_ordered(STELLEN, STELLEN[s], reverse=True)

  return li.multipleChoiceItem(
    '1',
    image_path=lu.create_circled_digit_image(num, index, OUTPUT_PATH + f'{num}_{index}.png'),
    question=question,
    correct_answer=correct_answer,
    false_answers=false_answers,
  )


def rand_float(digits, decimals):
  low = 10 ** (digits - 1)
  high = 10**digits - 1
  n = random.uniform(low, high)
  n = round(n,decimals)
  return n


def multiitem_decimal(numstr: float|str, s=None, use_long=False) -> li.multipleChoiceItem:
  if isinstance(numstr, float):
    numstr = str(numstr)
  print(f"USING NUM: {numstr}")
  _,n = numstr.split(".")
  n_decimals = len(n)
  print(n_decimals)
  STELLEN_DEZIMAL_MAP = {
    2 : STELLEN_DEZIMAL_2,
    3 : STELLEN_DEZIMAL_3,
    4 : STELLEN_DEZIMAL_4
  }
  STELLEN = STELLEN_DEZIMAL_MAP[n_decimals]
  if s is None:
    s = random.choice(STELLEN)
  digit_label = s[0]
  decimal_index = DEZIMAL_TO_INDEX[digit_label]

  question = 'Welche Stelle nach dem Dezimalpunkt ist eingekreist?'

  false_answers, correct_answer = li.false_answer_ordered(STELLEN, s, reverse=True)

  imgname = f'{numstr.replace(".", "")}_{decimal_index}.png'
  imgpath = lu.create_circled_decimal_digit_image(numstr, decimal_index, OUTPUT_PATH + imgname)

  return li.multipleChoiceItem(
    '1',
    image_path=imgpath,
    question=question,
    correct_answer=correct_answer,
    false_answers=false_answers,
  )


def generic_main():
  config = {
    'swz_3_kurz.csv': {'n': 3, 'use_long': False},
    'swz_3_lang.csv': {'n': 3, 'use_long': True},
    'swz_4_kurz.csv': {'n': 4, 'use_long': False},
    'swz_4_lang.csv': {'n': 4, 'use_long': True},
  }
  NUM_ITEMS = 10
  DIR = 'examples/output/'

  samples_by_n = {}
  digits_by_n = {}

  for filename, kwargs in config.items():
    n = kwargs['n']
    use_long = kwargs['use_long']
    if n not in samples_by_n:
      if n == 3:
        nums = lc.THREE_DIGIT_NUMS
      elif n == 4:
        nums = lc.FOUR_DIGIT_NUMS

      samples_by_n[n] = random.sample(nums, NUM_ITEMS)

      digits_by_n[n] = [random.choice(range(1, n + 1)) for _ in range(NUM_ITEMS)]

    samples = samples_by_n[n]
    digs = digits_by_n[n]

    print(digs)
    items = []
    for n, d in zip(samples, digs):
      item = multiitem(n, s=d - 1, image=True, use_long=use_long)
      items.append(item)
    li.write_items(items=items, filename=DIR + filename, mode='w')


CAT_MAP_DECIMAL = {
  1: {'vk': 1, 'nk': 2},
  2: {'vk': 2, 'nk': 2},
  3: {'vk': 3, 'nk': 2},
  4: {'vk': 1, 'nk': 3},
  5: {'vk': 2, 'nk': 3},
  6: {'vk': 3, 'nk': 3},
  #7: {'vk': 1, 'nk': 4},
  #8: {'vk': 2, 'nk': 4},
}


def rand_float_str(digits, decimals):
    int_part = random.randint(10**(digits-1), 10**digits - 1)
    frac_part = random.randint(0, 10**decimals - 1)
    return f"{int_part}.{frac_part:0{decimals}d}"

def main_dezimalzahlen(cat):
  NUM_ITEMS = 10
  DIR = 'examples/output/'
  items = []
  vk = CAT_MAP_DECIMAL[cat]["vk"]
  nk = CAT_MAP_DECIMAL[cat]["nk"]
  NUMS = [rand_float_str(vk, nk) for _ in range(NUM_ITEMS)]
  for n in NUMS:
    it = multiitem_decimal(n)
    items.append(it)
  li.write_items(items=items, filename=DIR + 'swz_dezimal.csv', mode='a')


if __name__ == '__main__':
  for i in range(1,6):
    main_dezimalzahlen(i)
