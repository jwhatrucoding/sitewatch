import smtplib
from email.message import EmailMessage
from typing import ClassVar, Self

import pytest

from sitewatch import notify


class FakeSMTP:
    """Stand-in for smtplib.SMTP_SSL that records what happens instead of sending."""

    instances: ClassVar[list["FakeSMTP"]] = []

    def __init__(self, host: str, port: int, timeout: float) -> None:
        self.host = host
        self.port = port
        self.login_args: tuple[str, str] | None = None
        self.sent: list[EmailMessage] = []
        FakeSMTP.instances.append(self)

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *args: object) -> None:
        return None

    def login(self, user: str, password: str) -> None:
        self.login_args = (user, password)

    def send_message(self, message: EmailMessage) -> None:
        self.sent.append(message)


@pytest.fixture
def smtp_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SITEWATCH_SMTP_USER", "sender@example.com")
    monkeypatch.setenv("SITEWATCH_SMTP_PASSWORD", "not-a-real-password")
    monkeypatch.setenv("SITEWATCH_ALERT_RECIPIENT", "alerts@example.com")


def test_send_email_builds_and_sends_message(
    monkeypatch: pytest.MonkeyPatch, smtp_env: None
) -> None:
    FakeSMTP.instances.clear()
    monkeypatch.setattr(smtplib, "SMTP_SSL", FakeSMTP)

    notify.send_email(subject="Subject line", body="Body text")

    smtp = FakeSMTP.instances[0]
    assert (smtp.host, smtp.port) == (notify.SMTP_HOST, notify.SMTP_PORT)
    assert smtp.login_args == ("sender@example.com", "not-a-real-password")
    message = smtp.sent[0]
    assert message["Subject"] == "Subject line"
    assert message["From"] == "sender@example.com"
    assert message["To"] == "alerts@example.com"
    assert message.get_content().strip() == "Body text"


def test_send_email_raises_key_error_without_credentials(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.delenv("SITEWATCH_SMTP_USER", raising=False)

    with pytest.raises(KeyError):
        notify.send_email(subject="Subject", body="Body")
