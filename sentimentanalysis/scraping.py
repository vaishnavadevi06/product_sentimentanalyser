import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
def get_driver():
    """Initialize and return a headless Chrome WebDriver."""
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(options=options)
def scrape_amazon(product_name, limit=10):
    driver = get_driver()
    reviews = []
    try:
        search_url = f"https://www.amazon.in/s?k={product_name.replace(' ', '+')}"
        driver.get(search_url)
        first_product = WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "a.a-link-normal.s-no-outline"))
        )
        first_product.click()
        WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))
        driver.switch_to.window(driver.window_handles[-1])
        try:
            reviews_link = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, "See all reviews"))
            )
            reviews_link.click()
        except:
            print("Amazon: No 'See all reviews' link found")
        review_blocks = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "span[data-hook='review-body']"))
        )
        for block in review_blocks[:limit]:
            text = block.text.strip()
            if text:
                reviews.append(text)
    except Exception as e:
        print("Amazon scrape error:", e)
    finally:
        driver.quit()

    return reviews
def scrape_flipkart(product_name, limit=10):
    driver = get_driver()
    reviews = []
    try:
        search_url = f"https://www.flipkart.com/search?q={product_name.replace(' ', '+')}"
        driver.get(search_url)
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div._1YokD2"))
        )
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight/2);")
        time.sleep(2)
        product_selectors = ["a._1fQZEK", "a.s1Q9rs", "a.IRpwTa"]
        first_product = None
        for selector in product_selectors:
            try:
                first_product = WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                )
                if first_product:
                    break
            except:
                continue

        if not first_product:
            print("Flipkart: No product link found")
            return []

        first_product.click()
        WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))
        driver.switch_to.window(driver.window_handles[-1])
        try:
            view_all_reviews = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.PARTIAL_LINK_TEXT, "View all reviews"))
            )
            view_all_reviews.click()
        except:
            print("Flipkart: No 'View all reviews' link found")
        review_selectors = ["div._6K-7Co", "div.t-ZTKy"]
        review_blocks = []
        for selector in review_selectors:
            try:
                review_blocks = WebDriverWait(driver, 5).until(
                    EC.presence_of_all_elements_located((By.CSS_SELECTOR, selector))
                )
                if review_blocks:
                    break
            except:
                continue

        for block in review_blocks[:limit]:
            text = block.text.strip()
            if text:
                reviews.append(text)

    except Exception as e:
        print("Flipkart scrape error:", e)
    finally:
        driver.quit()

    return reviews
if __name__ == "__main__":
    print("Amazon:", scrape_amazon("iphone 16 Plus", 5))
   