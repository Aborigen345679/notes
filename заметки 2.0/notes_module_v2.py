# notes_module_v2.py - улучшенный модуль для работы с заметками

import json
import os
from datetime import datetime, timedelta
from typing import List, Dict, Optional

NOTES_FILE = "notes_v2.json"
BACKUP_DIR = "backups"

class NoteManager:
    """Расширенный менеджер заметок с новыми функциями"""
    
    def __init__(self):
        self.ensure_backup_dir()
        
    def ensure_backup_dir(self):
        """Создание директории для бэкапов"""
        if not os.path.exists(BACKUP_DIR):
            os.makedirs(BACKUP_DIR)
    
    def load_notes(self) -> List[Dict]:
        """Загружает заметки из файла"""
        if not os.path.exists(NOTES_FILE):
            return []
        try:
            with open(NOTES_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def save_notes(self, notes: List[Dict]):
        """Сохраняет заметки в файл"""
        with open(NOTES_FILE, 'w', encoding='utf-8') as f:
            json.dump(notes, f, ensure_ascii=False, indent=2)
        # Автоматический бэкап при каждом сохранении
        self.create_backup()
    
    def create_backup(self):
        """Создание бэкапа заметок"""
        backup_file = os.path.join(BACKUP_DIR, f"notes_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        if os.path.exists(NOTES_FILE):
            with open(NOTES_FILE, 'r', encoding='utf-8') as src:
                with open(backup_file, 'w', encoding='utf-8') as dst:
                    dst.write(src.read())
        # Оставляем только последние 10 бэкапов
        self.cleanup_old_backups()
    
    def cleanup_old_backups(self, keep=10):
        """Очистка старых бэкапов"""
        try:
            backups = sorted([f for f in os.listdir(BACKUP_DIR) if f.startswith('notes_backup_')])
            for old_backup in backups[:-keep]:
                os.remove(os.path.join(BACKUP_DIR, old_backup))
        except:
            pass
    
    def add_note(self, title: str, content: str, tags: List[str] = None, is_favorite: bool = False) -> int:
        """Добавляет новую заметку с тегами"""
        notes = self.load_notes()
        note = {
            'id': len(notes) + 1,
            'title': title,
            'content': content,
            'tags': tags or [],
            'is_favorite': is_favorite,
            'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'updated_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'reminder': None
        }
        notes.append(note)
        self.save_notes(notes)
        return note['id']
    
    def set_reminder(self, note_id: int, reminder_time: str) -> bool:
        """Установка напоминания для заметки"""
        notes = self.load_notes()
        for note in notes:
            if note['id'] == note_id:
                note['reminder'] = reminder_time
                self.save_notes(notes)
                return True
        return False
    
    def get_notes_by_tag(self, tag: str) -> List[Dict]:
        """Получение заметок по тегу"""
        notes = self.load_notes()
        return [n for n in notes if tag in n.get('tags', [])]
    
    def get_favorites(self) -> List[Dict]:
        """Получение избранных заметок"""
        notes = self.load_notes()
        return [n for n in notes if n.get('is_favorite', False)]
    
    def toggle_favorite(self, note_id: int) -> bool:
        """Переключение статуса избранного"""
        notes = self.load_notes()
        for note in notes:
            if note['id'] == note_id:
                note['is_favorite'] = not note.get('is_favorite', False)
                self.save_notes(notes)
                return True
        return False
    
    def get_all_notes(self) -> List[Dict]:
        """Возвращает все заметки"""
        return self.load_notes()

    def delete_note(self, note_id: int) -> bool:
        """Удаляет заметку по ID"""
        notes = self.load_notes()
        filtered_notes = [n for n in notes if n['id'] != note_id]
        if len(filtered_notes) == len(notes):
            return False
        for i, note in enumerate(filtered_notes, 1):
            note['id'] = i
        self.save_notes(filtered_notes)
        return True

    def update_note(self, note_id: int, new_title: str, new_content: str, tags: List[str] = None) -> bool:
        """Обновляет существующую заметку"""
        notes = self.load_notes()
        for note in notes:
            if note['id'] == note_id:
                note['title'] = new_title
                note['content'] = new_content
                if tags is not None:
                    note['tags'] = tags
                note['updated_at'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                self.save_notes(notes)
                return True
        return False

    def search_notes(self, keyword: str) -> List[Dict]:
        """Ищет заметки по ключевому слову"""
        notes = self.load_notes()
        keyword_lower = keyword.lower()
        results = []
        for note in notes:
            if (keyword_lower in note['title'].lower() or 
                keyword_lower in note['content'].lower() or
                any(keyword_lower in tag.lower() for tag in note.get('tags', []))):
                results.append(note)
        return results
    
    def get_notes_by_date(self, date_str: str) -> List[Dict]:
        """Получение заметок по дате"""
        notes = self.load_notes()
        return [n for n in notes if n['created_at'].startswith(date_str)]
    
    def export_to_file(self, filename: str, format: str = 'json') -> bool:
        """Экспорт заметок в файл"""
        notes = self.load_notes()
        try:
            if format == 'json':
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(notes, f, ensure_ascii=False, indent=2)
            elif format == 'txt':
                with open(filename, 'w', encoding='utf-8') as f:
                    for note in notes:
                        f.write(f"ID: {note['id']}\n")
                        f.write(f"Заголовок: {note['title']}\n")
                        f.write(f"Содержание: {note['content']}\n")
                        f.write(f"Теги: {', '.join(note.get('tags', []))}\n")
                        f.write(f"Создано: {note['created_at']}\n")
                        f.write("-" * 50 + "\n")
            return True
        except:
            return False
    
    def import_from_file(self, filename: str) -> bool:
        """Импорт заметок из файла"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                imported_notes = json.load(f)
            current_notes = self.load_notes()
            max_id = max([n['id'] for n in current_notes]) if current_notes else 0
            for note in imported_notes:
                max_id += 1
                note['id'] = max_id
                current_notes.append(note)
            self.save_notes(current_notes)
            return True
        except:
            return False
    
    def get_statistics(self) -> Dict:
        """Расширенная статистика"""
        notes = self.load_notes()
        if not notes:
            return {'total': 0}
        
        all_tags = []
        for note in notes:
            all_tags.extend(note.get('tags', []))
        
        tag_counts = {}
        for tag in all_tags:
            tag_counts[tag] = tag_counts.get(tag, 0) + 1
        
        return {
            'total': len(notes),
            'total_chars': sum(len(n['content']) for n in notes),
            'avg_length': sum(len(n['content']) for n in notes) // len(notes) if notes else 0,
            'favorites': len([n for n in notes if n.get('is_favorite', False)]),
            'with_reminders': len([n for n in notes if n.get('reminder')]),
            'unique_tags': len(tag_counts),
            'most_used_tag': max(tag_counts.items(), key=lambda x: x[1])[0] if tag_counts else 'Нет',
            'tag_counts': tag_counts
        }

# Создаем глобальный экземпляр менеджера
_note_manager = NoteManager()

# Экспортируем функции для удобства использования (как в оригинальном модуле)
def load_notes():
    return _note_manager.load_notes()

def save_notes(notes):
    return _note_manager.save_notes(notes)

def add_note(title, content, tags=None, is_favorite=False):
    return _note_manager.add_note(title, content, tags, is_favorite)

def get_all_notes():
    return _note_manager.get_all_notes()

def delete_note(note_id):
    return _note_manager.delete_note(note_id)

def update_note(note_id, new_title, new_content, tags=None):
    return _note_manager.update_note(note_id, new_title, new_content, tags)

def search_notes(keyword):
    return _note_manager.search_notes(keyword)

def get_statistics():
    return _note_manager.get_statistics()

def get_favorites():
    return _note_manager.get_favorites()

def toggle_favorite(note_id):
    return _note_manager.toggle_favorite(note_id)

def get_notes_by_tag(tag):
    return _note_manager.get_notes_by_tag(tag)

def get_notes_by_date(date_str):
    return _note_manager.get_notes_by_date(date_str)

def set_reminder(note_id, reminder_time):
    return _note_manager.set_reminder(note_id, reminder_time)

def export_to_file(filename, format='json'):
    return _note_manager.export_to_file(filename, format)

def import_from_file(filename):
    return _note_manager.import_from_file(filename)