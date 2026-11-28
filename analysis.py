import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Загрузка данных из JSON в DataFrame
print("Загружаем данные...")
df = pd.read_json('events.json')

# Посмотрим на первые 5 строк, чтобы убедиться, что все ок
print("\nПервые 5 строк датафрейма:")
print(df.head())

# 2. Анализ данных (считаем количество каждого типа события)
print("\nРаспределение событий по типам (signature):")
event_counts = df['signature'].value_counts()
print(event_counts)

# 3. Визуализация данных
# Настроим размер графика
plt.figure(figsize=(10, 6))

# Строим горизонтальный график (barplot), так как названия событий длинные
sns.countplot(data=df, y='signature', order=event_counts.index, hue='signature', palette='viridis', legend=False)

# Добавляем заголовок и подписи осей
plt.title('Распределение событий информационной безопасности по типам', fontsize=14)
plt.xlabel('Количество инцидентов', fontsize=12)
plt.ylabel('Тип события (signature)', fontsize=12)

# Сохраняем график в картинку (чтобы прикрепить в README)
plt.tight_layout()
plt.savefig('event_distribution.png')
print("\nГрафик сохранен в файл event_distribution.png")

# Показываем график на экране
plt.show()
