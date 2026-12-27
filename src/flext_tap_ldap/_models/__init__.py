# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Tap Ldap. Models package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_tap_ldap._models.base import FlextTapLdapModelsBase
    from flext_tap_ldap._models.config import FlextTapLdapModelsConfig


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextTapLdapModelsBase": ".base",
    "FlextTapLdapModelsConfig": ".config",
}
__all__ = ("FlextTapLdapModelsBase", "FlextTapLdapModelsConfig")

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
