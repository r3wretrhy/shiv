import os

import pytest

from shiv import pip
from shiv.constants import PIP_INSTALL_ERROR, PIP_REQUIRE_VIRTUALENV
from shiv.pip import clean_pip_env


def test_clean_pip_env(monkeypatch):

    before_env_var = "test"
    monkeypatch.setenv(PIP_REQUIRE_VIRTUALENV, before_env_var)

    with clean_pip_env():
        assert PIP_REQUIRE_VIRTUALENV not in os.environ

    assert os.environ.get(PIP_REQUIRE_VIRTUALENV) == before_env_var


def test_install_exits_on_signal_terminated_pip(monkeypatch):
    class FakeProcess:
        stdout = []

        def wait(self):
            return -9

    monkeypatch.setattr(pip.subprocess, "Popen", lambda *a, **kw: FakeProcess())

    with pytest.raises(SystemExit) as exc_info:
        pip.install(["somepkg"])

    assert exc_info.value.code == PIP_INSTALL_ERROR
