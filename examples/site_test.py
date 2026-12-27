from selenium import webdriver
from selenium.webdriver.common.by import By

# Открываем браузер
driver = webdriver.Chrome()

try:
    # Переходим на учебную страницу с формой
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")
    # Разворачиваем окно: в маленьком кнопку может перекрыть другой элемент
    driver.maximize_window()

    # Находим поле ввода по его id и печатаем в него текст
    text_field = driver.find_element(By.ID, "my-text-id")
    text_field.send_keys("Привет, Selenium!")

    # Находим кнопку отправки и нажимаем её
    submit_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    submit_button.click()

    # Проверяем, что форма отправилась
    assert "Received" in driver.page_source
    print("Тест пройден!")
finally:
    # Обязательно закрываем браузер, даже если тест упал
    driver.quit()
