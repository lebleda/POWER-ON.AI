"""Tests pour config"""
import pytest
from automation.config import (
    EMAIL_USER,
    SMTP_SERVER,
    SMTP_PORT,
    get_email_config,
)


def test_email_config():
    config = get_email_config()
    assert isinstance(config, dict)
    assert "user" in config
    assert "server" in config
    assert "port" in config


def test_email_user():
    assert isinstance(EMAIL_USER, str)


def test_smtp_port():
    assert isinstance(SMTP_PORT, int)