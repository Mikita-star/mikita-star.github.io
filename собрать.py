# Старый сборщик (до приложения). Теперь страницы публикует «Контент DJ Joy» → «Опубликовать на сайт».
# Не запускай его: он возьмёт данные из шаблонов и затрёт то, что опубликовало приложение.
import re, pathlib

HERE = pathlib.Path(__file__).resolve().parent
TPL = HERE.parent / "Обновление контента" / "templates"

PAGES = {
    "index.html": ("main.html", "DJ Joy — диджей-артист для клубов и частных событий"),
    "galery/index.html": ("gallery.html", "Галерея — DJ Joy"),
}
DESC = "DJ Joy — диджей-артист: клубы, свадьбы, корпоративы и частные события по всей России. Своё звуковое и световое оборудование."

def local(m):
    name = m.group(1).rsplit("/", 1)[-1].lower().lstrip("_")
    name = re.sub(r"\.png$", ".jpg", name)
    assert (HERE / "img" / name).exists(), f"нет фото img/{name} — скачай его в папку img"
    return f"/img/{name}"

for out, (src, title) in PAGES.items():
    body = (TPL / src).read_text(encoding="utf-8")
    body = re.sub(r"https://static\.tildacdn\.com/(tild[^\"'\s)]+)", local, body)
    # галерея считает ссылку без http именем файла — пусть пропускает и пути от корня сайта
    body = body.replace('/^https?:/.test(f) ? f : "../img/" + f', '/^(https?:|\\/)/.test(f) ? f : "/img/" + f')
    html = f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{DESC}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://djjoy.ru/img/img_0062.jpeg">
<link rel="icon" href="/favicon.png">
</head>
<body>
{body}
</body>
</html>
"""
    p = HERE / out
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html, encoding="utf-8")
    print("готово:", out)
