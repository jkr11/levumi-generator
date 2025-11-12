import random
from levumi.math import digit
import levumi.items as li
import levumi.constants as lc
import levumi.util as lu
from levumi.util import bold_index
import levumi.html_utils as lhtml

OUTPUT_PATH = "examples/bilder/stellenwerte/"

ALL_NUMS = lc.TWO_DIGIT_NUMS + lc.THREE_DIGIT_NUMS + lc.FOUR_DIGIT_NUMS



STELLEN_2 = ['E', 'Z']
STELLEN_3 = ['E', 'Z', 'H']
STELLEN_4 = ['E', 'Z', 'H', 'T']

STELLEN_4_LANG = ['Einer', 'Zehner', 'Hundert', 'Tausend']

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


def multiitem(num, s=None, image=True) -> li.multipleChoiceItem:
  STELLEN = LEN_TO_DIGITS[len(str(num))]
  if s is None:
    s = random.choice(STELLEN)
  numstr = str(num)
  index = len(numstr) - 1 - DIGIT_TO_INDEX[s]
  formatted = bold_index(numstr, index)

  if image:
    question = f'Welche Stelle ist eingekreist: <br> {lhtml._levumi_size(lhtml._bold_span(formatted), 7)}'  # TODO: we use images for testing right now.
  else:
    question = 'Welche Stelle ist eingekreist?'
  false_answers = li.false_answer(STELLEN, s, rand=True)
  return li.multipleChoiceItem(
    '1',
    image_path=lu.create_circled_digit_image(num, index, OUTPUT_PATH+f'{num}_{index}.png') if image else '',
    question=question,
    correct_answer=s,
    false_answers=false_answers,
  )


if __name__ == '__main__':
  filename = 'examples/output/test_muli.csv'

  items = []
  for i in range(20):
    it = multiitem(random.choice(ALL_NUMS))
    items.append(it)
  li.write_items(items=items, filename=filename, mode='w')
