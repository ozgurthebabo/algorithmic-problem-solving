def last_digit(text):
    digits = [ch for ch in text if ch.isdigit()]
    return digits[-1] if digits else None

# Örnek kullanım:
msg = "Your order number is 4817 - Pay 25 TL"
print(last_digit(msg))  # 7