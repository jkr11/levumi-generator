import random
from bs4 import BeautifulSoup, NavigableString
import pyphen
from itertools import cycle
import re
from docx import Document

COLORS_TO_HTML = {
  'RED': '<span class="text-danger"></span>',
  'BLUE': '<span class="text-primary"></span>',
  'GREEN': '<span class="text-success"></span>',
  'YELLOW': '<span class="text-warning"></span>',
  'CYAN': '<span class="text-info"></span>',
  'GRAY': '<span class="text-secondary"></span>',
  'BLACK': '<span class="text-dark"></span>',
  'WHITE': '<span class="text-light"></span>',
}

FONT_SIZES = {
  '1': 'levumi-xl',
  '2': 'levumi-2xl',
  '3': 'levumi-3xl',
  '4': 'levumi-4xl',
  '5': 'levumi-5xl',
  '6': 'levumi-6xl',
  '7': 'levumi-7xl',
}


def tokenize_syllable(word: str, lang_str: str = 'de_DE') -> tuple[list[str], int]:
  """
  Tokenizes a word into syllables using the Pyphen library.

  Args:
      word (str): The word to be tokenized.
      lang_str (str): The language code for syllable tokenization (default is "de_DE" for German).

  Returns:
      tuple[list[str], int]: A tuple containing a list of all syllables and the number of syllables.
  """
  dic = pyphen.Pyphen(lang=lang_str)
  syllables = dic.inserted(word)
  syllables: list[str] = syllables.split('-')
  return syllables, len(syllables)


def tokenize_syllable_len(word: str, l: int) -> tuple[list[str], int]:
  """
  Tokenizes a word into syllables of a specified length. This is mainly used for pseudowords, where we can enforce a fixed length. For example, larefumi is tokenized into ['la', 're', 'fu', 'mi'] with length 4.
  """
  syllables = [word[i : i + l] for i in range(0, len(word), 2)]
  return syllables, len(syllables)


def _add_size(html: str, css_class: str) -> str:
  """
  append css_class to each <span class="..."> -> <span class="... {css_class}">
  """
  soup = BeautifulSoup(html, 'html.parser')

  for node in soup.descendants:
    if isinstance(node, NavigableString):
      if node.strip() and node.parent.name not in ['span', 'b']:
        span = soup.new_tag('span')
        span['class'] = [css_class]
        node.wrap(span)
    elif node.name == 'b' and node.parent.name != 'span':
      span = soup.new_tag('span')
      span['class'] = [css_class]
      node.wrap(span)
    elif node.name == 'span':
      classes = node.get('class', [])
      if css_class not in classes:
        node['class'] = classes + [css_class]

  return str(soup)


def _levumi_size(html: str, size: int | str):
  if isinstance(size, int):
    if 1 < size <= 7:
      return _add_size(html, f'levumi-{size}xl')
    elif size == 1:
      return _add_size(html, 'levumi-xl')
    else:
      raise ValueError(f'size not supported: {size}')
  elif isinstance(size, str):
    if size == 'l':
      return _add_size(html, 'levumi-l')
    elif size == 'm':  # does this exist?
      return _add_size(html, 'levumi-m')
  else:
    raise ValueError(f'Only supports size : str|int but was {size}')


def _sentence_to_words(sentence: str) -> list[str]:
  """
  Splits a sentence into words, removing punctuation and converting to lowercase.

  Args:
      sentence (str): The input sentence.

  Returns:
      list[str]: List of words in the sentence.
  """
  # Remove punctuation and split by whitespace
  tokens = re.findall(r'\w+|[^\w\s]|[\s]+', sentence, re.UNICODE)
  return tokens


def colorize_sentence_syllables(
  sentence: str, color_map: dict[str, str], color_order: list[str]
) -> str:
  """
  Colorizes syllables in a sentence based on the provided color map and order.

  Args:
      sentence (str): The sentence to be colorized.
      color_map (dict[str, str]): Mapping from color name to HTML span template.
      color_order (list[str]): The order in which to apply colors (cycled).

  Returns:
      str: HTML with colored syllables.
  """
  words = _sentence_to_words(sentence)
  new_sentence = []
  syllables = []
  for word in words:
    if word == ',' or word == '.' or word == ' ':
      new_sentence.append(word)
    else:
      syllables, _ = tokenize_syllable(word)
      new_sentence.append(_colorize_syllables(syllables, color_map, color_order))
  return ''.join(new_sentence)


