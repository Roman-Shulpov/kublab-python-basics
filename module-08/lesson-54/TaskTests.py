"""Служебная проверка KubLab. Редактировать этот файл не нужно."""
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

TASK = 54
PUBLIC_CASES = [["[{\"category\":\"food\",\"amount\":30},{\"category\":\"food\",\"amount\":20},{\"category\":\"books\",\"amount\":10}]","books 10\nfood 50\nTOTAL 60"]]
SOURCE = Path(__file__).resolve().with_name("main.py")
URL = "https://kubteam.ru/KubLab/api/python/check/" + str(TASK)
COLOR = "NO_COLOR" not in os.environ and (sys.stdout.isatty() or os.environ.get("PYCHARM_HOSTED") == "1")

def say(message, color="0"):
    print(("\033[" + color + "m" + message + "\033[0m") if COLOR else message, flush=True)

def check():
    say("KubLab | Python | Задание " + str(TASK), "1;36")
    print("─" * 44, flush=True)
    say("01  Локальная проверка", "1;36")
    try:
        source = SOURCE.read_bytes()
    except OSError:
        say("Не найден main.py в папке задания.", "31")
        return 1
    if not source.strip():
        say("Сначала напиши решение в main.py.", "33")
        return 1
    try:
        source.decode("utf-8")
    except UnicodeDecodeError:
        say("Сохрани main.py в UTF-8.", "31")
        return 1
    for i, (stdin, expected) in enumerate(PUBLIC_CASES, 1):
        say(f"[{i}/{len(PUBLIC_CASES)}] Открытый тест", "36")
        try:
            with tempfile.TemporaryDirectory(prefix="kublab-") as directory:
                candidate = Path(directory) / "main.py"
                candidate.write_bytes(source)
                result = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", str(candidate)],
                    input=stdin + "\n", text=True, encoding="utf-8", errors="replace",
                    capture_output=True, cwd=directory, timeout=5)
        except subprocess.TimeoutExpired:
            say("Программа не завершилась. Проверь циклы и ввод.", "31")
            return 1
        except OSError:
            say("Не удалось запустить Python. Проверь интерпретатор.", "31")
            return 1
        if result.returncode:
            say("Ошибка выполнения", "31")
            print(result.stderr.strip()[-1600:])
            return 1
        if result.stdout.strip() != expected.strip():
            say("Ответ не совпал", "31")
            print("Ввод:", stdin or "(не требуется)")
            print("Ожидалось:", expected or "(пусто)")
            print("Получено:", result.stdout.strip() or "(пусто)")
            return 1
        say("  OK · Тест пройден", "32")
    print("─" * 44, flush=True)
    say("02  Серверная проверка", "1;36")
    say("Открытые тесты пройдены.", "32")
    print("Дождись окончания проверки. Код появится автоматически.", flush=True)
    request = Request(URL, data=source, headers={"Content-Type": "text/plain; charset=utf-8"}, method="POST")
    try:
        with urlopen(request, timeout=90) as response:
            code = response.read().decode("utf-8").strip()
        if not re.fullmatch(r"[A-F0-9]{4}(?:-[A-F0-9]{4}){2}", code):
            say("Сервер вернул неожиданный ответ. Код не выдан.", "31")
            return 1
        say("03  Результат · 100%", "1;32")
        print("─" * 44)
        say("КОД ЗАЧЁТА: " + code, "1;32")
        print("─" * 44, flush=True)
        print("Вставь код в поле зачёта этого урока.")
        return 0
    except HTTPError as error:
        if error.code in (429, 503):
            say("Сервис занят. Повтори проверку позже.", "33")
        else:
            say("Зачёт пока не получен.", "31")
            print(error.read().decode("utf-8", errors="replace")[:1500])
    except (URLError, TimeoutError):
        say("Нет связи с KubLab. Проверь интернет и запусти проверку ещё раз.", "33")
    return 1

if __name__ == "__main__":
    sys.exit(check())
