from typing import Generator, Union, List, Callable, Sequence, TypeVar, Tuple, Any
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
  """
  Abstract base class representing a single item in a Levumi test or a single line in the corresponding csv.

  Subclasses must implement methods to serialize the item into a tuple
  and a string.

  Methods to implement:
      - to_item_tuple(): Converts the item into a list of strings.
      - __str__(): Returns a readable string representation of the item.
  """

  @abstractmethod
  def to_item_tuple(self) -> List[str]: ...

  @abstractmethod
  def __str__(self) -> str: ...

  def _csv(self) -> str:
    """
    Prints the item as represented in the .csv.
    """
    return ';'.join(it for it in self.to_item_tuple())

  def write(self, filename: str, mode: str = 'a') -> None:
    """
    Writes the LevumiItem to a csv file.

    The item is written as a semicolon-separated string, without quotes,
    to avoid formatting issues when reading the file back.

    Args:
        filename (str): The name of the output CSV file (must end with `.csv`).
        mode (str, optional): The file write mode:
            - `'a'`: Append to the existing file (default)
            - `'w'`: Overwrite the existing file

    Raises:
        ValueError: If the file extension is not `.csv`.
        ValueError: If any field in the item contains newline characters.
        ValueError: If the mode is not `'a'` or `'w'`.

    Example:
        >>> item = SomeConcreteLevumiItem(...)
        >>> item.write('output.csv', mode='w')
    """
    _, ext = filename.split(
      '.'
    )  # Use os.path here? But we do not want to allow subdirs, so wed have to split differently for windows and unix. Unless os.path does that automatically.
    if ext.lower() != 'csv':
      raise ValueError(f'Can only write to csv files, but was {filename} with extension {ext}')
    if '\n' in ''.join(it for it in self.to_item_tuple()):
      raise ValueError('Items must not contain newline characters.')

    itemstr = ';'.join(it for it in self.to_item_tuple()) + '\n'
    if mode not in ['a', 'w']:
      raise ValueError("mode not in append ('a') or write ('w')")
    else:
      with open(filename, mode=mode, encoding='utf-8') as file:
        file.write(itemstr)


