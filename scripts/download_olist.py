from pathlib import Path
import kagglehub
import shutil

# Lokasi penyimpanan dataset
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "raw"

# Download dataset Olist
source_path = kagglehub.dataset_download(
    "olistbr/brazilian-ecommerce"
)

# Salin file CSV ke folder data/raw
DATA_DIR.mkdir(parents=True, exist_ok=True)

for csv_file in Path(source_path).glob("*.csv"):
    shutil.copy2(csv_file, DATA_DIR / csv_file.name)

print(f"Dataset berhasil disimpan di: {DATA_DIR}")