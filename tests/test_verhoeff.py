from indiavalidate._verhoeff import verhoeff_check, verhoeff_generate

# 236 and 2363 are the small worked example from the textbook, not real data


def test_generate_known_example():
    assert verhoeff_generate("236") == "3"


def test_check_known_example():
    assert verhoeff_check("2363") is True


def test_check_wrong_digit():
    assert verhoeff_check("2364") is False


def test_generate_then_check():
    base = "23456789012"
    full = base + verhoeff_generate(base)
    assert verhoeff_check(full) is True


def test_check_after_changing_one_digit():
    base = "23456789012"
    full = base + verhoeff_generate(base)
    wrong = full[:7] + str((int(full[7]) + 1) % 10) + full[8:]
    assert verhoeff_check(wrong) is False


def test_check_after_swapping_adjacent_digits():
    base = "23456789012"
    full = base + verhoeff_generate(base)
    wrong = full[:3] + full[4] + full[3] + full[5:]
    assert verhoeff_check(wrong) is False


def test_check_empty_string():
    # empty string ends at 0, so it counts as valid
    assert verhoeff_check("") is True
