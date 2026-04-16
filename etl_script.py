import os
import pandas as pd
from datetime import datetime
import json

# 📁 Folder paths
INPUT_FOLDER = "input_files"
BRONZE_FOLDER = "bronze"
LOG_FILE = "logs/file_log.json"

# Ensure folders exist
os.makedirs(INPUT_FOLDER, exist_ok=True)
os.makedirs(BRONZE_FOLDER, exist_ok=True)
os.makedirs("logs", exist_ok=True)

print("🚀 ETL Script Started...")

# 📖 Load processed file log
if os.path.exists(LOG_FILE):
    with open(LOG_FILE, "r") as f:
        processed_files = json.load(f)
else:
    processed_files = {}

print("📂 Already processed files:", processed_files)

# 🧾 Log function
def log_message(filename, message):
    processed_files[filename] = {
        "message": message,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

# 💾 Save log file
def save_log():
    with open(LOG_FILE, "w") as f:
        json.dump(processed_files, f, indent=4)

# 🔄 Main ETL process
def process_files():
    files = os.listdir(INPUT_FOLDER)

    print("📁 Files found:", files)

    if not files:
        print("⚠️ No files to process.")
        return

    for file in files:
        file_path = os.path.join(INPUT_FOLDER, file)

        print(f"\n➡️ Processing: {file}")

        # ⏭️ Skip if already processed
        if file in processed_files:
            print(f"⏭️ {file} already loaded. Skipping...")
            continue

        try:
            # 📥 Read CSV
            df = pd.read_csv(file_path, on_bad_lines='skip')

            # ➕ Add timestamp column
            df["ingestion_time"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            # 💾 Save to bronze (overwrite if exists)
            output_path = os.path.join(BRONZE_FOLDER, file)
            df.to_csv(output_path, index=False)

            print(f"✅ {file} loaded to bronze with timestamp.")

            # 🧾 Update log
            log_message(file, "Loaded successfully")

        except Exception as e:
            print(f"❌ Error processing {file}: {str(e)}")
            log_message(file, f"Error: {str(e)}")

    # 💾 Save log after processing
    save_log()
    print("\n📌 ETL Process Completed.")

# ▶️ Run script
if __name__ == "__main__":
    process_files()