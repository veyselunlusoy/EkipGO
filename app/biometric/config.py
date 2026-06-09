import os
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class ScannerConfig:
    # SDK yollari
    sdk_windows_path: str = field(
        default_factory=lambda: os.getenv(
            "ARATEK_SDK_WINDOWS_PATH",
            str(Path(__file__).parent / "sdk" / "windows" / "AraTrustFinger.dll"),
        )
    )
    sdk_linux_path: str = field(
        default_factory=lambda: os.getenv(
            "ARATEK_SDK_LINUX_PATH",
            str(Path(__file__).parent / "sdk" / "linux" / "libAraTrustFinger.so"),
        )
    )

    # Cihaz ayarlari
    device_timeout_ms: int = field(
        default_factory=lambda: int(os.getenv("ARATEK_DEVICE_TIMEOUT_MS", "5000"))
    )
    capture_timeout_ms: int = field(
        default_factory=lambda: int(os.getenv("ARATEK_CAPTURE_TIMEOUT_MS", "10000"))
    )
    retry_count: int = field(
        default_factory=lambda: int(os.getenv("ARATEK_RETRY_COUNT", "3"))
    )
    retry_delay_ms: int = field(
        default_factory=lambda: int(os.getenv("ARATEK_RETRY_DELAY_MS", "500"))
    )

    # Parmak izi kalite ayarlari
    min_quality_score: int = field(
        default_factory=lambda: int(os.getenv("ARATEK_MIN_QUALITY_SCORE", "40"))
    )
    match_threshold: int = field(
        default_factory=lambda: int(os.getenv("ARATEK_MATCH_THRESHOLD", "60"))
    )

    # Goruntu ayarlari
    image_width: int = field(
        default_factory=lambda: int(os.getenv("ARATEK_IMAGE_WIDTH", "300"))
    )
    image_height: int = field(
        default_factory=lambda: int(os.getenv("ARATEK_IMAGE_HEIGHT", "400"))
    )
    image_dpi: int = field(
        default_factory=lambda: int(os.getenv("ARATEK_IMAGE_DPI", "500"))
    )

    # Mod
    biometric_mode: str = field(
        default_factory=lambda: os.getenv("BIOMETRIC_MODE", "real").lower()
    )

    @property
    def is_template_mode(self) -> bool:
        return self.biometric_mode == "template"

    @property
    def is_real_mode(self) -> bool:
        return self.biometric_mode == "real"


scanner_config = ScannerConfig()
