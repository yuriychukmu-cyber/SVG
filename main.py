import os


FONT_FAMILY = "Times New Roman"
FONT_SIZE_PX = 20

PADDING_X = 10   # отступ текста от рамки слева/справа
PADDING_Y = 8    # отступ текста от рамки сверху/снизу


def escape_xml(text: str) -> str:
    # Минимальный escaping для XML/SVG
    return (
        text.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
    )


def svg_text_only(text: str) -> str:
    """
    Задача 1:
    Возвращает SVG со строкой текста.
    (Без авто-измерения: тут рамки нет, поэтому можно задать "достаточный" холст.)
    """
    safe = escape_xml(text)
    # Холст можно сделать "с запасом", либо фиксированным.
    # В задаче 1 обычно ок: просто показать текст.
    width = 800
    height = 120

    # y — это baseline (линия, на которой "стоит" текст), поэтому ставим чуть ниже
    y = 60

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">
  <text x="10" y="{y}"
        font-family="{FONT_FAMILY}" font-size="{FONT_SIZE_PX}"
        fill="black">{safe}</text>
</svg>
'''


def svg_text_in_box_autosize(text: str) -> str:
    """
    Задача 2:
    SVG с текстом в рамке, где рамка (и размер SVG) подгоняются автоматически
    по реальным размерам текста через getBBox().
    """
    safe = escape_xml(text)

    # Стартовый размер холста любой "с запасом" — потом скрипт подгонит
    start_w = 800
    start_h = 200

    # Текст рисуем с отступом (padding)
    text_x = PADDING_X
    # baseline сделаем примерно: padding сверху + размер шрифта
    text_y = PADDING_Y + FONT_SIZE_PX

    return f'''<svg xmlns="http://www.w3.org/2000/svg"
     width="{start_w}" height="{start_h}"
     onload="resizeToText()">

  <rect id="box" x="0" y="0" width="10" height="10"
        fill="none" stroke="black" stroke-width="1"/>

  <text id="t" x="{text_x}" y="{text_y}"
        font-family="{FONT_FAMILY}" font-size="{FONT_SIZE_PX}"
        fill="black">{safe}</text>

  <script><![CDATA[
    function resizeToText() {{
      var t = document.getElementById('t');
      var box = document.getElementById('box');

      // Реальные размеры текста в текущем рендерере
      var bb = t.getBBox();

      // padding уже заложен в позицию текста (x,y), но рамку считаем явно:
      var padX = {PADDING_X};
      var padY = {PADDING_Y};

      var rectW = bb.width + padX * 2;
      var rectH = bb.height + padY * 2;

      // Важно: bb.x/bb.y могут быть не 0 (из-за особенностей шрифта)
      // Поэтому рамку ставим так, чтобы она покрывала bbox + padding.
      var rectX = bb.x - padX;
      var rectY = bb.y - padY;

      box.setAttribute('x', rectX);
      box.setAttribute('y', rectY);
      box.setAttribute('width', rectW);
      box.setAttribute('height', rectH);

      // Подгоним размер самого SVG (чтобы холст был ровно по рамке)
      var svg = t.ownerSVGElement;
      svg.setAttribute('width', rectW);
      svg.setAttribute('height', rectH);

      // И viewBox, чтобы всё было видно корректно, даже если rectX/rectY отрицательные
      svg.setAttribute('viewBox', rectX + " " + rectY + " " + rectW + " " + rectH);
    }}
  ]]></script>
</svg>
'''


def save_svg_near_script(filename: str, content: str) -> str:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(script_dir, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return path


if __name__ == "__main__":
    sample = "ПООООООООООООО_БЕЕЕЕЕЕЕЕЕЕЕЕЕЕЕЕЕЕЕЕ_ДАААААААААААААААААА"

    path1 = save_svg_near_script("result_text_only.svg", svg_text_only(sample))
    path2 = save_svg_near_script("result_text_in_box.svg", svg_text_in_box_autosize(sample))

    print("Готово. Файлы созданы:")
    print(path1)
    print(path2)
    print("Открой (локально).")








# import os
#
# """Создаём нашу свгешку"""
# def generate_svg(text: str) -> str:
#     return f'''<svg xmlns="http://www.w3.org/2000/svg"
#          width="400"
#          height="80">
#   <text x="10"
#         y="50"
#         font-family="Times New Roman"
#         font-size="20"
#         fill="black">
#     {text}
#   </text>
# </svg>'''
#
# """Запихиваем сделанную свгшку в файлик в той де директории"""
# def save_svg(filename: str, svg_content: str):
#     script_dir = os.path.dirname(os.path.abspath(__file__))
#     file_path = os.path.join(script_dir, filename)
#
#     with open(file_path, "w", encoding="utf-8") as file:
#         file.write(svg_content)
#
#     print("SVG файл успешно создан:")
#     print(file_path)
#
#
# if __name__ == "__main__":
#     text = "Привет, SVG без интернета!"
#     svg_content = generate_svg(text)
#     save_svg("result.svg", svg_content)