from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException
import time

def read_words(file_names):
    """Read words from a list of files and return them as a single list."""
    words = []
    for file_name in file_names:
        try:
            with open(file_name, 'r') as file:
                words.extend(file.read().splitlines())
        except FileNotFoundError:
            print(f"File not found: {file_name}")
    return words

def test_words_in_browser(url, words):
    """Use Selenium to test words on a webpage."""
    driver = webdriver.Chrome()

    try:
        driver.get(url)

        time.sleep(10)


        input_box = driver.find_element(By.CSS_SELECTOR, "#guess")

        for word in words:
            input_box.clear()
            input_box.send_keys(word)
            input_box.send_keys(Keys.RETURN)
            print(f"Tested word: {word}")

            time.sleep(0.2)

            if is_text_visible(driver, "Congrats!"):
                print("Congrats! The solution was found.")
                break

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        driver.quit()

def is_text_present(driver, text):
    """Check if the given text is present in the webpage."""
    try:
        return text in driver.page_source
    except NoSuchElementException:
        return False
    
def is_text_visible(driver, text):
    """Check if the given text is visible on the webpage."""
    try:
        elements = driver.find_elements(By.XPATH, f"//*[contains(text(), '{text}')]")

        for element in elements:
            if element.is_displayed():
                return True
        return False
    except NoSuchElementException:
        return False

if __name__ == "__main__":
    word_files = ["common-english.100"]
    words = read_words(word_files)

    target_url = "https://cemantle.certitudes.org/pedantle"

    test_words_in_browser(target_url, words)

    time.sleep()
