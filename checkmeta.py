import threading
import time
import random
import traceback
import tkinter as tk
from tkinter import messagebox

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from fake_useragent import UserAgent
from webdriver_manager.chrome import ChromeDriverManager

class FBHackedRecoveryTool:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("TOOL RECOVER FACEBOOK")
        self.root.geometry("590x390")
        self.root.resizable(False, False)
        
        self.driver = None
        self.running = False
        self.attempt = 0
        
        self.create_gui()

    def create_gui(self):
        # Label nhập tài khoản
        self.label_email = tk.Label(self.root, text="Email / Phone Number:", font=("Arial", 12, "bold"))
        self.label_email.pack(pady=10)
        
        self.entry = tk.Entry(self.root, width=40, font=("Arial", 12))
        self.entry.pack(pady=5)
        self.entry.focus()
        
        # Frame chứa các nút bấm
        self.btn_frame = tk.Frame(self.root)
        self.btn_frame.pack(pady=20)
        
        # Nút START
        self.btn_start = tk.Button(
            self.btn_frame, text="🚀 START ULTRA FAST", 
            bg="#1877f2", fg="white", width=20, height=2, 
            command=self.start_thread
        )
        self.btn_start.pack(side=tk.LEFT, padx=10)
        
        # Nút STOP
        self.btn_stop = tk.Button(
            self.btn_frame, text="⛔ STOP", 
            bg="#dc3545", fg="white", width=15, height=2, 
            state="disabled", command=self.stop
        )
        self.btn_stop.pack(side=tk.LEFT, padx=10)
        
        # Nhãn hiển thị số lần thử (Attempt)
        self.attempt_label = tk.Label(self.root, text="Attempt: 0", font=("Arial", 10))
        self.attempt_label.pack(pady=5)
        
        # Nhãn hiển thị trạng thái (Status)
        self.status = tk.Label(self.root, text="Ready...", fg="blue", font=("Arial", 10))
        self.status.pack(pady=10)

    def random_user_agent(self):
        try:
            ua = UserAgent()
            return ua.random
        except Exception:
            # Trả về User-Agent mặc định nếu thư viện fake_useragent lỗi
            return "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

    def start_thread(self):
        email = self.entry.get().strip()
        if not email:
            messagebox.showwarning("Missing Information", "Please enter email or phone number!")
            return
        
        self.running = True
        self.btn_start.config(state="disabled")
        self.btn_stop.config(state="normal")
        
        # Chạy vòng lặp spam trong một luồng (thread) riêng biệt để không gây đơ Giao diện (GUI)
        self.loop_thread = threading.Thread(target=self.ultra_fast_loop, args=(email,), daemon=True)
        self.loop_thread.start()

    def stop(self):
        self.running = False
        self.status.config(text="Stopped by user", fg="red")
        self.btn_start.config(state="normal")
        self.btn_stop.config(state="disabled")
        if self.driver:
            try:
                self.driver.quit()
            except Exception:
                pass

    def ultra_fast_loop(self, email):
        self.attempt = 0
        while self.running:
            self.attempt += 1
            print(f"\n=== ATTEMPT #{self.attempt} ===")
            self.attempt_label.config(text=f"Attempt: {self.attempt}")
            self.status.config(text=f"Attempt {self.attempt} - Retrying...", fg="orange")
            
            success = self.run_single_attempt(email)
            if success:
                self.status.config(text="🎉 SUCCESS: Meta AI Found!", fg="green")
                messagebox.showinfo("SUCCESS", f"Meta AI Detected!\nAccount: {email}\nAttempts: {self.attempt}")
                self.stop()
                break
                
            time.sleep(random.randint(1, 3)) # Nghỉ ngơi ngẫu nhiên để tránh bị chặn nhanh

    def run_single_attempt(self, email):
        print("[*] Starting...")
        options = Options()
        
        # Cấu hình bypass bẫy bot nâng cao của Selenium
        user_agent = self.random_user_agent()
        print(f"Using User-Agent: {user_agent}")
        options.add_argument(f"user-agent={user_agent}")
        options.add_argument("--start-maximized")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)
        
        try:
            print("[*] Opening Chrome...")
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=options)
            
            # Ẩn thuộc tính navigator.webdriver của Selenium
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            print("[+] Chrome opened successfully")
            
            print("[*] Navigating to facebook.com/hacked...")
            self.driver.get("https://www.facebook.com/hacked")
            print("[+] Page loaded")
            
            # Thực hiện chuỗi hành động click & tìm kiếm tài khoản
            self.click_next_button(self.driver)
            self.input_email(self.driver, email)
            self.click_submit(self.driver)
            
            time.sleep(3) # Đợi trang phản hồi
            
            self.handle_account_selection(self.driver)
            self.click_recover_button(self.driver)
            
            # Kiểm tra xem có dính/được hỗ trợ bởi Meta AI không
            meta_detected = self.check_meta_ai(self.driver)
            
            try:
                self.driver.quit()
            except Exception:
                pass
                
            return meta_detected
            
        except Exception as e:
            print(f"[ERROR] {e}")
            traceback.print_exc()
            if self.driver:
                try:
                    self.driver.quit()
                except Exception:
                    pass
            return False

    def click_next_button(self, driver):
        print("Searching for Next button...")
        wait = WebDriverWait(driver, 10)
        # Tìm nút có chữ "Next" hoặc "Tiếp tục" tùy ngôn ngữ
        xpath = '//div[@aria-label="Next" and @role="button"]'
        try:
            element = wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            element.click()
            print("✓ Clicked Next")
        except Exception as e:
            print(f"✗ Next button not found: {e}")

    def input_email(self, driver, email):
        print("Searching for email input...")
        wait = WebDriverWait(driver, 10)
        selector = "input#identify_email"
        try:
            field = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, selector)))
        except Exception:
            selector = 'input[name="email"]'
            field = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, selector)))
            
        field.clear()
        field.send_keys(email)
        print(f"✓ Email entered: {email}")

    def click_submit(self, driver):
        print("Searching for submit button...")
        wait = WebDriverWait(driver, 10)
        try:
            btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[name="did_submit"], button[type="submit"]')))
            btn.click()
            print("✓ Clicked Submit")
        except Exception:
            print("✗ Submit button not found (Selenium). Trying JavaScript click...")
            try:
                driver.execute_script('document.querySelector("button[name=\'did_submit\']").click()')
                print("✓ Clicked Submit (JS)")
            except Exception as e2:
                print(f"✗ Submit button JS click failed: {e2}")

    def handle_account_selection(self, driver):
        print("Choosing randomly 'This is my account'...")
        # Tìm liên kết xác nhận tài khoản
        xpath = '//a[contains(text(), "This is my account") or contains(text(), "Đây là tài khoản của tôi")]'
        buttons = driver.find_elements(By.XPATH, xpath)
        if buttons:
            print("✓ Found accounts -> Choosing randomly")
            chosen = random.choice(buttons)
            chosen.click()
            print("✓ Randomly selected an account")
            return True
            
        # Kiểm tra nếu trang bắt chọn tài khoản nhưng không thấy nút cụ thể
        xpath_page = '//h2[contains(text(), "Choose your account") or contains(text(), "Chọn tài khoản")]'
        if driver.find_elements(By.XPATH, xpath_page):
            print("⚠ Account selection page detected but no buttons found")
        return False

    def click_recover_button(self, driver):
        print("Searching for Recover button...")
        wait = WebDriverWait(driver, 10)
        xpath = '//span[contains(text(),"Recover")]/ancestor::div[@role="none"]'
        try:
            element = wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            element.click()
            print("✓ Clicked Recover")
        except Exception:
            print("✗ Recover button (Selenium) not found. Trying JS injection...")
            js_script = """
                let spans = document.querySelectorAll('span');
                for (let s of spans) {
                    if (s.innerText.trim() === 'Recover' || s.innerText.trim() === 'Khôi phục') {
                        let parent = s.closest('div[role="none"]');
                        if (parent) { parent.click(); return true; }
                    }
                }
                return false;
            """
            res = driver.execute_script(js_script)
            if res:
                print("✓ Clicked Recover (JS)")
            else:
                print("✗ Recover button JS click failed")

    def check_meta_ai(self, driver):
        print("Checking for Meta AI support button...")
        # Kiểm tra sự xuất hiện của nút Hỗ trợ/Chat từ Meta AI
        xpath = '//div[contains(@aria-label, "chat với chúng tôi") or contains(@aria-label, "chat with us")]'
        elements = driver.find_elements(By.XPATH, xpath)
        if elements:
            print("🚨 META AI DETECTED!")
            return True
        print("✗ Meta AI not detected on this attempt")
        return False

if __name__ == "__main__":
    app = FBHackedRecoveryTool()
    app.root.mainloop()