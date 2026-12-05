import math
import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    base_url: str
    browser_name: str
    timeout: float
    artifacts_dir: Path

    @classmethod
    def from_env(cls):
        browser_name = os.getenv("BROWSER", "chrome").strip().lower()
        if browser_name not in {"chrome", "firefox", "edge"}:
            raise ValueError("BROWSER должен быть chrome, firefox или edge")
        timeout = float(os.getenv("TIMEOUT", "10"))
        if not math.isfinite(timeout) or timeout <= 0:
            raise ValueError(
                "TIMEOUT должен быть конечным положительным числом"
            )
        root = Path(__file__).resolve().parents[2]
        artifacts_dir = Path(os.getenv("ARTIFACTS_DIR", "artifacts"))
        if not artifacts_dir.is_absolute():
            artifacts_dir = root / artifacts_dir
        return cls(
            base_url=os.getenv(
                "BASE_URL", "https://the-internet.herokuapp.com"
            ).rstrip("/"),
            browser_name=browser_name,
            timeout=timeout,
            artifacts_dir=artifacts_dir,
        )
