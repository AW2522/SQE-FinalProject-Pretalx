# SPDX-FileCopyrightText: 2026 The Pretalx project contributors
# SPDX-License-Identifier: AGPL-3.0-only WITH LicenseRef-Pretalx-AGPL-3.0-Terms

from unittest import mock

import pytest
from rest_framework.exceptions import APIException

from pretalx.api.views.mixins import ApiVersionException, PretalxViewSetMixin


pytestmark = pytest.mark.unit


def test_api_version_wraps_api_exception():
    view = PretalxViewSetMixin()
    view.request = object()

    with (
        mock.patch(
            "pretalx.api.views.mixins.get_api_version_from_request",
            side_effect=APIException(detail="unsupported API version"),
        ),
        pytest.raises(ApiVersionException) as exc_info,
    ):
        _ = view.api_version

    assert str(exc_info.value.detail) == "unsupported API version"
