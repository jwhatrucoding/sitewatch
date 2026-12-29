from datetime import UTC, datetime
from pathlib import Path

import pytest

import sitewatch
from sitewatch.checker import CheckResult


def make_result(name: str, up: bool) -> CheckResult:
    return CheckResult(
        name=name,
        url=f"https://{name}.example.com",
        checked_at=datetime.now(UTC),
        up=up,
        status_code=200 if up else None,
        error=None if up else "ConnectError: boom",
    )


@pytest.fixture
def sent_mails(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> list[dict[str, str]]:
    """Run main() in an empty temp folder with all outside effects replaced."""
    (tmp_path / "config.yaml").write_text("sites: []\n")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sitewatch, "load_dotenv", lambda: None)

    mails: list[dict[str, str]] = []

    def fake_send_email(subject: str, body: str) -> None:
        mails.append({"subject": subject, "body": body})

    monkeypatch.setattr(sitewatch, "send_email", fake_send_email)
    return mails


def run_main(
    monkeypatch: pytest.MonkeyPatch, results: list[CheckResult], argv: list[str]
) -> None:
    monkeypatch.setattr(sitewatch, "check_all", lambda config: results)
    sitewatch.main(argv)


def test_watchdog_sends_no_mail_when_all_sites_are_up(
    monkeypatch: pytest.MonkeyPatch, sent_mails: list[dict[str, str]]
) -> None:
    run_main(monkeypatch, [make_result("a", up=True)], argv=[])

    assert sent_mails == []


def test_watchdog_sends_mail_with_reason_when_a_site_is_down(
    monkeypatch: pytest.MonkeyPatch, sent_mails: list[dict[str, str]]
) -> None:
    results = [make_result("a", up=True), make_result("b", up=False)]

    run_main(monkeypatch, results, argv=[])

    assert len(sent_mails) == 1
    assert sent_mails[0]["subject"] == "sitewatch: 1 site(s) that are not available"
    assert "ConnectError: boom" in sent_mails[0]["body"]


def test_report_mode_sends_mail_when_all_sites_are_up(
    monkeypatch: pytest.MonkeyPatch, sent_mails: list[dict[str, str]]
) -> None:
    run_main(monkeypatch, [make_result("a", up=True)], argv=["--report"])

    assert len(sent_mails) == 1
    assert sent_mails[0]["subject"] == "sitewatch: all 1 site(s) are available"


def test_report_mode_sends_mail_when_a_site_is_down(
    monkeypatch: pytest.MonkeyPatch, sent_mails: list[dict[str, str]]
) -> None:
    run_main(monkeypatch, [make_result("b", up=False)], argv=["--report"])

    assert len(sent_mails) == 1
    assert sent_mails[0]["subject"] == "sitewatch: 1 site(s) that are not available"


def test_main_exits_with_code_1_and_reports_to_stderr_when_mail_fails(
    monkeypatch: pytest.MonkeyPatch,
    sent_mails: list[dict[str, str]],
    capsys: pytest.CaptureFixture[str],
) -> None:
    def failing_send_email(subject: str, body: str) -> None:
        raise OSError("connection refused")

    monkeypatch.setattr(sitewatch, "send_email", failing_send_email)

    with pytest.raises(SystemExit) as exc_info:
        run_main(monkeypatch, [make_result("b", up=False)], argv=[])

    assert exc_info.value.code == 1
    captured = capsys.readouterr()
    assert "Email could not be sent" in captured.err
    assert "Email could not be sent" not in captured.out


def test_main_prints_results_grouped_by_success_and_failure(
    monkeypatch: pytest.MonkeyPatch,
    sent_mails: list[dict[str, str]],
    capsys: pytest.CaptureFixture[str],
) -> None:
    results = [make_result("a", up=True), make_result("b", up=False)]

    run_main(monkeypatch, results, argv=[])

    out = capsys.readouterr().out
    assert "All sites that have succeeded:" in out
    assert "All sites that have failed:" in out
    assert out.index("0 a True") < out.index("All sites that have failed:")
    assert "ConnectError: boom" in out
