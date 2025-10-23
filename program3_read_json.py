#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
import os

def main():
    json_filename = 'ukrainian_data.json'
    
    if not os.path.exists(json_filename):
        print(f"Файл '{json_filename}' не знайдено!")
        print("Спочатку запустіть program2_write_json.py для створення файлу.")
        return
    
    try:
        with open(json_filename, 'r', encoding='utf-8') as file:
            data = json.load(file)
        
        print("Дані успішно прочитано з JSON файлу")
        print("Кодування: UTF-8")
        print("=" * 50)
        
        for surname, person_data in data.items():
            first_name = person_data[0]
            middle_name = person_data[1]
            birth_year = person_data[2]
            
            print(f"Прізвище: {surname}")
            print(f"Ім'я: {first_name}")
            print(f"По батькові: {middle_name}")
            print(f"Рік народження: {birth_year}")
            print("-" * 30)
        
        print(f"\nВсього записів: {len(data)}")
        
    except FileNotFoundError:
        print(f"Помилка: Файл '{json_filename}' не знайдено!")
    except json.JSONDecodeError as e:
        print(f"Помилка при читанні JSON: {e}")
    except Exception as e:
        print(f"Неочікувана помилка: {e}")

if __name__ == "__main__":
    main()
