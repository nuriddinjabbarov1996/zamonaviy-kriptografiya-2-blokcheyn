# 2-amaliy ish. Python dasturlash tilida sodda blokcheynni yaratish

"Zamonaviy kriptografiya" fanidan amaliy ish uchun dastur kodi. SHA-256 xesh funksiyasi, bloklararo bog‘lanish, soddalashtirilgan ishni bajarish isboti (PoW) va zanjir yaxlitligini tekshirishni ko‘rsatuvchi o‘quv blokcheyni.

## Fayllar

| Fayl | Vazifasi |
|---|---|
| `simple_blockchain.py` | Blokcheyn yadrosi: blok yaratish, xeshlash, PoW, zanjirni tekshirish |
| `blockchain_api.py` | Flask asosidagi mahalliy HTTP API |
| `test_blockchain.py` | To‘rtta avtomatik test |
| `api_sorovlar.ps1` | Serverga beshta so‘rovni ketma-ket yuboruvchi skript |
| `requirements.txt` | Kerakli kutubxonalar |

## O‘rnatish

Python 3.11 yoki undan yangi versiya kerak. Windows PowerShell:

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Ishga tushirish

```powershell
# Avtomatik testlar
python -m unittest -v test_blockchain.py

# Uch blokli zanjir yaratish
python simple_blockchain.py --difficulty 4

# Ma'lumot buzilishini aniqlash tajribasi
python simple_blockchain.py --difficulty 4 --tamper

# API serveri (http://127.0.0.1:5000)
python blockchain_api.py

# Ikkinchi terminalda: so'rovlarni yuborish
powershell -ExecutionPolicy Bypass -File .\api_sorovlar.ps1
```

## API

| Usul | Manzil | Vazifasi | Holat kodi |
|---|---|---|---|
| GET | `/api/health` | Server holati | 200 |
| GET | `/api/chain` | To‘liq zanjir | 200 |
| GET | `/api/chain/validate` | Yaxlitlikni tekshirish | 200 yoki 409 |
| POST | `/api/blocks` | Yangi blok yaratish | 201 yoki 400 |

## Cheklovlar

Bu faqat o‘quv modeli: tarmoq, raqamli imzo, haqiqiy kelishuv mexanizmi va doimiy saqlash yo‘q. `data` maydoni shifrlanmaydi, shuning uchun unga maxfiy axborot kiritmang.
