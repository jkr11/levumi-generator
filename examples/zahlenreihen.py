import levumi.items as li
import levumi.constants as lc
import random

CATEGORY_MAP = {
  1: {'asc': True, 'dist': 1, 'op': 1},
  2: {'asc': True, 'dist': 2, 'op': 1},
  3: {'asc': True, 'dist': 1, 'op': 2},
  4: {'asc': True, 'dist': 2, 'op': 2},
  5: {'asc': True, 'dist': 1, 'op': 3},
  6: {'asc': True, 'dist': 2, 'op': 3},
  7: {'asc': False, 'dist': 1, 'op': 1},
  8: {'asc': False, 'dist': 2, 'op': 1},
  9: {'asc': False, 'dist': 1, 'op': 2},
  10: {'asc': False, 'dist': 2, 'op': 2},
  11: {'asc': False, 'dist': 1, 'op': 3},
  12: {'asc': False, 'dist': 2, 'op': 3},
}


def question(x: str) -> str:
  return (
    'Welche Zahl passt? Vervollständige die Zahlenreihe.<br><br>'
    'Tipp: Wenn du eine falsche Zahl angeklickt hast, kannst du eine andere Zahl anklicken.<br>'
    f'{x}'
  )


def gen_items(category: int) -> list[li.multipleChoiceItem]:
  params = CATEGORY_MAP[category]
  asc, dist, op = params['asc'], params['dist'], params['op']
  items = []
  if asc:
    initial_digits = list(range(1, 9)) if dist == 1 else list(range(1, 7))
  else:
    initial_digits = list(range(2, 11)) if dist == 1 else list(range(6, 11))

  for dig in initial_digits:
    triple = (
      list(range(dig, dig + 3 * dist, dist)) if asc else list(range(dig, dig - 3 * dist, -dist))
    )

    assert len(triple) == 3
    correct_answer = triple[op - 1]
    triple_str = [str(a) for a in triple]

    triple_str[op - 1] = '_'

    other_nums = [
      li.to_indexed_answer(str(a), 1)
      for a in list(range(1, 11))
      if a != correct_answer and a not in triple
    ]
    false_answers = random.sample(other_nums, 4)

    q_text = "<b class='levumi-7xl'>" + ' '.join(triple_str) + '</b>'

    items.append(
      li.multipleChoiceItem(
        str(category),
        '',
        question(q_text),
        li.to_indexed_answer(str(correct_answer), 1),
        false_answers,
      )
    )

  return items


output_file = 'examples/output/zahlenreihen.csv'

items = []
for cat in range(1, 13):
  items.extend(gen_items(cat))

assert len(items) == 84, 'Len not 84 something went wrong.'


random.shuffle(items)
li.write_items(items, output_file, mode='w')
