import pandas as pd
import matplotlib.pyplot as plt

# Создаём таблицу прямо в коде: месяц и продажи
data = pd.DataFrame({
    "month": ["Янв", "Фев", "Мар", "Апр", "Май"],
    "sales": [120, 150, 90, 200, 175],
})

# Анализируем
print("Средние продажи:", data["sales"].mean())
print("Лучший месяц:", data.loc[data["sales"].idxmax(), "month"])
print(data["sales"].describe())

# Визуализируем
data.plot(x="month", y="sales", kind="bar", legend=False)
plt.ylabel("Продажи")
plt.title("Продажи по месяцам")
plt.show()
