from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# 1. Берём данные: X — размеры цветков, y — их вид
X, y = load_iris(return_X_y=True)

# 2. Делим данные: 80% на обучение, 20% на проверку
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3. Создаём модель — «дерево решений»
model = DecisionTreeClassifier(random_state=42)

# 4. Обучаем её на обучающей части
model.fit(X_train, y_train)

# 5. Делаем предсказания на проверочной части
predictions = model.predict(X_test)

# 6. Смотрим, сколько угадали
print("Точность:", accuracy_score(y_test, predictions))
