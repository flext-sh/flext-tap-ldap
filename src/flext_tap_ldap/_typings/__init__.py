# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Tap Ldap. Typings package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_tap_ldap._typings.base import FlextTapLdapTypesBase


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {"FlextTapLdapTypesBase": ".base"}
__all__ = ("FlextTapLdapTypesBase",)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
