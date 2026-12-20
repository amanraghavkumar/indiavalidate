import argparse
import sys

from .aadhaar import check_aadhaar
from .gstin import check_gstin
from .ifsc import check_ifsc
from .mobile import check_mobile
from .pan import check_pan
from .pincode import check_pincode
from .vehicle import check_vehicle

# name on command line -> function to call
CHECKERS = {
    "pan": check_pan,
    "ifsc": check_ifsc,
    "mobile": check_mobile,
    "pincode": check_pincode,
    "aadhaar": check_aadhaar,
    "gstin": check_gstin,
    "vehicle": check_vehicle,
}


def build_parser():
    parser = argparse.ArgumentParser(prog="indiavalidate", description="Check the format of Indian IDs")
    parser.add_argument("id_type", choices=list(CHECKERS.keys()), help="which ID to check")
    parser.add_argument("value", help="the value to check")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    result = CHECKERS[args.id_type](args.value)

    if result.valid:
        print(args.id_type + ": VALID")
        # aadhaar must never print the full number
        if args.id_type == "aadhaar":
            print("masked:", result.extra["masked"])
        else:
            for key, val in result.extra.items():
                print(key + ":", val)
        return 0

    print(args.id_type + ": INVALID")
    print("reason:", result.reason)
    return 1


if __name__ == "__main__":
    sys.exit(main())
