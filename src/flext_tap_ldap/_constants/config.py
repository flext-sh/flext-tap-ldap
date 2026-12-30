"""LDAP tap constants - configuration constants.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from typing import ClassVar

from flext_ldap import c

from flext_tap_ldap._constants import FlextTapLdapConstantsBase


class FlextTapLdapConstantsConfig(FlextTapLdapConstantsBase):
    """LDAP tap configuration constants."""

    # ClassVar, not Final: this plain mixin is composed into the
    # frozen pydantic config singleton, and pydantic 2.11 deprecates
    # final-annotated attributes with defaults collected as fields —
    # fatal under the fresh-import probe's -W error.
    CONFIG_DIR: ClassVar[str] = "config"

    DEFAULT_SEARCH_TIMEOUT: ClassVar[int] = c.Ldap.TIMEOUT
    TAP_NAME: ClassVar[str] = "tap-ldap"
    STREAM_KIND: ClassVar[str] = "stream"
    STREAM_SCHEMA_KEY: ClassVar[str] = "schema"
    STREAM_PRIMARY_KEYS: ClassVar[str] = "primary_keys"
    STREAM_FILTER: ClassVar[str] = "filter"
    STREAM_ATTRIBUTES: ClassVar[str] = "attributes"


# One declared module owner: the constants facade class. The config-values
# contract nests under it so the class-nesting contract sees a single owner.
__all__: list[str] = ["FlextTapLdapConstantsConfig"]
