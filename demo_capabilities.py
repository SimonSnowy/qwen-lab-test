#!/usr/bin/env python3
"""
Демонстрационный скрипт возможностей:
- Работа с файловой системой
- Обработка данных
- Генерация отчетов
- Работа с датами и временем
- Математические вычисления
- Форматированный вывод
"""

import os
import json
from datetime import datetime, timedelta
from pathlib import Path
import hashlib

def print_header(title):
    """Красивый заголовок раздела"""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

def demo_file_operations():
    """Демонстрация работы с файлами"""
    print_header("📁 Работа с файловой системой")
    
    # Создаем демонстрационные файлы
    demo_dir = Path("/workspace/demo_output")
    demo_dir.mkdir(exist_ok=True)
    
    # Создаем несколько файлов
    files_data = {
        "config.json": {"version": "1.0", "debug": True, "max_connections": 100},
        "data.txt": "Пример текста для обработки\nВторая строка\nТретья строка",
        "log.txt": "\n".join([f"[{datetime.now().isoformat()}] Запись {i}" for i in range(5)])
    }
    
    for filename, content in files_data.items():
        filepath = demo_dir / filename
        if isinstance(content, dict):
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(content, f, indent=2, ensure_ascii=False)
        else:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
        print(f"✅ Создан файл: {filepath.name}")
    
    # Читаем и анализируем файлы
    print(f"\n📊 Анализ директории {demo_dir}:")
    total_size = 0
    for file in demo_dir.iterdir():
        size = file.stat().st_size
        total_size += size
        print(f"   • {file.name}: {size} байт")
    print(f"   └─ Общий размер: {total_size} байт")

def demo_data_processing():
    """Демонстрация обработки данных"""
    print_header("📊 Обработка данных")
    
    # Генерируем набор данных
    data = [
        {"id": i, "name": f"Пользователь_{i}", "score": (i * 17) % 100, "active": i % 3 != 0}
        for i in range(1, 11)
    ]
    
    print("Исходные данные (первые 5 записей):")
    for item in data[:5]:
        print(f"   {item}")
    
    # Анализируем данные
    active_users = [u for u in data if u["active"]]
    avg_score = sum(u["score"] for u in data) / len(data)
    max_score_user = max(data, key=lambda x: x["score"])
    
    print(f"\n📈 Статистика:")
    print(f"   • Всего записей: {len(data)}")
    print(f"   • Активных пользователей: {len(active_users)}")
    print(f"   • Средний балл: {avg_score:.2f}")
    print(f"   • Лидер: {max_score_user['name']} ({max_score_user['score']} баллов)")

def demo_calculations():
    """Демонстрация вычислений"""
    print_header("🔢 Математические вычисления")
    
    # Вычисляем числа Фибоначчи
    def fibonacci(n):
        a, b = 0, 1
        result = []
        for _ in range(n):
            result.append(a)
            a, b = b, a + b
        return result
    
    fib = fibonacci(15)
    print(f"Числа Фибоначчи (первые 15): {fib}")
    
    # Простые числа
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True
    
    primes = [x for x in range(2, 50) if is_prime(x)]
    print(f"Простые числа до 50: {primes}")
    
    # Хеширование
    text = "Демонстрационный текст"
    md5_hash = hashlib.md5(text.encode()).hexdigest()
    sha256_hash = hashlib.sha256(text.encode()).hexdigest()
    print(f"\nХеширование текста '{text}':")
    print(f"   MD5:    {md5_hash}")
    print(f"   SHA-256: {sha256_hash}")

def demo_datetime():
    """Демонстрация работы с датой и временем"""
    print_header("📅 Работа с датой и временем")
    
    now = datetime.now()
    print(f"Текущая дата и время: {now.strftime('%d.%m.%Y %H:%M:%S')}")
    
    # Даты на неделю вперед
    print("\nДаты на следующую неделю:")
    for i in range(1, 8):
        future_date = now + timedelta(days=i)
        day_name = future_date.strftime('%A')
        print(f"   {future_date.strftime('%d.%m.%Y')} ({day_name})")
    
    # Разница между датами
    new_year = datetime(now.year + 1, 1, 1)
    days_until_new_year = (new_year - now).days
    print(f"\nДо Нового года осталось: {days_until_new_year} дней")

def demo_json_export():
    """Экспорт результатов в JSON"""
    print_header("💾 Экспорт данных в JSON")
    
    report = {
        "generated_at": datetime.now().isoformat(),
        "demo_sections": ["file_operations", "data_processing", "calculations", "datetime"],
        "statistics": {
            "files_created": 3,
            "data_records": 10,
            "calculations_performed": 3
        },
        "status": "success"
    }
    
    report_path = Path("/workspace/demo_output/report.json")
    with open(report_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    
    print(f"Отчет сохранен в: {report_path}")
    print("\nСодержимое отчета:")
    print(json.dumps(report, indent=2, ensure_ascii=False))

def main():
    """Основная функция"""
    print("\n" + "🎯" * 30)
    print("   ДЕМОНСТРАЦИЯ ВОЗМОЖНОСТЕЙ")
    print("🎯" * 30)
    print(f"\nЗапуск демонстрации: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}")
    print(f"Рабочая директория: /workspace")
    
    try:
        demo_file_operations()
        demo_data_processing()
        demo_calculations()
        demo_datetime()
        demo_json_export()
        
        print_header("✅ ЗАВЕРШЕНИЕ")
        print("\nВсе демонстрации успешно выполнены!")
        print("Созданные файлы доступны в директории: /workspace/demo_output")
        print("\nЧто я могу делать:")
        print("   • Создавать и редактировать файлы любого типа")
        print("   • Выполнять сложные вычисления и анализ данных")
        print("   • Работать с датами, временем и календарями")
        print("   • Генерировать отчеты в различных форматах")
        print("   • Обрабатывать JSON, CSV, текстовые файлы")
        print("   • Выполнять команды в терминале")
        print("   • И многое другое!\n")
        
    except Exception as e:
        print(f"\n❌ Произошла ошибка: {e}")
        raise

if __name__ == "__main__":
    main()
