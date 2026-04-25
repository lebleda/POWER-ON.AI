"""Tests pour agent-commercial"""
import pytest
from automation.agent_commercial import (
    get_prospects_non_contacts,
    get_prospects_by_email,
    update_statut_prospect,
)


def test_get_prospects_non_contacts():
    result = get_prospects_non_contacts()
    assert isinstance(result, list)


def test_get_prospects_by_email():
    result = get_prospects_by_email()
    assert isinstance(result, dict)