def _colorize_syllables(
  syllables: list[str], color_map: dict[str, str], color_order: list[str]
) -> str:
  """
  Wraps each syllable in a colored <span>, alternating through the given colors.

  Args:
      syllables (list[str]): List of syllables.
      color_map (dict[str, str): Mapping from color name to HTML span template.
      color_order (list[str]): The order in which to apply colors (cycled).

  Returns:
      str: HTML with colored syllables.
  """
  html_output = ''
  color_cycle = cycle(color_order)

  for syllable in syllables:
    color_name = next(color_cycle)
    span_template = color_map.get(color_name)

    if span_template and '</span>' in span_template:
      open_tag, _ = span_template.split('</span>')
      html_output += f'{open_tag}{syllable}</span>'
    else:
      html_output += f"<span class='{color_name.lower()}'>{syllable}</span>"

  return html_output


def _bold_syllables(syllables: list[str], order: str = 'random') -> str:
  """
  Wraps syllables in <b> tags, alternating bold and normal based on the order given"""
  html_output = ''
  bold = False
  if order == 'random':
    bold = bool(random.getrandbits(1))
  elif order == 'first':
    bold = True
  elif order == 'second':
    bold = False
  for syl in syllables:
    if bold:
      html_output += f'<b>{syl}</b>'
      bold = not bold
    else:
      html_output += syl
      bold = not bold

  return html_output

def _bold_span(text: str) -> str:
  """
  Wraps text in a <b></b>.
  """
  return f"<b>{text}</b>."

def _color_span(text: str, color: str) -> str:
  """
  Wraps text in a <span> with the given Bootstrap color class.
  """
  span_template = COLORS_TO_HTML.get(color.upper())
  if span_template and '</span>' in span_template:
    open_tag, _ = span_template.split('</span>')
    return f'{open_tag}{text}</span>'
  else:
    return f"<span class='{color.lower()}'>{text}</span>"


@DeprecationWarning
def is_valid_html(text: str) -> bool:
  soup = BeautifulSoup(text, 'html.parser') # Beautiful soup autorcorrects
  return text == str(soup)


def validate_html(text: str) -> None:
  import html5lib

  html5parser = html5lib.HTMLParser(strict=True)
  html5parser.parseFragment(text)


def red(text: str) -> str:
  return _color_span(text, 'RED')


def blue(text: str) -> str:
  return _color_span(text, 'BLUE')


def green(text: str) -> str:
  return _color_span(text, 'GREEN')


def yellow(text: str) -> str:
  return _color_span(text, 'YELLOW')


def cyan(text: str) -> str:
  return _color_span(text, 'CYAN')


def gray(text: str) -> str:
  return _color_span(text, 'GRAY')


def black(text: str) -> str:
  return _color_span(text, 'BLACK')


def white(text: str) -> str:
  return _color_span(text, 'WHITE')


def text(*args) -> str:
  """
  Concatenates all arguments into a single HTML string.
  """
  return ''.join(str(arg) for arg in args)


def parse_docx_with_formatting(docx_path: str) -> list[dict]:
  """
  Parses a .docx file and returns a list of dicts with text and formatting info.
  Inserts a dict with {'text': '\n', 'newline': True} at the end of each paragraph.
  """
  doc = Document(docx_path)
  formatted_runs = []
  for para in doc.paragraphs:
    for run in para.runs:
      formatted_runs.append(
        {
          'text': run.text,
          'bold': run.bold,
          'italic': run.italic,
          'underline': run.underline,
          'color': run.font.color.rgb if run.font.color else None,
          'newline': False,
        }
      )
    formatted_runs.append({'text': '\n', 'newline': True})
  return formatted_runs
