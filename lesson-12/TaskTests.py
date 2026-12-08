from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

def check():
    source = Path(__file__).with_name("main.py").read_bytes()
    request = Request(
        "https://kubteam.ru/KubLab/api/python/check/12",
        data=source,
        headers={"Content-Type": "text/plain; charset=utf-8"},
        method="POST",
    )
    try:
        with urlopen(request, timeout=90) as response:
            code = response.read().decode("utf-8").strip()
        print("Все проверки пройдены. Код зачёта")
        print(code)
        print("Вставь код в урок с папкой lesson-12 на KubLab.")
    except HTTPError as error:
        print(error.read().decode("utf-8"))
    except (URLError, TimeoutError):
        print("Не удалось связаться с KubLab. Проверь интернет и повтори запуск.")

if __name__ == "__main__":
    check()
