# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Tap Ldap. Constants package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_tap_ldap._constants.api import FlextTapLdapConstantsApi
    from flext_tap_ldap._constants.base import FlextTapLdapConstantsBase
    from flext_tap_ldap._constants.config import FlextTapLdapConstantsConfig


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextTapLdapConstantsApi": ".api",
    "FlextTapLdapConstantsBase": ".base",
    "FlextTapLdapConstantsConfig": ".config",
}
__all__ = (
    "FlextTapLdapConstantsApi",
    "FlextTapLdapConstantsBase",
    "FlextTapLdapConstantsConfig",
)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
