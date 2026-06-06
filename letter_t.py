from PIL import Image, ImageDraw

CANVAS_SIZE = 256
BLOCK_SIZE = 5

BACKGROUND = (0, 0, 0)
LETTER_COLOR = (255, 255, 255)


def draw_letter_t():
    image = Image.new("RGB", (CANVAS_SIZE, CANVAS_SIZE), BACKGROUND)
    draw = ImageDraw.Draw(image)

    start_x = 100
    start_y = 60

    # Верхняя линия буквы T
    for i in range(7):
        x = start_x + i * BLOCK_SIZE
        y = start_y

        draw.rectangle(
            [x, y, x + BLOCK_SIZE - 1, y + BLOCK_SIZE - 1],
            fill=LETTER_COLOR
        )

    # Вертикальная линия буквы T
    middle_x = start_x + 3 * BLOCK_SIZE

    for i in range(8):
        x = middle_x
        y = start_y + i * BLOCK_SIZE

        draw.rectangle(
            [x, y, x + BLOCK_SIZE - 1, y + BLOCK_SIZE - 1],
            fill=LETTER_COLOR
        )

    image.save("letter_t.png")
    print("Изображение letter_t.png создано")


def recognize_letter_t(image_path):
    image = Image.open(image_path).convert("RGB")
    pixels = image.load()

    white_pixels = 0

    for y in range(CANVAS_SIZE):
        for x in range(CANVAS_SIZE):
            if pixels[x, y] == LETTER_COLOR:
                white_pixels += 1

    expected_white_pixels = 14 * BLOCK_SIZE * BLOCK_SIZE

    if white_pixels == expected_white_pixels:
        print("Буква T найдена")
    else:
        print("Буква T не найдена")


draw_letter_t()
recognize_letter_t("letter_t.png")