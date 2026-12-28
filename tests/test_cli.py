import pytest

from sitewatch import parse_args


def test_parse_args_report_is_off_by_default() -> None:
    args = parse_args([])

    assert args.report is False


def test_parse_args_report_flag_turns_report_on() -> None:
    args = parse_args(["--report"])

    assert args.report is True


def test_parse_args_exits_with_code_2_for_unknown_argument() -> None:
    with pytest.raises(SystemExit) as exc_info:
        parse_args(["--unknown"])

    assert exc_info.value.code == 2
