import os
import re
from typing import List
import levumi.items as li

all_items = [1, 2, 3, 4, 5]


def build_items(directory: str) -> List[li.multipleChoiceItem]:
  kat_files = [f for f in os.listdir(directory) if f.startswith('Kat_')]

  items: List[li.multipleChoiceItem] = []

  for filename in kat_files:
    ########
    pattern = r'(\d+)._?(\d)'
    match = re.search(pattern, filename)
    if match is None:
      raise ValueError(f'No match of form Kat_ found in file: {filename}')
    category = match.group(1)
    amount = match.group(2)
    #########
    correct_amount = int(amount)
    false_answers = [str(a) for a in all_items if a != correct_amount]
    question = 'Wie viele siehst du? Klicke die richtige Zahl an!'
    item = li.multipleChoiceItem(
      category=category,
      image_path=filename,
      question=question,
      correct_answer=str(correct_amount),
      false_answers=false_answers,
    )
    items.append(item)
  return items


if __name__ == '__main__':
  input_directory = 'examples/bilder'
  output_csv_path = 'examples/output/mene_lehrer.csv'

  items = build_items(input_directory)
  for it in items:
    it.to_teacher_test()
  li.write_items(items=items, filename=output_csv_path, mode="w")

  print(f'CSV file has been written to {output_csv_path}')
