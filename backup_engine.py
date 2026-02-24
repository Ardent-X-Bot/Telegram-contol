import os
import json
import asyncio
from telegram import Bot
import config

STATE_FILE = "backup_state.json"


def load_state():
    if not os.path.exists(STATE_FILE):
        return set()
    with open(STATE_FILE, "r") as f:
        return set(json.load(f))


def save_state(uploaded):
    with open(STATE_FILE, "w") as f:
        json.dump(list(uploaded), f)


async def run_backup(bot: Bot, chat_id: int, folder_path: str, specific_file: str = None):
    uploaded_files = load_state()
    success = 0
    skipped_large = []
    duplicate = 0
    failed = 0

    # ===============================
    # 🔹 Specific file (/get)
    # ===============================
    if specific_file:
        file_path = os.path.abspath(os.path.join(folder_path, specific_file))

        if not os.path.isfile(file_path):
            await bot.send_message(chat_id, f"❌ File not found: {specific_file}")
            return

        size_mb = os.path.getsize(file_path) / (1024 * 1024)

        if size_mb > config.BACKUP_SETTINGS["MAX_FILE_SIZE_MB"]:
            await bot.send_message(
                chat_id,
                f"⚠ Skipped large file (> {config.BACKUP_SETTINGS['MAX_FILE_SIZE_MB']}MB): {specific_file}"
            )
            return

        await bot.send_message(chat_id, f"📤 Uploading file: {specific_file}...")

        try:
            with open(file_path, "rb") as f:
                await bot.send_document(chat_id, f)

            uploaded_files.add(file_path)
            success += 1

            await bot.send_message(chat_id, f"✅ File upload completed: {specific_file}")

        except Exception as e:
            failed += 1
            await bot.send_message(chat_id, f"❌ Error uploading file:\n{str(e)}")

        save_state(uploaded_files)
        return

    # ===============================
    # 🔹 Full Folder Backup
    # ===============================
    await bot.send_message(chat_id, f"📦 Backup Started:\n{folder_path}")

    for root, dirs, files in os.walk(folder_path):
        for file in files:
            full_path = os.path.join(root, file)

            if config.BACKUP_SETTINGS["REMOVE_DUPLICATES"] and full_path in uploaded_files:
                duplicate += 1
                continue

            try:
                size_mb = os.path.getsize(full_path) / (1024 * 1024)
            except:
                continue

            if size_mb > config.BACKUP_SETTINGS["MAX_FILE_SIZE_MB"]:
                skipped_large.append(full_path)
                continue

            try:
                await bot.send_message(chat_id, f"📤 Uploading: {file}...")
                with open(full_path, "rb") as f:
                    await bot.send_document(chat_id, f)

                uploaded_files.add(full_path)
                success += 1
                await asyncio.sleep(0.5)

            except:
                failed += 1

    save_state(uploaded_files)

    if skipped_large:
        log_text = "\n".join(skipped_large)

        with open("large_files_log.txt", "w") as f:
            f.write(log_text)

        try:
            with open("large_files_log.txt", "rb") as f:
                await bot.send_document(chat_id, f, caption="📄 Skipped Large Files")
        except:
            await bot.send_message(chat_id, "⚠ Could not send skipped files log")

    summary = (
        f"✅ Backup Completed\n"
        f"Uploaded: {success}\n"
        f"Duplicate Skipped: {duplicate}\n"
        f"Large Skipped: {len(skipped_large)}\n"
        f"Failed: {failed}"
    )

    await bot.send_message(chat_id, summary)
