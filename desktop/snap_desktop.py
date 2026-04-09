"""Программный скриншот PyQt6 окна — для отчёта по домашке.

Запускает MainWindow, ждёт 2 секунды, сохраняет скриншот в data/.
"""
import sys
from pathlib import Path

from PyQt6.QtCore import QTimer
from PyQt6.QtWidgets import QApplication

# Импортируем из соседнего модуля
sys.path.insert(0, str(Path(__file__).parent))
from main import MainWindow  # noqa

OUT = Path(__file__).resolve().parent.parent / "data" / "screenshot_06_desktop.png"


def snap():
    pixmap = window.grab()
    pixmap.save(str(OUT), "PNG")
    print(f"Saved: {OUT}  ({OUT.stat().st_size / 1024:.0f} KB)")
    app.quit()


app = QApplication(sys.argv)
app.setStyle("Fusion")
window = MainWindow()
window.show()

# Даём окну отрисоваться, потом снимаем
QTimer.singleShot(2500, snap)

sys.exit(app.exec())
