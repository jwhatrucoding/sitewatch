from sitewatch import parse_args


def test_parse_args_report_is_off_by_default() -> None:
    args = parse_args([])

    assert args.report is False


def test_parse_args_report_flag_turns_report_on() -> None:
    args = parse_args(["--report"])

    assert args.report is True
