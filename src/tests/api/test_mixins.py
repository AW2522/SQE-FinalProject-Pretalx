# SPDX-FileCopyrightText: 2026 The Pretalx project contributors
# SPDX-License-Identifier: AGPL-3.0-only WITH LicenseRef-Pretalx-AGPL-3.0-Terms

import pytest
from rest_framework.exceptions import APIException

from pretalx.api.views import mixins
from pretalx.api.views.mixins import ApiVersionException


pytestmark = pytest.mark.unit


def test_api_version_wraps_api_exception(monkeypatch):
    view = mixins.PretalxViewSetMixin()
    view.request = object()

    def raise_api_exception(_request):
        raise APIException(detail="unsupported API version")

    monkeypatch.setattr(
        mixins, "get_api_version_from_request", raise_api_exception
    )

    with pytest.raises(ApiVersionException) as exc_info:
        _ = view.api_version

    assert str(exc_info.value.detail) == "unsupported API version"
