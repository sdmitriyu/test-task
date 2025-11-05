Отлично! Разбираю тестовое задание на конкретные технические задачи с четким планом реализации.

## **📋 Декомпозиция тестового задания**

### **ЭТАП 1: Архитектура и настройка проекта (День 1-2)**

**1.1. Структура репозитория:**
```
project/
├── backend/          # Django приложение
├── bot/             # Aiogram бот
├── docker-compose.yml
└── README.md
```

**1.2. Docker-окружение:**
- `docker-compose.yml` с 4 сервисами: Django, PostgreSQL, Redis, Bot
- Настройка сетей и переменных окружения

### **ЭТАП 2: Django бекенд (День 2-4)**

**2.1. Модели с кастомными PK:**
```python
# Генератор кастомных ID (без UUID/autoincrement)
def generate_task_id():
    timestamp = int(time.time() * 1000)
    random_suffix = secrets.token_hex(4)
    return f"task_{timestamp}_{random_suffix}"

class Task(models.Model):
    id = models.CharField(primary_key=True, max_length=50, default=generate_task_id)
    title = models.CharField(max_length=200)
    user_id = models.BigIntegerField()  # ID пользователя из Telegram
    category = models.ForeignKey('Category', on_delete=models.SET_NULL, null=True)
    due_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
```

**2.2. Django API (DRF):**
- `GET /api/tasks/` - список задач пользователя
- `POST /api/tasks/` - создание задачи
- `PUT /api/tasks/{id}/` - редактирование
- `DELETE /api/tasks/{id}/` - удаление

**2.3. Админка Django:**
- Настройка отображения задач, категорий
- Фильтры по пользователям/категориям

### **ЭТАП 3: Celery для уведомлений (День 4-5)**

**3.1. Celery задача для проверки просроченных задач:**
```python
@app.task
def check_overdue_tasks():
    now = timezone.now()
    overdue = Task.objects.filter(due_date__lte=now, completed=False)
    for task in overdue:
        send_telegram_notification.delay(task.user_id, f"Задача просрочена: {task.title}")
```

**3.2. Периодическая задача (Celery Beat):**
- Проверка каждые 30 минут

### **ЭТАП 4: Telegram бот на Aiogram (День 5-7)**

**4.1. Диалоги Aiogram-Dialog:**
- Диалог создания задачи (название, категория, дата)
- Диалог просмотра задач с пагинацией
- Главное меню

**4.2. Интеграция с Django API:**
```python
async def get_user_tasks(user_id):
    async with aiohttp.ClientSession() as session:
        async with session.get(f'http://django:8000/api/tasks/?user_id={user_id}') as resp:
            return await resp.json()
```

### **ЭТАП 5: Сборка и тестирование (День 7-8)**

**5.1. Docker-compose финальная настройка:**
- Настройка зависимостей между сервисами
- Health checks
- Миграции БД при запуске

**5.2. Тестирование полного цикла:**
- Создание задачи через бота → сохранение в БД → уведомление

## **🎯 Пошаговый план действий:**

### **СЕГОДНЯ:**
1. **Создать структуру папок**
2. **Написать базовый docker-compose.yml**
3. **Настроить Django проект с кастомными PK**

### **ЗАВТРА:**
4. **Реализовать модели Task и Category**
5. **Настроить Django Admin**
6. **Создать API endpoints**

### **ПОСЛЕЗАВТРА:**
7. **Настроить Celery + Redis**
8. **Реализовать уведомления**
9. **Создать базового Telegram бота**

## **⚡ Что можно параллельно скачивать:**
Пока работаешь над этапами 1-2, можешь качать нейросеть для помощи на этапах 3-5.

Начинай с **ЭТАП 1** - создание структуры проекта. Нужна помощь с каким-то конкретным пунктом?