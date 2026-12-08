from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import re
import os
import subprocess
import sys
import tempfile

TASK = 46
URL = "https://kubteam.ru/KubLab/api/python/check/" + str(TASK)
SOURCE = Path(__file__).resolve().with_name("main.py")
EXAMPLE_INPUT = "3\nBMX\n100\npaid\nBMX\n250\npaid\nKUB\n300\nnew"
EXPECTED = "3\n350\n1"

def check():
    print("KubLab  |  Проверка задания", flush=True)
    try:
        source = SOURCE.read_bytes()
    except OSError:
        print("Не найден main.py. Открой папку текущего задания.")
        return
    if not source.strip():
        print("Файл main.py пуст. Напиши решение и сохрани его.")
        return
    print("1/2  Проверяем открытый пример…", flush=True)
    try:
        with tempfile.TemporaryDirectory(prefix="kublab-") as folder:
            result = subprocess.run(
                [sys.executable, "-B", "-X", "utf8", str(SOURCE)],
                input=EXAMPLE_INPUT + "\n", text=True,
                encoding="utf-8", errors="replace",
                capture_output=True, cwd=folder, timeout=5,
                env={**os.environ, "PYTHONIOENCODING": "utf-8"},
            )
    except subprocess.TimeoutExpired:
        print("Программа не завершилась. Проверь цикл и количество input().")
        return
    except OSError:
        print("Не удалось запустить Python. Проверь интерпретатор проекта.")
        return
    if result.returncode:
        print("Ошибка в программе:")
        print(result.stderr.strip()[-2000:])
        return
    if result.stdout.strip() != EXPECTED.strip():
        print("Ответ не совпал с открытым примером.")
        print("Ввод:", EXAMPLE_INPUT or "(ввод не требуется)")
        print("Ожидалось:", EXPECTED)
        print("Получено:", result.stdout.strip() or "(пусто)")
        return
    print("2/2  Открытый пример пройден. Проверяем на сервере…", flush=True)
    print("Дождись окончания проверки. После успеха появится код зачёта.", flush=True)
    request = Request(URL, data=source, headers={"Content-Type": "text/plain; charset=utf-8"}, method="POST")
    try:
        with urlopen(request, timeout=90) as response:
            code = response.read().decode("utf-8").strip()
        if not re.fullmatch(r"[A-F0-9]{4}(?:-[A-F0-9]{4}){2}", code):
            print("Сервер вернул неожиданный ответ. Попробуй позже.")
            return
        print("\nВсе проверки пройдены.\nКОД ЗАЧЁТА: " + code)
        print("Вставь код на странице этого задания в KubLab.")
    except HTTPError as error:
        if error.code in (429, 503):
            print("Проверка сейчас занята. Повтори запуск немного позже.")
        else:
            print("Зачёт пока не получен: " + error.read().decode("utf-8", errors="replace")[:2000])
    except (URLError, TimeoutError):
        print("Нет связи с KubLab. Проверь интернет и повтори запуск.")

if __name__ == "__main__":
    check()
