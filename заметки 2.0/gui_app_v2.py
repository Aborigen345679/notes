# gui_app_v3.py - исправленная версия с рабочей кнопкой Сохранить

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, simpledialog, filedialog
from datetime import datetime
import notes_module_v2 as nm
import threading
import time
import re

class ModernNoteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🌟 NoteManager 2.0 - Профессиональный менеджер заметок")
        self.root.geometry("1300x750")
        self.root.minsize(1000, 600)
        
        # Расширенные цветовые темы
        self.themes = {
            '🌞 Светлая (Материал)': {
                'bg': '#f8f9fa',
                'fg': '#212529',
                'primary': '#4361ee',
                'primary_hover': '#3a56d4',
                'secondary': '#4caf50',
                'secondary_hover': '#45a049',
                'danger': '#f44336',
                'danger_hover': '#d32f2f',
                'warning': '#ff9800',
                'warning_hover': '#fb8c00',
                'info': '#2196f3',
                'card_bg': '#ffffff',
                'card_hover': '#f8f9fa',
                'border': '#dee2e6',
                'sidebar_bg': '#ffffff',
                'selected': '#e3f2fd',
                'scrollbar': '#cbd5e0'
            },
            '🌙 Темная (Материал)': {
                'bg': '#121212',
                'fg': '#e4e4e4',
                'primary': '#bb86fc',
                'primary_hover': '#9966cc',
                'secondary': '#03dac6',
                'secondary_hover': '#02c4b2',
                'danger': '#cf6679',
                'danger_hover': '#b04d60',
                'warning': '#ffb74d',
                'warning_hover': '#ffa726',
                'info': '#64b5f6',
                'card_bg': '#1e1e1e',
                'card_hover': '#2d2d2d',
                'border': '#333333',
                'sidebar_bg': '#1a1a1a',
                'selected': '#2c2c2c',
                'scrollbar': '#404040'
            },
            '💙 Океанская': {
                'bg': '#e0f7fa',
                'fg': '#006064',
                'primary': '#00838f',
                'primary_hover': '#006064',
                'secondary': '#00acc1',
                'secondary_hover': '#0097a7',
                'danger': '#ef5350',
                'danger_hover': '#e53935',
                'warning': '#ffa726',
                'warning_hover': '#fb8c00',
                'info': '#26c6da',
                'card_bg': '#ffffff',
                'card_hover': '#e0f7fa',
                'border': '#b2ebf2',
                'sidebar_bg': '#e0f7fa',
                'selected': '#b2ebf2',
                'scrollbar': '#80deea'
            },
            '💜 Пурпурная': {
                'bg': '#f3e5f5',
                'fg': '#4a148c',
                'primary': '#9c27b0',
                'primary_hover': '#7b1fa2',
                'secondary': '#e91e63',
                'secondary_hover': '#c2185b',
                'danger': '#f44336',
                'danger_hover': '#d32f2f',
                'warning': '#ff9800',
                'warning_hover': '#f57c00',
                'info': '#00bcd4',
                'card_bg': '#ffffff',
                'card_hover': '#f3e5f5',
                'border': '#ce93d8',
                'sidebar_bg': '#f3e5f5',
                'selected': '#e1bee7',
                'scrollbar': '#ce93d8'
            },
            '🍃 Лесная': {
                'bg': '#e8f5e9',
                'fg': '#1b5e20',
                'primary': '#2e7d32',
                'primary_hover': '#1b5e20',
                'secondary': '#43a047',
                'secondary_hover': '#388e3c',
                'danger': '#ef5350',
                'danger_hover': '#e53935',
                'warning': '#ffa726',
                'warning_hover': '#fb8c00',
                'info': '#26a69a',
                'card_bg': '#ffffff',
                'card_hover': '#e8f5e9',
                'border': '#a5d6a7',
                'sidebar_bg': '#e8f5e9',
                'selected': '#c8e6c9',
                'scrollbar': '#a5d6a7'
            }
        }
        
        self.current_theme = '🌞 Светлая (Материал)'
        self.current_tags = []
        self.auto_save_running = True
        self.current_note_id = None
        self.animation_running = False
        
        self.setup_ui()
        self.apply_theme()
        self.start_auto_save()
        self.check_reminders()
        
    def setup_ui(self):
        """Настройка интерфейса с современным дизайном"""
        
        # Создаем кастомные стили
        self.setup_styles()
        
        # Верхняя панель с градиентом
        self.create_header()
        
        # Основной контейнер с разделителями
        main_container = tk.Frame(self.root)
        main_container.pack(fill=tk.BOTH, expand=True, padx=12, pady=(0, 12))
        
        # Создаем панели с закругленными углами
        self.create_left_panel(main_container)
        self.create_center_panel(main_container)
        self.create_right_panel(main_container)
        
        # Нижняя панель с кнопками
        self.create_bottom_bar()
        
        # Анимация приветствия
        self.show_welcome_animation()
        
        self.refresh_note_list()
        
    def setup_styles(self):
        """Настройка стилей для современного вида"""
        style = ttk.Style()
        
        # Настройка для Combobox
        style.configure('Modern.TCombobox', 
                       fieldbackground='white',
                       background='white',
                       arrowcolor='#4361ee',
                       padding=8)
        
        # Настройка для Scrollbar
        style.configure('Modern.Vertical.TScrollbar', 
                       background='#cbd5e0',
                       troughcolor='#f8f9fa',
                       width=10,
                       arrowsize=13)
        
    def create_header(self):
        """Создание стильного заголовка"""
        self.header_frame = tk.Frame(self.root, height=70)
        self.header_frame.pack(fill=tk.X)
        self.header_frame.pack_propagate(False)
        
        # Левый блок с логотипом
        left_header = tk.Frame(self.header_frame)
        left_header.pack(side=tk.LEFT, padx=20, pady=15)
        
        self.logo_label = tk.Label(left_header, 
                                   text="📝 NoteManager", 
                                   font=('Segoe UI', 20, 'bold'))
        self.logo_label.pack(side=tk.LEFT)
        
        self.version_label = tk.Label(left_header, 
                                     text="v2.0", 
                                     font=('Segoe UI', 10),
                                     fg='#888')
        self.version_label.pack(side=tk.LEFT, padx=10, pady=(5, 0))
        
        # Правый блок с темами
        right_header = tk.Frame(self.header_frame)
        right_header.pack(side=tk.RIGHT, padx=20)
        
        # Стилизованный выбор темы
        theme_frame = tk.Frame(right_header)
        theme_frame.pack()
        
        tk.Label(theme_frame, text="🎨", font=('Segoe UI', 16)).pack(side=tk.LEFT, padx=5)
        
        self.theme_var = tk.StringVar(value=self.current_theme)
        self.theme_combo = ttk.Combobox(theme_frame, 
                                        textvariable=self.theme_var, 
                                        values=list(self.themes.keys()), 
                                        width=20,
                                        state='readonly',
                                        style='Modern.TCombobox')
        self.theme_combo.pack(side=tk.LEFT, padx=5)
        self.theme_combo.bind('<<ComboboxSelected>>', self.change_theme)
        
        # Индикатор автосохранения
        self.auto_save_indicator = tk.Canvas(right_header, width=12, height=12, highlightthickness=0)
        self.auto_save_indicator.pack(side=tk.LEFT, padx=15)
        self.auto_save_circle = self.auto_save_indicator.create_oval(2, 2, 10, 10, fill='#4caf50', outline='')
        
        self.auto_save_label = tk.Label(right_header, text="Автосохранение активно", 
                                        font=('Segoe UI', 9))
        self.auto_save_label.pack(side=tk.LEFT)
        
    def create_left_panel(self, parent):
        """Создание левой панели с улучшенным дизайном"""
        left_frame = tk.Frame(parent)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=(0, 10))
        
        # Карточка поиска
        search_card = tk.Frame(left_frame, relief=tk.RAISED, borderwidth=1)
        search_card.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(search_card, text="🔍 Поиск", font=('Segoe UI', 11, 'bold')).pack(anchor=tk.W, padx=12, pady=(10, 5))
        
        self.search_var = tk.StringVar()
        self.search_var.trace('w', lambda *args: self.search_notes())
        self.search_entry = tk.Entry(search_card, textvariable=self.search_var, 
                                     font=('Segoe UI', 10), relief=tk.FLAT)
        self.search_entry.pack(fill=tk.X, padx=12, pady=(0, 10))
        
        # Фильтр избранного
        self.fav_filter_var = tk.BooleanVar()
        fav_check = tk.Checkbutton(search_card, text="⭐ Только избранные", 
                                   variable=self.fav_filter_var, 
                                   command=self.refresh_note_list,
                                   font=('Segoe UI', 10))
        fav_check.pack(anchor=tk.W, padx=12, pady=(0, 10))
        
        # Карточка тегов
        tags_card = tk.Frame(left_frame, relief=tk.RAISED, borderwidth=1)
        tags_card.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(tags_card, text="🏷️ Популярные теги", font=('Segoe UI', 11, 'bold')).pack(anchor=tk.W, padx=12, pady=(10, 5))
        
        self.tags_frame = tk.Frame(tags_card)
        self.tags_frame.pack(fill=tk.X, padx=12, pady=(0, 10))
        
        # Карточка списка заметок
        notes_card = tk.Frame(left_frame, relief=tk.RAISED, borderwidth=1)
        notes_card.pack(fill=tk.BOTH, expand=True)
        
        tk.Label(notes_card, text="📝 Мои заметки", font=('Segoe UI', 11, 'bold')).pack(anchor=tk.W, padx=12, pady=(10, 5))
        
        # Список с кастомной прокруткой
        list_frame = tk.Frame(notes_card)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=12, pady=(0, 10))
        
        scrollbar = ttk.Scrollbar(list_frame, style='Modern.Vertical.TScrollbar')
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.notes_listbox = tk.Listbox(list_frame, 
                                       yscrollcommand=scrollbar.set,
                                       font=('Segoe UI', 10), 
                                       width=32, 
                                       height=22,
                                       selectmode=tk.SINGLE,
                                       relief=tk.FLAT,
                                       borderwidth=0,
                                       highlightthickness=0)
        self.notes_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.notes_listbox.bind('<<ListboxSelect>>', self.on_note_select)
        scrollbar.config(command=self.notes_listbox.yview)
        
    def create_center_panel(self, parent):
        """Создание центральной панели с красивым редактором"""
        center_frame = tk.Frame(parent)
        center_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        # Карточка редактора
        editor_card = tk.Frame(center_frame, relief=tk.RAISED, borderwidth=1)
        editor_card.pack(fill=tk.BOTH, expand=True)
        
        # Панель инструментов
        toolbar = tk.Frame(editor_card)
        toolbar.pack(fill=tk.X, padx=12, pady=(12, 5))
        
        # Стилизованные кнопки
        self.create_styled_button(toolbar, "✨ Новая", self.add_note, '#4caf50')
        self.create_styled_button(toolbar, "⭐ Избранное", self.toggle_favorite, '#ff9800')
        self.create_styled_button(toolbar, "🔔 Напоминание", self.set_reminder, '#2196f3')
        self.create_styled_button(toolbar, "🏷️ Тег", self.add_tag, '#9c27b0')
        
        # Поля ввода
        title_frame = tk.Frame(editor_card)
        title_frame.pack(fill=tk.X, padx=12, pady=(10, 5))
        
        tk.Label(title_frame, text="Заголовок", font=('Segoe UI', 10, 'bold')).pack(anchor=tk.W)
        self.title_entry = tk.Entry(title_frame, font=('Segoe UI', 13), relief=tk.FLAT, highlightthickness=1, highlightcolor='#4361ee')
        self.title_entry.pack(fill=tk.X, pady=(5, 0), ipady=5)
        
        tags_frame = tk.Frame(editor_card)
        tags_frame.pack(fill=tk.X, padx=12, pady=10)
        
        tk.Label(tags_frame, text="Теги (через запятую)", font=('Segoe UI', 9)).pack(anchor=tk.W)
        self.tags_entry = tk.Entry(tags_frame, font=('Segoe UI', 10), relief=tk.FLAT)
        self.tags_entry.pack(fill=tk.X, pady=(5, 0), ipady=3)
        
        # Текстовый редактор с подсветкой
        content_frame = tk.Frame(editor_card)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=12, pady=(0, 12))
        
        tk.Label(content_frame, text="Содержание", font=('Segoe UI', 10, 'bold')).pack(anchor=tk.W, pady=(0, 5))
        
        self.content_text = scrolledtext.ScrolledText(content_frame, 
                                                       wrap=tk.WORD,
                                                       font=('Segoe UI', 11),
                                                       relief=tk.FLAT,
                                                       borderwidth=0,
                                                       highlightthickness=1)
        self.content_text.pack(fill=tk.BOTH, expand=True)
        
    def create_styled_button(self, parent, text, command, color):
        """Создание стилизованной кнопки"""
        btn = tk.Button(parent, text=text, command=command,
                       font=('Segoe UI', 9, 'bold'),
                       bg=color, fg='white',
                       relief=tk.FLAT, padx=12, pady=5,
                       cursor='hand2')
        btn.pack(side=tk.LEFT, padx=3)
        
        # Эффект наведения
        def on_enter(e):
            btn['bg'] = self.get_hover_color(color)
        def on_leave(e):
            btn['bg'] = color
            
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        
    def get_hover_color(self, color):
        """Получение цвета при наведении"""
        hover_colors = {
            '#4caf50': '#45a049',
            '#ff9800': '#fb8c00',
            '#2196f3': '#1976d2',
            '#9c27b0': '#7b1fa2',
            '#f44336': '#d32f2f'
        }
        return hover_colors.get(color, color)
        
    def create_right_panel(self, parent):
        """Создание правой панели с виджетами"""
        right_frame = tk.Frame(parent, width=280)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=False, padx=(10, 0))
        right_frame.pack_propagate(False)
        
        # Статистика
        stats_card = tk.Frame(right_frame, relief=tk.RAISED, borderwidth=1)
        stats_card.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(stats_card, text="📊 Статистика", font=('Segoe UI', 11, 'bold')).pack(anchor=tk.W, padx=12, pady=(10, 5))
        
        self.stats_text = tk.Text(stats_card, height=10, font=('Segoe UI', 10),
                                  relief=tk.FLAT, borderwidth=0)
        self.stats_text.pack(fill=tk.BOTH, padx=12, pady=(0, 10))
        
        # Календарь
        calendar_card = tk.Frame(right_frame, relief=tk.RAISED, borderwidth=1)
        calendar_card.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(calendar_card, text="📅 Фильтр по дате", font=('Segoe UI', 11, 'bold')).pack(anchor=tk.W, padx=12, pady=(10, 5))
        
        self.calendar_listbox = tk.Listbox(calendar_card, height=6, font=('Segoe UI', 10),
                                           relief=tk.FLAT, borderwidth=0)
        self.calendar_listbox.pack(fill=tk.X, padx=12, pady=(0, 10))
        self.calendar_listbox.bind('<<ListboxSelect>>', self.filter_by_date)
        
        # Экспорт/Импорт
        export_card = tk.Frame(right_frame, relief=tk.RAISED, borderwidth=1)
        export_card.pack(fill=tk.X)
        
        tk.Label(export_card, text="💾 Экспорт/Импорт", font=('Segoe UI', 11, 'bold')).pack(anchor=tk.W, padx=12, pady=(10, 5))
        
        btn_frame = tk.Frame(export_card)
        btn_frame.pack(fill=tk.X, padx=12, pady=(0, 10))
        
        tk.Button(btn_frame, text="📤 JSON", command=lambda: self.export_notes('json'),
                 font=('Segoe UI', 9), relief=tk.RAISED, bg='#4caf50', fg='white',
                 cursor='hand2').pack(fill=tk.X, pady=2)
        tk.Button(btn_frame, text="📄 TXT", command=lambda: self.export_notes('txt'),
                 font=('Segoe UI', 9), relief=tk.RAISED, bg='#2196f3', fg='white',
                 cursor='hand2').pack(fill=tk.X, pady=2)
        tk.Button(btn_frame, text="📥 Импорт", command=self.import_notes,
                 font=('Segoe UI', 9), relief=tk.RAISED, bg='#ff9800', fg='white',
                 cursor='hand2').pack(fill=tk.X, pady=2)
        
        self.update_statistics()
        self.update_calendar()
        
    def create_bottom_bar(self):
        """Создание нижней панели с кнопками действий (включая кнопку Сохранить)"""
        bottom_bar = tk.Frame(self.root, height=55)
        bottom_bar.pack(fill=tk.X, side=tk.BOTTOM)
        bottom_bar.pack_propagate(False)
        
        # Кнопки действий
        buttons_frame = tk.Frame(bottom_bar)
        buttons_frame.pack(side=tk.LEFT, padx=15, pady=8)
        
        action_buttons = [
            ("➕ Новая заметка", self.add_note, '#4caf50'),
            ("💾 СОХРАНИТЬ", self.save_note, '#2196f3'),  # Кнопка сохранения выделена
            ("🗑️ Удалить", self.delete_note, '#f44336'),
            ("🔄 Обновить", self.refresh_note_list, '#ff9800'),
            ("⭐ Избранное", self.toggle_favorite, '#9c27b0')
        ]
        
        for text, command, color in action_buttons:
            btn = tk.Button(buttons_frame, text=text, command=command,
                           bg=color, fg='white', font=('Segoe UI', 10, 'bold'),
                           padx=20, pady=6, relief=tk.FLAT, cursor='hand2')
            btn.pack(side=tk.LEFT, padx=5)
            
            # Эффект наведения
            def on_enter(e, b=btn, c=color):
                b['bg'] = self.get_hover_color(c)
            def on_leave(e, b=btn, c=color):
                b['bg'] = c
            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)
        
        # Горячие клавиши подсказка
        hotkeys_label = tk.Label(bottom_bar, text="💡 Ctrl+S - Сохранить | Ctrl+N - Новая", 
                                 font=('Segoe UI', 8, 'italic'))
        hotkeys_label.pack(side=tk.RIGHT, padx=15, pady=8)
        
        # Статус бар
        self.status_label = tk.Label(bottom_bar, text="✨ Готов к работе", 
                                     font=('Segoe UI', 9, 'italic'),
                                     relief=tk.SUNKEN, anchor=tk.W)
        self.status_label.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=15, pady=8, ipady=3)
        
        # Привязываем горячие клавиши
        self.root.bind('<Control-s>', lambda e: self.save_note())
        self.root.bind('<Control-n>', lambda e: self.add_note())
        self.root.bind('<Control-S>', lambda e: self.save_note())
        self.root.bind('<Control-N>', lambda e: self.add_note())
        
    def apply_theme(self):
        """Полное применение темы ко всем элементам"""
        theme = self.themes[self.current_theme]
        
        # Основное окно
        self.root.configure(bg=theme['bg'])
        
        # Заголовок
        self.header_frame.configure(bg=theme['primary'])
        self.logo_label.configure(bg=theme['primary'], fg='white')
        self.version_label.configure(bg=theme['primary'], fg='#e0e0e0')
        
        # Пересоздаем правую часть заголовка с новыми цветами
        for widget in self.header_frame.winfo_children():
            if isinstance(widget, tk.Frame) and widget != self.header_frame.winfo_children()[0]:
                widget.configure(bg=theme['primary'])
                for child in widget.winfo_children():
                    child.configure(bg=theme['primary'])
        
        self.auto_save_label.configure(bg=theme['primary'], fg='white')
        self.auto_save_indicator.configure(bg=theme['primary'])
        
        # Панели и карточки
        for frame in self.root.winfo_children():
            if isinstance(frame, tk.Frame) and frame != self.header_frame and frame != self.root.winfo_children()[-1]:
                self.apply_theme_to_widgets(frame, theme)
        
        # Список заметок
        self.notes_listbox.configure(bg=theme['card_bg'], fg=theme['fg'],
                                     selectbackground=theme['selected'],
                                     selectforeground=theme['fg'])
        
        # Текстовое поле
        self.content_text.configure(bg=theme['card_bg'], fg=theme['fg'],
                                    highlightbackground=theme['border'])
        self.title_entry.configure(bg=theme['card_bg'], fg=theme['fg'],
                                   highlightbackground=theme['border'])
        self.tags_entry.configure(bg=theme['card_bg'], fg=theme['fg'],
                                  highlightbackground=theme['border'])
        self.search_entry.configure(bg=theme['card_bg'], fg=theme['fg'])
        
        # Статистика и календарь
        self.stats_text.configure(bg=theme['card_bg'], fg=theme['fg'])
        self.calendar_listbox.configure(bg=theme['card_bg'], fg=theme['fg'])
        
        # Статус бар
        self.status_label.configure(bg=theme['sidebar_bg'], fg=theme['fg'])
        
        # Стиль для Combobox
        style = ttk.Style()
        style.configure('Modern.TCombobox', 
                       fieldbackground=theme['card_bg'],
                       background=theme['card_bg'],
                       foreground=theme['fg'])
        
    def apply_theme_to_widgets(self, widget, theme):
        """Рекурсивное применение темы к виджетам"""
        if isinstance(widget, tk.Frame):
            widget.configure(bg=theme['bg'])
        elif isinstance(widget, tk.Label):
            if widget != self.logo_label and widget != self.version_label and widget != self.auto_save_label:
                widget.configure(bg=theme['bg'], fg=theme['fg'])
        elif isinstance(widget, tk.Button):
            # Не меняем цвет основных кнопок действий
            if widget['bg'] not in ['#4caf50', '#2196f3', '#f44336', '#ff9800', '#9c27b0']:
                widget.configure(bg=theme['card_bg'], fg=theme['fg'],
                               activebackground=theme['card_hover'])
        elif isinstance(widget, tk.Listbox):
            widget.configure(bg=theme['card_bg'], fg=theme['fg'])
        elif isinstance(widget, tk.Text):
            widget.configure(bg=theme['card_bg'], fg=theme['fg'])
        elif isinstance(widget, tk.Entry):
            widget.configure(bg=theme['card_bg'], fg=theme['fg'])
        elif isinstance(widget, tk.Checkbutton):
            widget.configure(bg=theme['bg'], fg=theme['fg'],
                           selectcolor=theme['card_bg'])
        
        # Рекурсивно применяем ко всем дочерним элементам
        for child in widget.winfo_children():
            self.apply_theme_to_widgets(child, theme)
        
    def change_theme(self, event=None):
        """Плавная смена темы"""
        self.current_theme = self.theme_var.get()
        self.animate_theme_transition()
        
    def animate_theme_transition(self):
        """Анимация смены темы"""
        if self.animation_running:
            return
            
        self.animation_running = True
        self.root.after(100, self._apply_new_theme)
        
    def _apply_new_theme(self):
        """Применение новой темы"""
        self.apply_theme()
        self.animation_running = False
        self.update_status("🎨 Тема изменена")
        
    def show_welcome_animation(self):
        """Анимация приветствия"""
        welcome_texts = ["✨ Добро пожаловать в NoteManager 2.0! ✨", 
                        "🚀 Готов к работе!",
                        "💡 Совет: используйте теги для организации заметок",
                        "⌨️ Горячие клавиши: Ctrl+S - Сохранить, Ctrl+N - Новая заметка"]
        
        def animate_text(index=0):
            if index < len(welcome_texts):
                self.update_status(welcome_texts[index])
                self.root.after(2000, lambda: animate_text(index + 1))
            else:
                self.root.after(1000, lambda: self.update_status("✨ Готов к работе"))
        
        animate_text()
        
    def update_status(self, message, is_error=False):
        """Обновление статусной строки с анимацией"""
        self.status_label.config(text=message)
        if is_error:
            self.status_label.config(fg='#f44336')
            self.root.after(3000, lambda: self.status_label.config(fg=self.themes[self.current_theme]['fg']))
        
    def update_statistics(self):
        """Обновление статистики с анимацией"""
        stats = nm.get_statistics()
        self.stats_text.delete(1.0, tk.END)
        
        if stats['total'] == 0:
            self.stats_text.insert(1.0, "✨ Нет заметок\nСоздайте первую!")
        else:
            # Создаем красивую статистику с иконками
            stats_display = f"""
📊 ВАША СТАТИСТИКА

📝 Всего заметок:     {stats['total']}
⭐ В избранном:       {stats['favorites']}
🔔 С напоминанием:    {stats['with_reminders']}
🏷️ Уникальных тегов:  {stats['unique_tags']}
🔥 Топ тег:           {stats['most_used_tag']}
📏 Средняя длина:     {stats['avg_length']} симв.

💡 Продуктивность:    {self.get_productivity_score(stats)}%
            """
            self.stats_text.insert(1.0, stats_display)
            
    def get_productivity_score(self, stats):
        """Расчет продуктивности"""
        if stats['total'] == 0:
            return 0
        score = min(100, (stats['total'] * 5) + (stats['favorites'] * 3) + (stats['unique_tags'] * 2))
        return score
        
    def update_calendar(self):
        """Обновление календаря"""
        self.calendar_listbox.delete(0, tk.END)
        notes = nm.get_all_notes()
        
        dates = {}
        for note in notes:
            date = note['created_at'].split()[0]
            dates[date] = dates.get(date, 0) + 1
        
        for date in sorted(dates.keys(), reverse=True)[:7]:
            count = dates[date]
            # Красивое форматирование даты
            date_obj = datetime.strptime(date, "%Y-%m-%d")
            formatted_date = date_obj.strftime("%d.%m.%Y")
            self.calendar_listbox.insert(tk.END, f"📅 {formatted_date}  ({count} зап.)")
            
    def refresh_note_list(self):
        """Обновление списка заметок с анимацией"""
        self.notes_listbox.delete(0, tk.END)
        
        if self.fav_filter_var.get():
            notes = nm.get_favorites()
        else:
            notes = nm.get_all_notes()
        
        if notes:
            for note in notes:
                fav_icon = "⭐ " if note.get('is_favorite', False) else "  "
                reminder_icon = "🔔 " if note.get('reminder') else "  "
                tags_preview = f" [{', '.join(note.get('tags', [])[:2])}]" if note.get('tags') else ""
                
                display_text = f"{fav_icon}{reminder_icon}[{note['id']:3d}] {note['title'][:35]}{tags_preview}"
                self.notes_listbox.insert(tk.END, display_text)
                
                # Цветовая индикация для избранных
                if note.get('is_favorite', False):
                    self.notes_listbox.itemconfig(tk.END, fg='#ff9800')
                    
            self.update_status(f"📊 Загружено {len(notes)} заметок")
        else:
            self.notes_listbox.insert(tk.END, "✨ Нет заметок. Создайте первую!")
            
        self.update_tags_cloud()
        self.update_statistics()
        self.update_calendar()
        
    def update_tags_cloud(self):
        """Обновление облака тегов с красивым оформлением"""
        for widget in self.tags_frame.winfo_children():
            widget.destroy()
            
        stats = nm.get_statistics()
        tag_counts = stats.get('tag_counts', {})
        
        if not tag_counts:
            empty_label = tk.Label(self.tags_frame, text="Нет тегов", font=('Segoe UI', 9, 'italic'))
            empty_label.pack()
            return
        
        # Создаем стильные кнопки-теги
        for tag, count in sorted(tag_counts.items(), key=lambda x: x[1], reverse=True)[:12]:
            btn = tk.Button(self.tags_frame, 
                           text=f"#{tag} ({count})",
                           command=lambda t=tag: self.filter_by_tag(t),
                           font=('Segoe UI', 8),
                           relief=tk.RAISED,
                           cursor='hand2',
                           bg=self.themes[self.current_theme]['card_bg'])
            btn.pack(anchor=tk.W, pady=2, padx=5, fill=tk.X)
            
    def filter_by_tag(self, tag):
        """Фильтр по тегу с анимацией"""
        filtered = nm.get_notes_by_tag(tag)
        self.notes_listbox.delete(0, tk.END)
        
        for note in filtered:
            fav_star = "⭐ " if note.get('is_favorite', False) else "   "
            display_text = f"{fav_star}[{note['id']}] {note['title']}"
            self.notes_listbox.insert(tk.END, display_text)
            
        self.update_status(f"🏷️ Найдено {len(filtered)} заметок с тегом #{tag}")
        
    def search_notes(self):
        """Поиск с подсветкой"""
        keyword = self.search_var.get().strip()
        if not keyword:
            self.refresh_note_list()
            return
            
        results = nm.search_notes(keyword)
        self.notes_listbox.delete(0, tk.END)
        
        if results:
            for note in results:
                fav_star = "⭐ " if note.get('is_favorite', False) else "   "
                display_text = f"{fav_star}[{note['id']}] {note['title']}"
                self.notes_listbox.insert(tk.END, display_text)
            self.update_status(f"🔍 Найдено {len(results)} заметок по запросу '{keyword}'")
        else:
            self.notes_listbox.insert(tk.END, f"❌ Ничего не найдено для '{keyword}'")
            self.update_status("😔 Результатов не найдено")
            
    def on_note_select(self, event):
        """Выбор заметки с анимацией"""
        selection = self.notes_listbox.curselection()
        if not selection:
            return
            
        selected_text = self.notes_listbox.get(selection[0])
        if selected_text.startswith("✨") or selected_text.startswith("❌"):
            return
            
        try:
            match = re.search(r'\[(\d+)\]', selected_text)
            if match:
                note_id = int(match.group(1))
                notes = nm.get_all_notes()
                
                for note in notes:
                    if note['id'] == note_id:
                        # Анимация загрузки
                        self.title_entry.delete(0, tk.END)
                        self.title_entry.insert(0, note['title'])
                        
                        self.content_text.delete(1.0, tk.END)
                        self.content_text.insert(1.0, note['content'])
                        
                        tags_str = ', '.join(note.get('tags', []))
                        self.tags_entry.delete(0, tk.END)
                        self.tags_entry.insert(0, tags_str)
                        
                        self.current_note_id = note_id
                        self.update_status(f"📝 Редактирование: {note['title']}")
                        
                        # Анимация подсветки
                        self.title_entry.config(bg='#e3f2fd')
                        self.root.after(500, lambda: self.title_entry.config(bg=self.themes[self.current_theme]['card_bg']))
                        break
        except Exception as e:
            print(f"Error: {e}")
            
    def save_note(self):
        """Сохранение заметки с анимацией"""
        title = self.title_entry.get().strip()
        content = self.content_text.get(1.0, tk.END).strip()
        tags = [t.strip() for t in self.tags_entry.get().split(',') if t.strip()]
        
        if not title:
            messagebox.showwarning("Внимание", "❌ Введите заголовок заметки!")
            self.title_entry.focus()
            return
            
        if not content:
            messagebox.showwarning("Внимание", "❌ Введите содержание заметки!")
            self.content_text.focus()
            return
            
        try:
            if hasattr(self, 'current_note_id') and self.current_note_id:
                # Обновление существующей заметки
                if nm.update_note(self.current_note_id, title, content, tags):
                    self.update_status("✅ Заметка успешно обновлена!")
                    self.animate_save_success()
                    messagebox.showinfo("Успех", "✨ Заметка успешно обновлена!")
                else:
                    messagebox.showerror("Ошибка", "❌ Не удалось обновить заметку!")
            else:
                # Добавление новой заметки
                note_id = nm.add_note(title, content, tags)
                self.update_status(f"✅ Новая заметка добавлена! (ID: {note_id})")
                self.animate_save_success()
                messagebox.showinfo("Успех", f"✨ Заметка успешно добавлена!\nID: {note_id}")
                self.current_note_id = note_id
                
            self.refresh_note_list()
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"❌ Не удалось сохранить заметку:\n{str(e)}")
            
    def animate_save_success(self):
        """Анимация успешного сохранения"""
        # Меняем цвет статусной строки
        original_bg = self.status_label.cget('bg')
        self.status_label.config(bg='#4caf50', fg='white')
        self.root.after(1000, lambda: self.status_label.config(bg=original_bg, fg=self.themes[self.current_theme]['fg']))
        
        # Мигаем индикатором автосохранения
        self.auto_save_indicator.itemconfig(self.auto_save_circle, fill='#ff9800')
        self.root.after(500, lambda: self.auto_save_indicator.itemconfig(self.auto_save_circle, fill='#4caf50'))
        
    def add_note(self):
        """Новая заметка"""
        self.title_entry.delete(0, tk.END)
        self.content_text.delete(1.0, tk.END)
        self.tags_entry.delete(0, tk.END)
        self.current_note_id = None
        self.title_entry.focus()
        self.update_status("✨ Создание новой заметки. Введите заголовок и содержание.")
        
    def delete_note(self):
        """Удаление с подтверждением"""
        if not hasattr(self, 'current_note_id') or not self.current_note_id:
            messagebox.showwarning("Внимание", "❌ Выберите заметку для удаления!")
            return
            
        # Получаем заголовок для подтверждения
        title = self.title_entry.get().strip() or "без названия"
            
        if messagebox.askyesno("Подтверждение", f"🗑️ Удалить заметку '{title}'?\n\nЭто действие нельзя отменить!"):
            if nm.delete_note(self.current_note_id):
                self.update_status("🗑️ Заметка успешно удалена")
                self.title_entry.delete(0, tk.END)
                self.content_text.delete(1.0, tk.END)
                self.tags_entry.delete(0, tk.END)
                self.current_note_id = None
                self.refresh_note_list()
                messagebox.showinfo("Успех", "✅ Заметка удалена!")
            else:
                messagebox.showerror("Ошибка", "❌ Не удалось удалить заметку!")
                
    def toggle_favorite(self):
        """Переключение избранного"""
        if not hasattr(self, 'current_note_id') or not self.current_note_id:
            messagebox.showwarning("Внимание", "❌ Выберите заметку!")
            return
            
        if nm.toggle_favorite(self.current_note_id):
            # Получаем текущий статус
            notes = nm.get_all_notes()
            for note in notes:
                if note['id'] == self.current_note_id:
                    status = "добавлена в избранное" if note.get('is_favorite', False) else "удалена из избранного"
                    self.update_status(f"⭐ Заметка {status}")
                    break
            self.refresh_note_list()
            
    def set_reminder(self):
        """Установка напоминания"""
        if not hasattr(self, 'current_note_id') or not self.current_note_id:
            messagebox.showwarning("Внимание", "❌ Выберите заметку!")
            return
            
        reminder_time = simpledialog.askstring("Напоминание", 
                                               "⏰ Введите дату и время\n\nФормат: ГГГГ-ММ-ДД ЧЧ:ММ\n\nПример: 2024-12-31 23:59")
        if reminder_time:
            try:
                # Проверка формата даты
                datetime.strptime(reminder_time, "%Y-%m-%d %H:%M")
                if nm.set_reminder(self.current_note_id, reminder_time):
                    messagebox.showinfo("Успех", "🔔 Напоминание установлено!")
                    self.update_status("🔔 Напоминание установлено")
                    self.refresh_note_list()
            except ValueError:
                messagebox.showerror("Ошибка", "❌ Неверный формат даты!\nИспользуйте: ГГГГ-ММ-ДД ЧЧ:ММ")
                
    def add_tag(self):
        """Добавление тега"""
        tag = simpledialog.askstring("Добавить тег", "🏷️ Введите тег:\n\n(например: работа, личное, идеи)")
        if tag:
            tag = tag.strip().lower()
            current_tags = self.tags_entry.get().strip()
            if current_tags:
                # Проверяем, нет ли уже такого тега
                existing_tags = [t.strip().lower() for t in current_tags.split(',')]
                if tag not in existing_tags:
                    self.tags_entry.insert(tk.END, f", {tag}")
                    self.update_status(f"🏷️ Тег '{tag}' добавлен")
                else:
                    self.update_status(f"⚠️ Тег '{tag}' уже существует")
            else:
                self.tags_entry.insert(0, tag)
                self.update_status(f"🏷️ Тег '{tag}' добавлен")
                
    def export_notes(self, format_type):
        """Экспорт заметок"""
        filename = filedialog.asksaveasfilename(
            defaultextension=f".{format_type}",
            filetypes=[(f"{format_type.upper()} files", f"*.{format_type}"),
                      (f"All files", "*.*")]
        )
        if filename:
            if nm.export_to_file(filename, format_type):
                messagebox.showinfo("Успех", f"📁 Заметки экспортированы в:\n{filename}")
                self.update_status("📤 Экспорт выполнен успешно")
            else:
                messagebox.showerror("Ошибка", "❌ Не удалось экспортировать заметки!")
                
    def import_notes(self):
        """Импорт заметок"""
        filename = filedialog.askopenfilename(filetypes=[("JSON files", "*.json"), ("All files", "*.*")])
        if filename:
            if messagebox.askyesno("Подтверждение", "Импорт добавит заметки к существующим. Продолжить?"):
                if nm.import_from_file(filename):
                    messagebox.showinfo("Успех", "📥 Заметки импортированы!")
                    self.refresh_note_list()
                    self.update_status("📥 Импорт выполнен успешно")
                else:
                    messagebox.showerror("Ошибка", "❌ Не удалось импортировать заметки!")
                
    def filter_by_date(self, event):
        """Фильтр по дате"""
        selection = self.calendar_listbox.curselection()
        if not selection:
            return
            
        date_text = self.calendar_listbox.get(selection[0])
        # Извлекаем дату из текста
        match = re.search(r'(\d{2}\.\d{2}\.\d{4})', date_text)
        if match:
            date_str = datetime.strptime(match.group(1), "%d.%m.%Y").strftime("%Y-%m-%d")
            filtered_notes = nm.get_notes_by_date(date_str)
            
            self.notes_listbox.delete(0, tk.END)
            for note in filtered_notes:
                fav_star = "⭐ " if note.get('is_favorite', False) else "   "
                display_text = f"{fav_star}[{note['id']}] {note['title']}"
                self.notes_listbox.insert(tk.END, display_text)
                
            self.update_status(f"📅 Заметки за {match.group(1)}: {len(filtered_notes)} шт.")
            
    def start_auto_save(self):
        """Автосохранение с индикатором"""
        def auto_save():
            while self.auto_save_running:
                time.sleep(60)  # Каждую минуту
                if hasattr(self, 'current_note_id') and self.current_note_id:
                    self.root.after(0, self.auto_save_current_note)
                    
        thread = threading.Thread(target=auto_save, daemon=True)
        thread.start()
        
    def auto_save_current_note(self):
        """Автосохранение с миганием индикатора"""
        if hasattr(self, 'current_note_id') and self.current_note_id:
            title = self.title_entry.get().strip()
            content = self.content_text.get(1.0, tk.END).strip()
            tags = [t.strip() for t in self.tags_entry.get().split(',') if t.strip()]
            
            if title and content:
                nm.update_note(self.current_note_id, title, content, tags)
                # Мигание индикатора
                self.auto_save_indicator.itemconfig(self.auto_save_circle, fill='#ff9800')
                self.root.after(500, lambda: self.auto_save_indicator.itemconfig(self.auto_save_circle, fill='#4caf50'))
                
    def check_reminders(self):
        """Проверка напоминаний"""
        def check():
            while True:
                time.sleep(30)
                notes = nm.get_all_notes()
                now = datetime.now().strftime("%Y-%m-%d %H:%M")
                
                for note in notes:
                    if note.get('reminder') and note['reminder'] <= now:
                        self.root.after(0, lambda n=note: self.show_reminder(n))
                        nm.set_reminder(note['id'], None)
                        
        thread = threading.Thread(target=check, daemon=True)
        thread.start()
        
    def show_reminder(self, note):
        """Показ напоминания с анимацией"""
        result = messagebox.askyesno("🔔 НАПОМИНАНИЕ", 
                                     f"⏰ Время просмотреть заметку:\n\n📝 {note['title']}\n\n📅 Создана: {note['created_at']}\n\nОткрыть сейчас?")
        if result:
            # Находим и открываем заметку
            notes = nm.get_all_notes()
            for n in notes:
                if n['id'] == note['id']:
                    self.title_entry.delete(0, tk.END)
                    self.title_entry.insert(0, n['title'])
                    self.content_text.delete(1.0, tk.END)
                    self.content_text.insert(1.0, n['content'])
                    self.current_note_id = note['id']
                    self.update_status(f"🔔 Открыта заметка по напоминанию: {note['title']}")
                    break

def main():
    root = tk.Tk()
    app = ModernNoteApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()