from levumi.html_utils import _bold_span


@DeprecationWarning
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


def bold_index(s: str, i: int) -> str:
  return s[:i] + _bold_span(s[i]) + s[i + 1 :]


def insert_in_str(s: str, i: int, lo: str, hi: str) -> str:
  return s[:i] + lo + s[i] + hi + s[i + 1 :]


def insert_in_list(s: list[str], i: int, lo: str, hi: str) -> list[str]:
  return s[:i] + [lo + s[i] + hi] + s[i + 1 :]


def create_circled_decimal_digit_image(
  number, decimal_index: int, output_path='circled_digit.png', fullpath=False
) -> str:
  """
  Create a PNG image of a number with the nth *decimal* digit circled.
  Digits are evenly spaced and always the same visual size regardless
  of the number length.

  Parameters
  ----------
  number : float|str
      The number to display. Can be "123.0456" or 123.0456.
  decimal_index : int
      1-based index of the digit *after* the decimal point to circle.
  """
  import matplotlib.pyplot as plt
  from matplotlib.patches import Ellipse
  import os

  # if isinstance(number, float):
  #   text = format(number, 'f')
  # else:
  text = str(number)

  if '.' not in text:
    raise ValueError(f"Number '{text}' has no decimal part.")

  dot_pos = text.index('.')
  target_pos = dot_pos + decimal_index

  if decimal_index < 1 or target_pos >= len(text):
    raise ValueError(f"decimal_index={decimal_index} is out of range for number '{text}'")

  fontsize = 80
  spacing = 20
  ellipse_color = 'black'
  ellipse_width = 22
  ellipse_height = 2.2
  y_pos = 0

  total_chars = len(text)
  x_positions = [i * spacing for i in range(total_chars)]

  fig, ax = plt.subplots(figsize=(total_chars * 0.8 + 1, 2))
  ax.set_facecolor('white')
  ax.set_xlim(min(x_positions) - spacing, max(x_positions) + spacing)
  ax.set_ylim(-1.5, 1.5)
  ax.axis('off')

  for i, (x, ch) in enumerate(zip(x_positions, text)):
    ax.text(
      x,
      y_pos,
      ch,
      ha='center',
      va='center',
      fontsize=fontsize,
      fontweight='bold',
      family='monospace',
    )

    if i == target_pos:
      ellipse = Ellipse(
        (x, y_pos + 0.175),
        width=ellipse_width,
        height=ellipse_height,
        edgecolor=ellipse_color,
        facecolor='none',
        linewidth=4,
      )
      ax.add_patch(ellipse)

  plt.savefig(output_path, bbox_inches='tight', pad_inches=0.1, dpi=200, transparent=True)
  plt.close(fig)

  name = os.path.basename(output_path)
  print(f'Wrote circled digit image to {output_path}')
  return output_path if fullpath else name


# probably not optimal
def create_circled_digit_image(
  number: int, nth: int, output_path='circled_digit.png', fullpath=False
) -> str:
  """
  Create a PNG image of a number with the nth digit circled using Matplotlib.
  Digits are evenly spaced and always the same visual size regardless of the number length.
  """
  import matplotlib.pyplot as plt
  from matplotlib.patches import Ellipse
  import os

  name = os.path.basename(output_path)
  text = str(number)
  nth = nth + 1
  if nth < 1 or nth > len(text):
    raise ValueError(f"nth={nth} is out of range for number '{text}'")

  fontsize = 80
  spacing = 20
  ellipse_color = 'black'
  ellipse_width = 22
  ellipse_height = 2.2
  y_pos = 0

  total_digits = len(text)
  x_positions = [i * spacing for i in range(total_digits)]

  fig, ax = plt.subplots(figsize=(total_digits * 0.8 + 1, 2))
  ax.set_facecolor('white')
  ax.set_xlim(min(x_positions) - spacing, max(x_positions) + spacing)
  ax.set_ylim(-1.5, 1.5)
  ax.axis('off')

  for i, (x, ch) in enumerate(zip(x_positions, text)):
    ax.text(
      x,
      y_pos,
      ch,
      ha='center',
      va='center',
      fontsize=fontsize,
      fontweight='bold',
      family='monospace',
    )

    if i + 1 == nth:
      ellipse = Ellipse(
        (x, y_pos + 0.175),
        width=ellipse_width,
        height=ellipse_height,
        edgecolor=ellipse_color,
        facecolor='none',
        linewidth=4,
      )
      ax.add_patch(ellipse)

  plt.savefig(output_path, bbox_inches='tight', pad_inches=0.1, dpi=200, transparent=True)
  plt.close(fig)
  print(f'Wrote circled digit image to {output_path}')
  return output_path if fullpath else name


if __name__ == '__main__':
  # create_circled_digit_image(2134, 4, '1.png')
  # create_circled_digit_image(123456789, 4)
  create_circled_decimal_digit_image(123.24, 2, "decimal.png")