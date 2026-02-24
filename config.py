# ===============================
# 🔐 Telegram Bot Configuration
# ===============================

BOT_TOKEN = "8341647370:AAE_5uXBDaFTMiE3-Kjcp8R3hfynmKwFBq8"
ALLOWED_USER_ID = 7008410572  # Only this Telegram user can control bot

# ===============================
# 📂 Default Directories
# ===============================
HOME_DIR = "/data/data/com.termux/files/home"
STORAGE_DIR = "/data/data/com.termux/files/home/storage/shared"

# ===============================
# 📦 Backup Settings
# ===============================
BACKUP_SETTINGS = {
    "MAX_FILE_SIZE_MB": 50,    # Skip files bigger than 50MB
    "SCAN_SUBFOLDERS": True,
    "REMOVE_DUPLICATES": True
}

# ===============================
# ⚙️ Custom Multi-Line Commands
# ===============================
CUSTOM_COMMANDS = {
    "install": [
        "git clone https://ABC.com",
        "cd ABC",
        "python abc.py"
    ],
    "update_project": [
        "cd ABC",
        "git pull",
        "python abc.py"
    ],
    "clean_cache": [
        "rm -rf __pycache__",
        "rm -rf *.log"
    ]
}

# ===============================
# 🖥 Device Info Commands
# ===============================
DEVICE_INFO_COMMANDS = {
    "battery": "termux-battery-status",
    "network": "termux-connection-status",
    "model": "getprop ro.product.model",
    "brand": "getprop ro.product.brand",
    "storage": "df -h /data"
}

# ===============================
# 🎛 Menu Buttons
# ===============================
MENU_BUTTONS = [
    ["backup", "pwd"],
    ["install"],
    ["get_device_info"],
    ["update"]
]

# ===============================
# 🔄 Shortcut Commands
# ===============================
SHORTCUT_COMMANDS = {
    "update": "pkg update -y",
    "pwd": "pwd",
}
