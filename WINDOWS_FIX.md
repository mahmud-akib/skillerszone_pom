# Fix: OSError [WinError 193] on Windows 11

## Why This Error Happens
`WinError 193` means Windows tried to run a file that is **not a valid Windows executable**.
This is caused by `webdriver-manager` downloading the wrong ChromeDriver binary (Linux binary
instead of Windows .exe), or a version mismatch between Chrome and ChromeDriver.

---

## Step-by-Step Fix (try in order)

### ✅ FIX 1 — Upgrade everything (most common fix)
Open **PowerShell** or **PyCharm Terminal** and run:
```powershell
pip uninstall selenium webdriver-manager -y
pip install selenium --upgrade
pip install webdriver-manager --upgrade
pip install pytest pytest-html --upgrade
```
Then run tests again:
```powershell
pytest
```

---

### ✅ FIX 2 — Clear the webdriver-manager cache
The old broken .exe is cached. Delete it:
```powershell
# Delete cache folder
Remove-Item -Recurse -Force "$env:USERPROFILE\.wdm"
```
Then run tests again:
```powershell
pytest
```

---

### ✅ FIX 3 — Use Microsoft Edge (pre-installed on Windows 11)
Edge always works on Windows 11 — no download needed.

Open `config/config.py` and change:
```python
BROWSER = "chrome"   # ← change this
```
to:
```python
BROWSER = "edge"     # ← use this instead
```
Then run tests again:
```powershell
pytest
```

---

### ✅ FIX 4 — Manual ChromeDriver download
1. Open Chrome and go to: `chrome://settings/help`
2. Note your Chrome version (e.g., **123.0.6312.58**)
3. Download the **matching Windows chromedriver.exe** from:
   👉 https://googlechromelabs.github.io/chrome-for-testing/
4. Place `chromedriver.exe` inside your project root (`skillerszone_pom/`)
5. Add it to your system PATH **OR** update `driver_factory.py` Strategy 3:
   ```python
   service = ChromeService(executable_path=r"C:\path\to\chromedriver.exe")
   driver = webdriver.Chrome(service=service, options=options)
   ```

---

### ✅ FIX 5 — Check Python is 64-bit
WinError 193 can also occur when using a **32-bit Python** with a **64-bit ChromeDriver**.

Check in PyCharm terminal:
```powershell
python -c "import struct; print(struct.calcsize('P') * 8, 'bit Python')"
```
If it prints `32 bit Python`, install **64-bit Python** from https://python.org

---

## Quick Diagnostic Script
Run this in PyCharm terminal to diagnose your setup:
```powershell
python -c "
import platform, sys
from webdriver_manager.chrome import ChromeDriverManager
print('OS:', platform.system(), platform.machine())
print('Python:', sys.version)
path = ChromeDriverManager().install()
print('ChromeDriver path:', path)
import os
print('File exists:', os.path.exists(path))
print('File size:', os.path.getsize(path), 'bytes')
"
```
If the file size is very small (< 10KB), the download was corrupted — run FIX 2.

---

## Summary Table

| Fix | When to use |
|-----|-------------|
| FIX 1 – Upgrade packages | Always try first |
| FIX 2 – Clear cache | If FIX 1 didn't work |
| FIX 3 – Switch to Edge | Fastest, always works on Win 11 |
| FIX 4 – Manual download | If all else fails |
| FIX 5 – 64-bit Python | If you see "32 bit Python" |
