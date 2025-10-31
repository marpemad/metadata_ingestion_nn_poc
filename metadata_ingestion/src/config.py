from dataclasses import dataclass
from pathlib import Path
from typing import Optional

try:
    REPO_ROOT = Path(__file__).resolve().parents[1]
except NameError:
    REPO_ROOT = Path.cwd().resolve()

SOURCES_YAML_PATH = (REPO_ROOT / "metadata" / "sources_local.yaml").resolve()

AZURE_STORAGE_KEY = "<your-azure-storage-key-here>"

@dataclass
class Config:
    raw_base: Optional[str] = None
    hub_base: Optional[str] = None
    checkpoint_base: Optional[str] = None

    @staticmethod
    def from_defaults(raw_base: str, hub_base: str, checkpoint_base: str):
        return Config(raw_base=raw_base,
                      hub_base=hub_base,
                      checkpoint_base=checkpoint_base)
