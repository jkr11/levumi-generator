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


def insert_in_str(s: str, i: int, lo: str, hi: str) -> str:
  return s[:i] + lo + s[i] + hi + s[i + 1 :]


def insert_in_list(s: list[str], i: int, lo: str, hi: str) -> list[str]:
  return s[:i] + [lo + s[i] + hi] + s[i + 1 :]


from PIL import Image, ImageDraw, ImageFont

def create_image_with_circled_digits(
    number, digits_to_circle, 
    font_path="arial.ttf", 
    font_size=80,
    circle_padding_ratio=0.15
):
    number_str = str(number)
    num_digits = len(number_str)

    try:
        font = ImageFont.truetype(font_path, font_size)
    except IOError:
        font = ImageFont.load_default()

    dummy_img = Image.new("RGB", (1, 1))
    dummy_draw = ImageDraw.Draw(dummy_img)
    bbox = dummy_draw.textbbox((0, 0), "0", font=font)
    digit_width = int(bbox[2] - bbox[0])
    digit_height = int(bbox[3] - bbox[1])

    circle_padding = int(font_size * circle_padding_ratio)
    spacing = digit_width + int(font_size * 0.1)

    image_width = num_digits * spacing
    image_height = digit_height + 2 * circle_padding
    image = Image.new("RGB", (image_width, image_height), "white")

    draw = ImageDraw.Draw(image)

    y_text = (image_height - digit_height) // 2

    digit_centers = []
    for i, digit in enumerate(number_str):
        x_text = i * spacing + (spacing - digit_width) // 2
        draw.text((x_text, y_text), digit, font=font, fill="black")

        center_x = x_text + digit_width / 2
        center_y = y_text + digit_height / 2
        digit_centers.append((center_x, center_y))

    radius = (digit_height / 2) + circle_padding / 3
    for idx in digits_to_circle:
        if 0 <= idx < len(digit_centers):
            cx, cy = digit_centers[idx]
            draw.ellipse(
                [cx - radius, cy - radius, cx + radius, cy + radius],
                outline="red",
                width=1
            )

    cropped_image = image.crop(image.getbbox())

    return cropped_image


if __name__ == "__main__":
    number = 123456789
    digits_to_circle = [2, 5, 7]
    output_image = create_image_with_circled_digits(number, digits_to_circle)
    output_image.save("testoutput/output_even_spacing.png", format="PNG")
    output_image.show()