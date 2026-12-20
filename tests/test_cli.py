from indiavalidate.cli import main
from indiavalidate._verhoeff import verhoeff_generate


BASE = "23456789012"
VALID_AADHAAR = BASE + verhoeff_generate(BASE)


def test_pan_valid_exit_code(capsys):
    code = main(["pan", "ABCPE1234F"])
    out = capsys.readouterr().out
    assert code == 0
    assert "pan: VALID" in out
    assert "holder_type: Individual" in out


def test_pan_invalid_exit_code(capsys):
    code = main(["pan", "ABCPE123"])
    out = capsys.readouterr().out
    assert code == 1
    assert "pan: INVALID" in out
    assert "reason: must be 10 characters" in out


def test_ifsc_valid(capsys):
    code = main(["ifsc", "SBIN0001234"])
    out = capsys.readouterr().out
    assert code == 0
    assert "bank_code: SBIN" in out


def test_mobile_valid(capsys):
    code = main(["mobile", "+91 98765 43210"])
    out = capsys.readouterr().out
    assert code == 0
    assert "number: 9876543210" in out


def test_pincode_valid(capsys):
    code = main(["pincode", "110 001"])
    out = capsys.readouterr().out
    assert code == 0
    assert "pincode: 110001" in out


def test_gstin_valid(capsys):
    code = main(["gstin", "27AAPFU0939F1ZV"])
    out = capsys.readouterr().out
    assert code == 0
    assert "state: Maharashtra" in out


def test_vehicle_valid(capsys):
    code = main(["vehicle", "22BH1234AA"])
    out = capsys.readouterr().out
    assert code == 0
    assert "bh_series: True" in out


def test_aadhaar_shows_only_masked(capsys):
    code = main(["aadhaar", VALID_AADHAAR])
    out = capsys.readouterr().out
    assert code == 0
    assert "XXXX XXXX " + VALID_AADHAAR[-4:] in out
    # the full number must never be printed
    assert VALID_AADHAAR not in out


def test_aadhaar_invalid_prints_reason(capsys):
    code = main(["aadhaar", "234567890123"])
    out = capsys.readouterr().out
    assert code == 1
    assert "reason: checksum does not match" in out


def test_unknown_id_type_exits(capsys):
    # argparse stops the program for a bad choice, so we catch SystemExit
    try:
        main(["voter", "ABC1234567"])
        assert False, "should have exited"
    except SystemExit as error:
        assert error.code == 2
