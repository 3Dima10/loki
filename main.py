from info import data
import time
import threading
import pyperclip
from pynput import keyboard
import pystray
from pystray import MenuItem as item, Menu
from PIL import Image



def find_answer(question: str):
    q = question.lower().strip()

    # полное совпадение
    for k, v in data.items():
        if q == k.lower():
            return v

    # частичное совпадение
    for k, v in data.items():
        if q in k.lower():
            return v
        if k.lower() in q:
            return v

    return None


def create_icon():
    
    img = Image.open(r"C:\Users\acer\Desktop\Новая папка (2)\словарь\image2.png")  # путь к твоему файлу
    return img


def on_hotkey():
    question = pyperclip.paste().strip()
    print(f"\n📋 Буфер: {repr(question)}")

    if not question:
        print("❌ Буфер пуст.")
        return

    ans = find_answer(question)
    if ans:
        pyperclip.copy(ans)
        print("✔ Найдено → скопировано:")
        print("  ", ans)
    else:
        print("❌ Ответ не найден.")


def hotkey_listener():
    with keyboard.GlobalHotKeys({
        '<alt>+n': on_hotkey
    }) as h:
        print("🚀 Приложение запущено! Нажми Alt+N — скопировать ответ.\n"
              "Иконка в трее → ПКМ → Выход.")
        h.join()


def on_quit(icon):
    print("\n🛑 Приложение остановлено.")
    icon.visible = False
    icon.stop()


def main():
    # создаём трей-иконку
    icon = pystray.Icon("MicroAnswerBot", create_icon(), "Micro Answer Bot",
                        menu=Menu(item('Выход', lambda: on_quit(icon))))

    # поток для хоткея
    t = threading.Thread(target=hotkey_listener, daemon=True)
    t.start()

    # запускаем иконку
    icon.run()


if __name__ == '__main__':
    main()
