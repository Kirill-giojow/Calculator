import base64
import hashlib
from pathlib import Path

text = "Учебный проект"
encoded = base64.b64encode(text.encode("utf-8"))
print("Исходный текст:", text)
print("Base64:", encoded.decode("ascii"))
print("После декодирования:", base64.b64decode(encoded).decode("utf-8"))

file = Path("example.txt")
for value in ("Тест 1", "Тест 2"):
    file.write_text(value, encoding="utf-8")
    digest = hashlib.sha256(file.read_bytes()).hexdigest()
    print(f"SHA-256 для «{value}»: {digest}")