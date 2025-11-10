from typing import Union, List, Callable, Sequence
from abc import abstractmethod, ABC
from enum import Enum
import levumi.html_utils as html_utils
from levumi.constants import EMPTY_CHAR_U2003
import random


class MathOperator(str, Enum):
  add = '+'
  sub = '-'
  mul = '*'
  div = '/'

  def _to_func(self) -> Callable[[int, int], int]:
    if self == MathOperator.add:
      return int.__add__
    elif self == MathOperator.sub:
      return int.__sub__
    elif self == MathOperator.mul:
      return int.__mul__
    else:
      return int.__floordiv__  # floordiv, no math ops with fractions yet


class LevumiItem(ABC):
  @abstractmethod
  def to_item_tuple(self) -> List[str]: ...

  @abstractmethod
  def __str__(self) -> str: ...

  def write(self, filename: str, mode: str = 'a') -> None:
    """
    Writes an LevumiItem to a csv file. We write the text directly to files as to prevent quote errors.

    Params:

      filename: Needs to be of the form name.csv, no other extensions allowed.

      mode: whether to append to an existing file or to overwrite from the beginning.
    """
    _, ext = filename.split(".")
    if ext not in ["csv"]:
      raise ValueError(f"Can only write to csv files, but was {filename} with extension {ext}")
    if '\n' in "".join(it for it in self.to_item_tuple()):
      raise ValueError("Items must not contain newline characters.")

    itemstr = ';'.join(it for it in self.to_item_tuple()) + '\n'
    if mode not in ['a', 'w']:
      raise ValueError("mode not in append ('a') or write ('w')")
    else:
      with open(filename, mode=mode, encoding='utf-8') as file:
        file.write(itemstr)


class mathItem(LevumiItem):
  category: Union[str, int]
  position1: int
  position2: int
  position3: int
  operator: MathOperator
  pos: int

  def __init__(
    self,
    category: str,
    position1: int,
    position2: int,
    position3: int,
    operator: MathOperator,
    pos: int,
  ) -> None:
    self.category = category
    self.position1 = position1
    self.position2 = position2
    self.position3 = position3
    self.operator = operator
    func = self.operator._to_func()
    if func(position1, position2) != position3:
      raise ValueError(f'{position1} {operator.value} {position2} == {position3} must be true.')
    if pos in [1, 2, 3]:
      self.pos = pos
    else:
      raise ValueError(f'pos must be in [1,2,3] but was {pos}')

  def to_item_tuple(self) -> List[str]:
    return [str(self.category), str(self.position1), str(self.position2), str(self.operator.value), str(self.position3)]

  def __str__(self):
    total_op = ''
    if self.pos == 1:
      total_op = (
        f'({self.position1}) {str(self.operator.value)} {self.position2} = {self.position3}'
      )
    elif self.pos == 2:
      total_op = (
        f'{self.position1} {str(self.operator.value)} ({self.position2}) = {self.position3}'
      )
    elif self.pos == 3:
      total_op = (
        f'{self.position1} {str(self.operator.value)} {self.position2} = ({self.position3})'
      )
    else:
      raise ValueError(f'pos has to be either 1, 2 or 3 but was {self.pos}')
    return f'{self.category}: ' + total_op


class multipleChoiceItem(LevumiItem):
  category: Union[str, int]
  image_path: Union[str, None]
  question: Union[str, None]
  correct_answer: Union[str, int]
  false_answers: Union[str, List[str]]

  def __init__(
    self,
    category: str = '',
    image_path: str = '',
    question: str = '',
    correct_answer: str = '',
    false_answers: Union[str, List[str]] = [''],
  ) -> None:
    if isinstance(category, str):
      self.category = category

    self.validate_image_path(image_path)  # TODO: write as one validation function?
    self.image_path = image_path

    self.validate_question(question)
    self.question = question

    if self.question == self.image_path == '':
      raise ValueError(
        f'Either image_path or question have to be provided, but both were {question}'
      )

    if correct_answer == '':
      raise ValueError(f'Correct answer must be provided but was {correct_answer}')
    self.correct_answer = correct_answer

    if isinstance(false_answers, str):
      false_answers = [false_answers]
    if len(false_answers) == 0:
      raise ValueError('At least one false answer must be provided')
    self.false_answers = false_answers

  def to_item_tuple(self) -> List[str]:
    false_answer_string = '|'.join([str(f) for f in self.false_answers])
    item = [
      str(self.category),
      self.image_path,
      self.question,
      str(self.correct_answer),
      false_answer_string,
    ]
    return item

  def validate_question(self, question: str) -> None:
    if not isinstance(question, str):
      raise ValueError(f'question must be string but was {__class__(question)})')
    html_utils.validate_html(question)

  def validate_image_path(self, image_path: str) -> None:
    if image_path == '':
      return

    if not isinstance(image_path, str):
      raise ValueError('image path must be string')

    if '/' in image_path or '\\' in image_path:
      raise ValueError(
        f'image_path must be a top level path to the image, not in a folder but was {image_path}.'
      )

    split = image_path.split('.')
    if len(split) > 2:
      raise ValueError(
        f'image_path must be as follows: Name.Extension, where extension is int [.JPG, .PNG, .GIF] but was {image_path}'
      )
    _, ext = split
    if ext.lower() not in ['jpg' , 'png' , 'gif']:
      raise ValueError(f'file extension must be in [.jpg, .png, .gif] but was .{ext}')

  def __str__(self) -> str:
    return str(self.to_item_tuple())


class audioTestItem(LevumiItem):
  pass


class textaufgabeItem(LevumiItem):
  category: str
  question: str
  shorthand: str
  correct_answer: Union[int, str]

  def __init__(self, category='', question='', shorthand='', correct_answer=''):
    self.category = category
    if question == '':
      raise ValueError('Textaufgaben müssen eine Frage enthalten.')
    self.question = question
    self.shorthand = shorthand
    if correct_answer == '':
      raise ValueError('Textaufgabe müssen eine korrekte Antwort enthalten.')
    self.correct_answer = correct_answer

  def to_item_tuple(self) -> List[str]:
    return [str(self.category), self.question, self.shorthand, str(self.correct_answer)]

  def __str__(self) -> str:
    return str(self.to_item_tuple())


def to_indexed_answer(answer: str, index: int) -> str:
  return f'{{"text": "{answer}", "index" : {index}}}'


def anonymous_index_answer(index: int) -> str:
  return to_indexed_answer(EMPTY_CHAR_U2003, index)


def false_answer(all_answers: list, correct_answer, rand=False) -> list:
  """
  Splits the correct answer from the false answers

  Returns: A list of false answers.
  """
  false_answers = all_answers.copy()
  false_answers.remove(correct_answer)
  if rand:
    random.shuffle(false_answers)
  return false_answers

# Need covariant Sequence here for inheritance, use a TypeVar if any change should make this mutable
def write_items(items: Sequence[LevumiItem], filename: str, mode='a') -> None:
  """
  Writes a list of LevumiItems to a csv file.  
  """
  _, ext = filename.split(".")
  if ext not in ["csv"]:
    raise ValueError(f"Filename may not have any other extension than .csv, but was {filename} with extension .{ext}")
  if len(items) == 0:
    return
  if mode == 'w':
    items[0].write(filename=filename, mode='w') # overwrites the first file, write all others in append.
    if len(items) > 1:
      items = items[1:]
  for item in items:
    item.write(filename=filename, mode='a')