class mathItem(LevumiItem):
  """
  Represents a mathematical item in a Levumi test.


  Structure:
      [Category, position1, position2, operator, position3, placeholder]

  Args:
      category (str): The category or label for this item.
      position1 (int): The first operand in the expression.
      position2 (int): The second operand in the expression.
      position3 (int): The result of applying the operator to the operands.
      operator (MathOperator): The arithmetic operator to apply.
      pos (int): The placeholder position - must be one of {1, 2, 3}.

  Raises:
      ValueError: If the provided operands and operator do not satisfy
                  the mathematical equation.
      ValueError: If `pos` is not in {1, 2, 3}.

  Example:
      >>> item = mathItem('easy', 3, 4, 7, MathOperator.add, 3)
      >>> str(item)
      '3 + 4 = (7) (placeholder: 3)'
      >>> item.write(...)
      'easy;3;4;+;7;3'
  """

  category: Union[str, int]
  position1: int
  position2: int
  position3: int
  operator: MathOperator
  placeholder: int

  def __init__(
    self,
    category: Union[int, str],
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
      self.placeholder = pos
    else:
      raise ValueError(f'pos must be in [1,2,3] but was {pos}')

  def to_item_tuple(self) -> List[str]:
    return [
      str(self.category),
      str(self.position1),
      str(self.position2),
      str(self.operator.value),
      str(self.position3),
      str(self.placeholder),
    ]

  def __str__(self):
    total_op = ''
    if self.placeholder == 1:
      total_op = (
        f'({self.position1}) {str(self.operator.value)} {self.position2} = {self.position3}'
      )
    elif self.placeholder == 2:
      total_op = (
        f'{self.position1} {str(self.operator.value)} ({self.position2}) = {self.position3}'
      )
    elif self.placeholder == 3:
      total_op = (
        f'{self.position1} {str(self.operator.value)} {self.position2} = ({self.position3})'
      )
    else:
      raise ValueError(f'pos has to be either 1, 2 or 3 but was {self.placeholder}')
    return f'{self.category}: ' + total_op


class multipleChoiceItem(LevumiItem):
  category: Union[str, int]
  image_path: str
  question: str
  correct_answer: str
  false_answers: Union[str, List[str]]

  def __init__(
    self,
    category: Union[str, int] = '',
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

  def to_teacher_test(self):
    """
    Converts a multiple choice test to a teacher centric test where the only answer choices are 1 : correct and 0 : false.
    """
    self.correct_answer = str(1)  # TODO: does this need to be a button?
    self.false_answers = str(0)

  def validate_question(self, question: str) -> None:
    if not isinstance(question, str):
      raise ValueError(f'question must be string but was {__class__(question)})')
    html_utils.validate_html(question)

  def validate_image_path(self, image_path: str) -> None:
    valid_extensions = ['gif','png','jpg']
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
    if ext.lower() not in valid_extensions:
      raise ValueError(f'file extension must be in {valid_extensions} but was .{ext}')

  def __str__(self) -> str:
    return str(self.to_item_tuple())


# TODO: will this ever be an excercise category? yes now with matrix tests.
class multipleChoiceSelectItem(LevumiItem): 
  pass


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


class ButtonStyles(str, Enum):
  success = 'btn-success'
  danger = 'btn-danger'


# make a class for each button?
class Buttons:
  @classmethod
  def button_template(self, answer: str, index: int, style=None) -> str:
    if style is not None:
      return f'{{"text" : "{answer}", "index": {index}}}'
    else:
      return f'{{"text" : "{answer}", "index": {index}, "style":"{style}"}}'

  @classmethod
  def indexed_button(self, answer: str, index: int) -> str:
    return self.button_template(answer, index)

  @classmethod
  def empty_button(self, index: int) -> str:
    return self.indexed_button(EMPTY_CHAR_U2003, index)

  @classmethod
  def red_button(self, answer: str, index: int) -> str:
    return self.button_template(answer, index, ButtonStyles.danger.value)

  # TODO: check if this is blue or green
  @classmethod
  def blue_button(self, answer: str, index: int) -> str:
    return self.button_template(answer, index, ButtonStyles.success.value)


# completely handle rand over the frontend for multiple choice, but keep it here for
# TODO: i think this function can be split into multiple ones
def false_answer(all_answers: list, correct_answer, rand=False) -> Tuple[list, str]:
  """
  Splits the correct answer from the false answers

  Returns: A list of false answers.
  """
  false_answers = all_answers.copy()
  false_answers.remove(correct_answer)
  if rand:
    random.shuffle(false_answers)
  return false_answers, correct_answer


def false_answer_ordered(all_answers: list, correct_answer, reverse=False) -> Tuple[list, str]:
  false_answers = all_answers.copy()
  corr_ind = 0
  if reverse:
    false_answers = false_answers[::-1]
  for i, ans in enumerate(false_answers):
    if ans == correct_answer:
      corr_ind = i

  false_answers = [Buttons.indexed_button(ans, i + 1) for (i, ans) in enumerate(false_answers)]
  correct_answer = false_answers[corr_ind]
  false_answers.remove(correct_answer)
  return false_answers, correct_answer


# Need covariant Sequence here for inheritance, use a TypeVar if any change should make this mutable
def write_items(items: Sequence[LevumiItem], filename: str, mode='a') -> None:
  """
  Writes a list of LevumiItems to a CSV file.

  Args:
      items (Sequence[LevumiItem]): List of LevumiItem objects to write.
      filename (str): Target CSV file name.
      mode (str): 'a' (append) or 'w' (overwrite first, then append others).
  """
  _, ext = filename.split('.')
  if ext not in ['csv']:
    raise ValueError(
      f'Filename may not have any other extension than .csv, but was {filename} with extension .{ext}'
    )
  if len(items) == 0:
    print('0 Items given: no file created.')
    return
  print(f'{"Writing" if mode == "w" else "Appending"} {len(items)} items to {filename}.')

  if mode == 'w':
    items[0].write(
      filename=filename, mode='w'
    )  # overwrites the first file, write all others in append.
    if len(items) > 1:
      items = items[1:]
  for item in items:
    item.write(filename=filename, mode='a')


# TODO: just use inheritance?
T = TypeVar('T')


class LevumiTest[T]:
  """
  Holds a List of [T]items.
  """

  items: List[T]

  @abstractmethod
  def read_test_from_csv(self, filename) -> None: ...


# Todo: implement
class Parser:
  @classmethod
  def parse_csv(cls, filename : str) -> Generator[List[str], Any, None]:
    with open(filename, 'r') as f:
      for line in f:
        row = line.strip().split(';')
        yield row

  @classmethod
  def parse_multiple_choice(cls, filename : str) -> List[multipleChoiceItem]:
    items = []
    for row in cls.parse_csv(filename):
      assert len(row) == 5, 'Unidentified test: there must be exactly 5 rows for multiple choice'
      category, image_name, question, correct_answer, false_answer_str = row
      false_answers = false_answer_str.split('|')
      items.append(
        multipleChoiceItem(
          category=category,
          image_path=image_name,
          question=question,
          correct_answer=correct_answer,
          false_answers=false_answers,
        )
      )
    return items

  @classmethod #todo: test
  def parse_mathe(cls, filename : str) -> List[mathItem]:
    items = []
    for row in cls.parse_csv(filename):
      assert len(row) == 6
      category, pos1, pos2, op, pos3, placeholder = row
      items.append(
        mathItem(
          category=category,
          position1=int(pos1),
          position2=int(pos2),
          position3=int(pos3),
          operator=MathOperator[op],
          pos=int(placeholder),
        )
      )
    return items

  @classmethod
  def parse_audio(cls, filename : str) -> List[audioTestItem]: ...

  @classmethod
  def parse_textaufgabe(cls, filename : str) -> List[textaufgabeItem]: ...


# TODO: implement conversions, for example from mc -> Textaufgabe.

if __name__ == '__main__':
  res = Parser.parse_multiple_choice(filename='examples/output/test_muli.csv')
  print(res[0])
