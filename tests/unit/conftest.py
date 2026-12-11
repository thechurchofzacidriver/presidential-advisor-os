import copy
import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import common as c  # noqa: E402

FIX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures")


@pytest.fixture(scope="session")
def manifest():
    return c.load_manifest()


@pytest.fixture(scope="session")
def settings(manifest):
    return c.settings(manifest)


@pytest.fixture
def fiscal():
    return copy.deepcopy(c.load_yaml(os.path.join(FIX, "fiscal_valid.yaml"))["module_output"])


@pytest.fixture
def legal():
    return copy.deepcopy(c.load_yaml(os.path.join(FIX, "legal_valid.yaml")))
