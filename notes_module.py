# notes_module.py - модуль для работы с заметками (без изменений)

import json
import os
from datetime import datetime

NOTES_FILE = "notes.json"

def load_notes():
    """Загружает заметки из файла"""
    if not os.path.exists(NOTES_FILE):
        return []
    try:
        with open(NOTES_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save_notes(notes):
    """Сохраняет заметки в файл"""
    with open(NOTES_FILE, 'w', encoding='utf-8') as f:
        json.dump(notes, f, ensure_ascii=False, indent=2)

def add_note(title, content):
    """Добавляет новую заметку"""
    notes = load_notes()
    note = {
        'id': len(notes) + 1,
        'title': title,
        'content': content,
        'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    notes.append(note)
    save_notes(notes)
    return note['id']

def get_all_notes():
    """Возвращает все заметки"""
    return load_notes()

def delete_note(note_id):
    """Удаляет заметку по ID"""
    notes = load_notes()
    filtered_notes = [n for n in notes if n['id'] != note_id]
    if len(filtered_notes) == len(notes):
        return False
    # Перенумеровываем ID для последовательности
    for i, note in enumerate(filtered_notes, 1):
        note['id'] = i
    save_notes(filtered_notes)
    return True

def update_note(note_id, new_title, new_content):
    """Обновляет существующую заметку"""
    notes = load_notes()
    for note in notes:
        if note['id'] == note_id:
            note['title'] = new_title
            note['content'] = new_content
            note['updated_at'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            save_notes(notes)
            return True
    return False

def search_notes(keyword):
    """Ищет заметки по ключевому слову"""
    notes = load_notes()
    keyword_lower = keyword.lower()
    results = []
    for note in notes:
        if (keyword_lower in note['title'].lower() or 
            keyword_lower in note['content'].lower()):
            results.append(note)
    return results