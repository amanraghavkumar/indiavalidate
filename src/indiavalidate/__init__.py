__version__ = "0.1.0"

from .result import ValidationResult
from .pan import check_pan, is_valid_pan, get_pan_type
from .ifsc import check_ifsc, is_valid_ifsc, get_bank_code
from .mobile import check_mobile, is_valid_mobile, clean_mobile
from .pincode import check_pincode, is_valid_pincode, clean_pincode, get_pincode_zone
from .aadhaar import check_aadhaar, is_valid_aadhaar, clean_aadhaar, mask_aadhaar
from .gstin import check_gstin, is_valid_gstin, get_gstin_state, get_gstin_pan
from .vehicle import check_vehicle, is_valid_vehicle, get_vehicle_state_code, is_bh_series

__all__ = [
    "__version__",
    "ValidationResult",
    "check_pan",
    "is_valid_pan",
    "get_pan_type",
    "check_ifsc",
    "is_valid_ifsc",
    "get_bank_code",
    "check_mobile",
    "is_valid_mobile",
    "clean_mobile",
    "check_pincode",
    "is_valid_pincode",
    "clean_pincode",
    "get_pincode_zone",
    "check_aadhaar",
    "is_valid_aadhaar",
    "clean_aadhaar",
    "mask_aadhaar",
    "check_gstin",
    "is_valid_gstin",
    "get_gstin_state",
    "get_gstin_pan",
    "check_vehicle",
    "is_valid_vehicle",
    "get_vehicle_state_code",
    "is_bh_series",
]
