"""Ручные эксперименты: python -m labs.lab02.experiments no-wait или sleep."""

import argparse
import os
import time

from selenium import webdriver
from selenium.webdriver.common.by import By


def run_experiment(mode):
    driver = webdriver.Chrome()
    try:
        base_url = os.getenv("BASE_URL", "https://the-internet.herokuapp.com")
        driver.get(f"{base_url.rstrip('/')}/dynamic_loading/2")
        driver.find_element(By.CSS_SELECTOR, "#start button").click()
        if mode == "sleep":
            # Учебная фиксированная пауза не гарантирует завершения загрузки.
            time.sleep(3)
        assert driver.find_element(By.ID, "finish").text == "Hello World!"
    finally:
        driver.quit()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["no-wait", "sleep"])
    run_experiment(parser.parse_args().mode)
