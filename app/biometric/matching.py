from typing import Optional

from .aratek_wrapper import scanner


def verify_template(
    feature_data: bytes,
    template_data: bytes,
    security_level: int = 3,
) -> Optional[tuple[int, bool]]:
    return scanner.verify(feature_data, template_data, security_level)
