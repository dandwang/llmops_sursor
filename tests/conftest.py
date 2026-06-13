"""测试配置。"""

import pytest

from app.config.settings import settings


@pytest.fixture
def app_settings():
    return settings
