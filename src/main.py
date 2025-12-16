"""
Главный модуль для запуска симуляции библиотеки.
"""

import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).parent.parent)) # Добавляем корень проекта в sys.path для прямого запуска

from src.simulation import run_simulation


def main():
    """Главная функция для запуска симуляции."""
    print("Симуляция библиотеки с пользовательскими коллекциями")
    
    run_simulation(steps=20, seed=42)


if __name__ == "__main__":
    main()

