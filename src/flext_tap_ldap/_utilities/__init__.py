# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Tap Ldap. Utilities package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_tap_ldap._utilities.base import FlextTapLdapUtilitiesBase
    from flext_tap_ldap._utilities.extract_support import (
        FlextTapLdapUtilitiesExtractSupport,
    )


__all__: tuple[str, ...] = (
    "FlextTapLdapUtilitiesBase",
    "FlextTapLdapUtilitiesExtractSupport",
)

install_lazy_exports(
    __name__,
    globals(),
    {
        "FlextTapLdapUtilitiesBase": ".base",
        "FlextTapLdapUtilitiesExtractSupport": ".extract_support",
    },
    public_exports=__all__,
    deferred_members=("FlextTapLdapUtilitiesExtractSupport",),
)
