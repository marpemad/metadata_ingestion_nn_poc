from pathlib import Path

try:
    REPO_ROOT = Path(__file__).resolve().parents[1]
except NameError:
    REPO_ROOT = Path.cwd().resolve()

SOURCES_YAML_PATH = (REPO_ROOT / "metadata" / "sources_local.yaml").resolve()

AZURE_STORAGE_KEY = "<your-azure-storage-key-here>"
