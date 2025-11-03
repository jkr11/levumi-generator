import levumi.items as li
import levumi.constants as lc
import random


NUMS = list(range(1, 10))


def gen_item(asc: bool, dist: int, op: int):
  items = []

  def question(x) -> str:
    return f'Welche Zahl passt? Vervollständige die Zahlenreihe. <br><br> Tipp: Wenn du eine falsche Zahl angeklickt hast, kannst du eine andere Zahl anklicken. <br> {x}'

  if asc:
    print('Ascending')

    if dist == 1 and op == 1:
      initial_digits = list(range(1, 9))
      category = 1
    elif dist == 2 and op == 1:
      initial_digits = list(range(1, 7))
      category = 2
    elif dist == 1 and op == 2:
      initial_digits = list(range(1, 9))
      category = 3
    elif dist == 2 and op == 2:
      initial_digits = list(range(1, 7))
      category = 4
    elif dist == 1 and op == 3:
      initial_digits = list(range(1, 9))
      category = 5
    elif dist == 2 and op == 3:
      initial_digits = list(range(1, 7))
      category = 6

  elif not asc:
    if dist == 1 and op == 1:
      initial_digits = list(range(2, 11))
      category = 7
    elif dist == 2 and op == 1:
      initial_digits = list(range(6, 11))
      category = 8
    elif dist == 1 and op == 2:
      initial_digits = list(range(2, 11))
      category = 9
    elif dist == 2 and op == 2:
      initial_digits = list(range(6, 11))
      category = 10
    elif dist == 1 and op == 3:
      initial_digits = list(range(2, 11))
      category = 11
    elif dist == 2 and op == 3:
      initial_digits = list(range(6, 11))
      category = 12

  print('Initial digits: ', initial_digits)
  for dig in initial_digits:
    print(f'For digit: {dig}')
    if not asc:
      triple = list(range(dig, dig - 3 * dist, -dist))
    else:
      triple = list(range(dig, dig + 3 * dist, dist))
    print('Triple: ', triple)
    assert len(triple) == 3
    correct_answer = triple[op - 1]
    triple_str = [str(a) for a in triple]
    other_nums = [
      li.to_indexed_answer(str(a), 1) for a in NUMS if a != correct_answer and a not in triple
    ]
    false_answers = random.sample(other_nums, 4)
    triple_str[op - 1] = '_'

    items.append(
      li.multipleChoiceItem(
        str(category),
        '',
        question("<b class='levumi-7xl'>" + ' '.join(k for k in triple_str) + '</b>'),
        li.to_indexed_answer(str(correct_answer), 1),
        false_answers,
      )
    )

  print('Amount of items: ', len(items), f'{asc}, {dist}, {op}')
  return items


output_file = 'examples/output/zahlenreihen.csv'

items = []
for asc in [True, False]:
  for dist in [1, 2]:
    for op in [1, 2, 3]:
      items.extend(gen_item(asc, dist, op))


random.shuffle(items)
li.write_items(items, output_file, mode='w')
