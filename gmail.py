"""
Auto Create Gmail - Educational Purpose Only
Menggunakan Selenium dengan fallback selector dan anti-detection basic
"""

import time
import random
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# ========== KONFIGURASI ==========
CSV_FILE = "akun.csv"          # Format: first_name,last_name,password
USE_HEADLESS = False           # True jika tanpa GUI (perlu xvfb di server)
WAIT_TIME = 20                 # detik timeout
USER_DATA_DIR = None           # Isi dengan path profile Chrome untuk session persisten (opsional)

# ========== FUNGSI BANTU ==========
def random_delay(min_sec=0.5, max_sec=1.5):
    """Jeda acak untuk menghindari deteksi bot"""
    time.sleep(random.uniform(min_sec, max_sec))

def click_next(driver, wait):
    """Mencoba berbagai selector tombol Next"""
    selectors = [
        (By.ID, "accountDetailsNext"),
        (By.CSS_SELECTOR, "#accountDetailsNext"),
        (By.XPATH, "//span[text()='Next' or text()='Berikutnya']"),
        (By.XPATH, "//button[contains(@jsname, 'V67aGc')]"),
        (By.CSS_SELECTOR, "button[jsname='V67aGc']"),
        (By.XPATH, "//div[@role='button' and text()='Next']"),
        (By.XPATH, "//span[contains(text(),'Next')]"),
        (By.XPATH, "//span[contains(text(),'Berikutnya')]")
    ]
    for by, selector in selectors:
        try:
            btn = wait.until(EC.element_to_be_clickable((by, selector)))
            btn.click()
            print("   ✅ Tombol Next diklik.")
            return True
        except:
            continue
    print("   ❌ Gagal klik Next - mungkin CAPTCHA atau form berubah.")
    return False

def setup_driver():
    """Inisialisasi ChromeDriver dengan opsi anti-deteksi"""
    options = Options()
    if USE_HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1280,800")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)
    
    # User agent modern
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36")
    
    if USER_DATA_DIR:
        options.add_argument(f"--user-data-dir={USER_DATA_DIR}")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    return driver

# ========== PROSES UTAMA ==========
def create_gmail_account(first_name, last_name, password, driver, wait):
    """Membuat satu akun Gmail"""
    url = "https://accounts.google.com/signup/v2/webcreateaccount?flowName=GlifWebSignIn&flowEntry=SignUp"
    driver.get(url)
    random_delay(1, 2)
    
    # Step 1: Nama depan & belakang
    try:
        first_name_field = wait.until(EC.presence_of_element_located((By.ID, "firstName")))
        first_name_field.clear()
        first_name_field.send_keys(first_name)
        random_delay(0.3, 0.8)
        
        last_name_field = driver.find_element(By.ID, "lastName")
        last_name_field.clear()
        last_name_field.send_keys(last_name)
        random_delay(0.3, 0.8)
        
        if not click_next(driver, wait):
            return False
        print(f"   ✅ Nama {first_name} {last_name} terisi.")
    except Exception as e:
        print(f"   ❌ Error step nama: {e}")
        return False
    
    # Step 2: Username (opsional, kadang langsung ke password)
    try:
        username_field = wait.until(EC.presence_of_element_located((By.ID, "username")))
        # Buat username dari nama + angka random
        base = f"{first_name.lower()}{last_name.lower()}{random.randint(100,999)}"
        username_field.clear()
        username_field.send_keys(base)
        random_delay(0.5, 1)
        click_next(driver, wait)
        print(f"   ✅ Username {base}@gmail.com dibuat.")
    except:
        print("   ⚠️ Form username tidak muncul, lanjut ke password.")
    
    # Step 3: Password
    try:
        passwd = wait.until(EC.presence_of_element_located((By.NAME, "Passwd")))
        passwd.clear()
        passwd.send_keys(password)
        random_delay(0.3, 0.7)
        confirm = driver.find_element(By.NAME, "ConfirmPasswd")
        confirm.clear()
        confirm.send_keys(password)
        random_delay(0.3, 0.7)
        if not click_next(driver, wait):
            return False
        print("   ✅ Password terisi.")
    except Exception as e:
        print(f"   ❌ Error step password: {e}")
        return False
    
    # Step 4: Nomor telepon (opsional - bisa dilewati)
    try:
        # Coba cari tombol "Skip" atau "Lewati"
        skip_selectors = [
            (By.XPATH, "//span[text()='Skip' or text()='Lewati']"),
            (By.XPATH, "//button[contains(.,'Skip')]"),
            (By.XPATH, "//div[@role='button' and text()='Skip']")
        ]
        for by, sel in skip_selectors:
            try:
                skip_btn = wait.until(EC.element_to_be_clickable((by, sel)))
                skip_btn.click()
                print("   ✅ Melewati verifikasi nomor telepon.")
                random_delay(1, 2)
                break
            except:
                continue
        else:
            # Tidak ada skip, mungkin harus input nomor. Script berhenti.
            print("   ⚠️ Google meminta verifikasi nomor telepon. Tidak bisa melanjutkan otomatis.")
            return False
    except:
        print("   ⚠️ Halaman verifikasi nomor tidak muncul?")
    
    # Step 5: Persetujuan syarat & ketentuan (jika ada)
    try:
        agree_selectors = [
            (By.XPATH, "//span[text()='I agree' or text()='Saya setuju']"),
            (By.XPATH, "//button[contains(.,'I agree')]"),
            (By.CSS_SELECTOR, "[jsname='V67aGc']")
        ]
        for by, sel in agree_selectors:
            try:
                agree = wait.until(EC.element_to_be_clickable((by, sel)))
                agree.click()
                print("   ✅ Menyetujui syarat.")
                break
            except:
                continue
    except:
        pass
    
    # Sukses
    print("   🎉 Akun berhasil dibuat!")
    return True

# ========== MAIN ==========
if __name__ == "__main__":
    # Baca file CSV
    try:
        df = pd.read_csv(CSV_FILE)
        print(f"📂 Memuat {len(df)} akun dari {CSV_FILE}")
    except FileNotFoundError:
        print(f"❌ File {CSV_FILE} tidak ditemukan! Buat file dengan kolom: first_name,last_name,password")
        exit()
    except Exception as e:
        print(f"❌ Error baca CSV: {e}")
        exit()
    
    # Setup driver
    driver = setup_driver()
    wait = WebDriverWait(driver, WAIT_TIME)
    
    success_count = 0
    for idx, row in df.iterrows():
        print(f"\n🚀 Membuat akun ke-{idx+1}: {row['first_name']} {row['last_name']}")
        if create_gmail_account(row['first_name'], row['last_name'], row['password'], driver, wait):
            success_count += 1
        else:
            print(f"❌ Gagal membuat akun {row['first_name']}")
            # Jeda lebih lama sebelum coba lagi
            random_delay(5, 10)
    
    driver.quit()
    print(f"\n✨ Selesai. Berhasil: {success_count}/{len(df)} akun.")