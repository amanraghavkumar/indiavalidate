from dataclasses import dataclass, field
from typing import Optional


@dataclass
class ValidationResult:
    # valid tells if the value is fine, reason says why not, extra carries useful data
    valid: bool
    reason: Optional[str] = None
    extra: dict = field(default_factory=dict)
