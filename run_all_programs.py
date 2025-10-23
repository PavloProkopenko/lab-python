#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import sys
import os

def run_program(program_name, description):
    """Запускає програму та виводить результат"""
    print(f"\n{'='*60}")
    print(f"Запуск: {description}")
    print(f"Програма: {program_name}")
    print(f"{'='*60}")
    
    try:
        result = subprocess.run([sys.executable, program_name], 
                              capture_output=True, 
                              text=True, 
                              encoding='utf-8')
        
        if result.stdout:
            print(result.stdout)
        
        if result.stderr:
            print("Помилки:")
            print(result.stderr)
            
        if result.returncode != 0:
            print(f"Програма завершилась з кодом: {result.returncode}")
            
    except Exception as e:
        print(f"Помилка при запуску {program_name}: {e}")

def main():
    print("Лабораторна робота 5 - Обробка українського тексту")
    print("Студент: Прокопенко")
    print("Віртуальне оточення: Prokopenko")
    
    programs = [
        ("program1_sorting.py", "Програма 1 - Правильне сортування українських та латинських слів"),
        ("program2_write_json.py", "Програма 2 - Запис українських даних в JSON"),
        ("program3_read_json.py", "Програма 3 - Читання українських даних з JSON")
    ]
    
    for program, description in programs:
        if os.path.exists(program):
            run_program(program, description)
        else:
            print(f"\nПомилка: Файл {program} не знайдено!")
    
    print(f"\n{'='*60}")
    print("Всі програми виконано!")
    print("Перевірте створений файл 'ukrainian_data.json'")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
