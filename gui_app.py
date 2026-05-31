# gui_app.py - графический интерфейс для менеджера заметок

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import notes_module as nm

class NoteManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📝 Менеджер Заметок")
        self.root.geometry("900x600")
        self.root.configure(bg='#f0f0f0')
        
        # Настройка стилей
        self.setup_styles()
        
        # Создание интерфейса
        self.create_widgets()
        
        # Загрузка заметок
        self.refresh_note_list()
        
    def setup_styles(self):
        """Настройка цветовой схемы и стилей"""
        self.colors = {
            'bg': '#f5f5f5',
            'primary': '#2196F3',
            'secondary': '#4CAF50',
            'danger': '#f44336',
            'warning': '#FF9800',
            'text': '#333333',
            'light_text': '#ffffff'
        }
        
        # Стиль для кнопок
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('Custom.TButton', 
                       font=('Segoe UI', 10, 'bold'),
                       padding=8)
        
        style.configure('Title.TLabel', 
                       font=('Segoe UI', 18, 'bold'),
                       foreground=self.colors['primary'])
        
    def create_widgets(self):
        """Создание всех виджетов интерфейса"""
        
        # Верхняя панель с заголовком
        self.create_header()
        
        # Основной контейнер
        main_container = tk.Frame(self.root, bg=self.colors['bg'])
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Левая панель - список заметок
        self.create_left_panel(main_container)
        
        # Правая панель - редактирование
        self.create_right_panel(main_container)
        
        # Нижняя панель с кнопками действий
        self.create_action_buttons()
        
        # Строка статуса
        self.create_status_bar()
        
    def create_header(self):
        """Создание заголовка приложения"""
        header_frame = tk.Frame(self.root, bg=self.colors['primary'], height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, 
                              text="📝 Менеджер Заметок",
                              font=('Segoe UI', 20, 'bold'),
                              bg=self.colors['primary'],
                              fg='white')
        title_label.pack(pady=15)
        
    def create_left_panel(self, parent):
        """Создание левой панели со списком заметок"""
        left_frame = tk.Frame(parent, bg=self.colors['bg'])
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        # Заголовок панели
        tk.Label(left_frame, 
                text="📋 Список заметок",
                font=('Segoe UI', 12, 'bold'),
                bg=self.colors['bg'],
                fg=self.colors['text']).pack(anchor=tk.W, pady=(0, 5))
        
        # Поисковая строка
        search_frame = tk.Frame(left_frame, bg=self.colors['bg'])
        search_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(search_frame, 
                text="🔍 Поиск:",
                bg=self.colors['bg']).pack(side=tk.LEFT, padx=(0, 5))
        
        self.search_var = tk.StringVar()
        self.search_var.trace('w', lambda *args: self.search_notes())
        
        search_entry = tk.Entry(search_frame, 
                               textvariable=self.search_var,
                               font=('Segoe UI', 10))
        search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Список заметок с прокруткой
        list_frame = tk.Frame(left_frame)
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.notes_listbox = tk.Listbox(list_frame,
                                       yscrollcommand=scrollbar.set,
                                       font=('Segoe UI', 10),
                                       bg='white',
                                       fg=self.colors['text'],
                                       selectmode=tk.SINGLE,
                                       height=20)
        self.notes_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.notes_listbox.bind('<<ListboxSelect>>', self.on_note_select)
        
        scrollbar.config(command=self.notes_listbox.yview)
        
    def create_right_panel(self, parent):
        """Создание правой панели для редактирования"""
        right_frame = tk.Frame(parent, bg=self.colors['bg'])
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        # Заголовок заметки
        tk.Label(right_frame, 
                text="✏️ Редактор заметок",
                font=('Segoe UI', 12, 'bold'),
                bg=self.colors['bg'],
                fg=self.colors['text']).pack(anchor=tk.W, pady=(0, 10))
        
        # Поле заголовка
        tk.Label(right_frame, 
                text="Заголовок:",
                bg=self.colors['bg'],
                font=('Segoe UI', 10, 'bold')).pack(anchor=tk.W)
        
        self.title_entry = tk.Entry(right_frame,
                                   font=('Segoe UI', 12),
                                   bg='white')
        self.title_entry.pack(fill=tk.X, pady=(0, 10))
        
        # Поле содержимого
        tk.Label(right_frame, 
                text="Содержание:",
                bg=self.colors['bg'],
                font=('Segoe UI', 10, 'bold')).pack(anchor=tk.W)
        
        self.content_text = scrolledtext.ScrolledText(right_frame,
                                                      font=('Segoe UI', 10),
                                                      wrap=tk.WORD,
                                                      height=20)
        self.content_text.pack(fill=tk.BOTH, expand=True)
        
    def create_action_buttons(self):
        """Создание кнопок действий внизу"""
        button_frame = tk.Frame(self.root, bg=self.colors['bg'])
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Кнопки в стиле Material Design
        buttons = [
            ("➕ Добавить", self.add_note, '#4CAF50'),
            ("💾 Сохранить", self.save_note, '#2196F3'),
            ("🗑️ Удалить", self.delete_note, '#f44336'),
            ("🔄 Обновить", self.refresh_note_list, '#FF9800'),
            ("📊 Статистика", self.show_stats, '#9C27B0')
        ]
        
        for text, command, color in buttons:
            btn = tk.Button(button_frame,
                           text=text,
                           command=command,
                           font=('Segoe UI', 11, 'bold'),
                           bg=color,
                           fg='white',
                           relief=tk.FLAT,
                           padx=20,
                           pady=8,
                           cursor='hand2')
            btn.pack(side=tk.LEFT, padx=5)
            
            # Эффект наведения
            def on_enter(e, btn=btn, color=color):
                btn['bg'] = self.darken_color(color)
            def on_leave(e, btn=btn, color=color):
                btn['bg'] = color
            
            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)
            
    def create_status_bar(self):
        """Создание строки состояния"""
        self.status_bar = tk.Label(self.root,
                                  text="Готов к работе",
                                  bd=1,
                                  relief=tk.SUNKEN,
                                  anchor=tk.W,
                                  font=('Segoe UI', 9),
                                  bg='#e0e0e0')
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
    def darken_color(self, color):
        """Затемнение цвета для эффекта наведения"""
        # Простое затемнение (для демонстрации)
        return '#333333' if color == '#f44336' else '#1976D2'
        
    def refresh_note_list(self):
        """Обновление списка заметок"""
        self.notes_listbox.delete(0, tk.END)
        notes = nm.get_all_notes()
        
        if notes:
            for note in notes:
                display_text = f"[{note['id']}] {note['title']}"
                self.notes_listbox.insert(tk.END, display_text)
            self.status_bar.config(text=f"📊 Загружено {len(notes)} заметок")
        else:
            self.notes_listbox.insert(tk.END, "✨ Нет заметок. Создайте первую!")
            self.status_bar.config(text="Нет заметок")
            
    def search_notes(self):
        """Поиск заметок"""
        keyword = self.search_var.get().strip()
        
        if not keyword:
            self.refresh_note_list()
            return
            
        self.notes_listbox.delete(0, tk.END)
        results = nm.search_notes(keyword)
        
        if results:
            for note in results:
                display_text = f"[{note['id']}] {note['title']}"
                self.notes_listbox.insert(tk.END, display_text)
            self.status_bar.config(text=f"🔍 Найдено {len(results)} заметок по запросу '{keyword}'")
        else:
            self.notes_listbox.insert(tk.END, f"❌ Ничего не найдено по запросу '{keyword}'")
            self.status_bar.config(text="Результатов не найдено")
            
    def on_note_select(self, event):
        """Обработка выбора заметки из списка"""
        selection = self.notes_listbox.curselection()
        if not selection:
            return
            
        # Получаем ID заметки из текста
        selected_text = self.notes_listbox.get(selection[0])
        if selected_text.startswith("✨") or selected_text.startswith("❌"):
            return
            
        try:
            note_id = int(selected_text.split(']')[0].strip('['))
            notes = nm.get_all_notes()
            
            for note in notes:
                if note['id'] == note_id:
                    # Очищаем поля и заполняем данными
                    self.title_entry.delete(0, tk.END)
                    self.title_entry.insert(0, note['title'])
                    
                    self.content_text.delete(1.0, tk.END)
                    self.content_text.insert(1.0, note['content'])
                    
                    self.current_note_id = note_id
                    self.status_bar.config(text=f"📝 Редактирование: {note['title']}")
                    break
        except (ValueError, IndexError):
            pass
            
    def add_note(self):
        """Добавление новой заметки"""
        # Очищаем поля
        self.title_entry.delete(0, tk.END)
        self.content_text.delete(1.0, tk.END)
        self.current_note_id = None
        self.title_entry.focus()
        self.status_bar.config(text="➕ Создание новой заметки. Введите заголовок и содержание.")
        
    def save_note(self):
        """Сохранение заметки"""
        title = self.title_entry.get().strip()
        content = self.content_text.get(1.0, tk.END).strip()
        
        if not title:
            messagebox.showwarning("Внимание", "Введите заголовок заметки!")
            return
            
        if not content:
            messagebox.showwarning("Внимание", "Введите содержание заметки!")
            return
            
        try:
            if hasattr(self, 'current_note_id') and self.current_note_id:
                # Обновление существующей заметки
                if nm.update_note(self.current_note_id, title, content):
                    messagebox.showinfo("Успех", "Заметка обновлена!")
                    self.status_bar.config(text="✅ Заметка обновлена")
                else:
                    messagebox.showerror("Ошибка", "Не удалось обновить заметку!")
            else:
                # Добавление новой заметки
                note_id = nm.add_note(title, content)
                messagebox.showinfo("Успех", f"Заметка добавлена! (ID: {note_id})")
                self.status_bar.config(text=f"✅ Добавлена заметка: {title}")
                
            self.refresh_note_list()
            self.clear_fields()
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить заметку: {str(e)}")
            
    def delete_note(self):
        """Удаление заметки"""
        if not hasattr(self, 'current_note_id') or not self.current_note_id:
            messagebox.showwarning("Внимание", "Выберите заметку для удаления!")
            return
            
        # Подтверждение удаления
        result = messagebox.askyesno("Подтверждение", 
                                    f"Удалить заметку '{self.title_entry.get()}'?\nЭто действие нельзя отменить!")
        
        if result:
            if nm.delete_note(self.current_note_id):
                messagebox.showinfo("Успех", "Заметка удалена!")
                self.status_bar.config(text="🗑️ Заметка удалена")
                self.clear_fields()
                self.refresh_note_list()
                self.current_note_id = None
            else:
                messagebox.showerror("Ошибка", "Не удалось удалить заметку!")
                
    def clear_fields(self):
        """Очистка полей ввода"""
        self.title_entry.delete(0, tk.END)
        self.content_text.delete(1.0, tk.END)
        
    def show_stats(self):
        """Показ статистики"""
        notes = nm.get_all_notes()
        
        if not notes:
            messagebox.showinfo("Статистика", "Нет заметок для отображения статистики!")
            return
            
        total_notes = len(notes)
        total_chars = sum(len(note['content']) for note in notes)
        avg_length = total_chars // total_notes if total_notes > 0 else 0
        
        stats_text = f"""
📊 Статистика заметок:

📝 Всего заметок: {total_notes}
📏 Всего символов: {total_chars}
📐 Средняя длина: {avg_length} символов

📅 Последние заметки:
"""
        # Показываем 3 последние заметки
        for note in notes[-3:]:
            stats_text += f"\n• {note['title']} ({note['created_at']})"
            
        messagebox.showinfo("Статистика", stats_text)

def main():
    """Запуск приложения"""
    root = tk.Tk()
    app = NoteManagerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()