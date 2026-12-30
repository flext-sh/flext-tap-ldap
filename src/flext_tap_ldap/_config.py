"""FlextTapLdapConfig — frozen config singleton for flext-tap-ldap (ADR-005 §7).

The packaged ``config/tap-ldap.yaml`` owns stream IDs, schemas, keys and
search options. ``u.TapLdap.tap_ldap()`` validates the JSON document through
the Core Entry catalog (ADR-043). Deployment options stay in settings.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from typing import Annotated

from flext_core import t
from flext_meltano import FlextMeltanoConfig, m


class FlextTapLdapConfig(FlextMeltanoConfig):
    """TapLdap config auto-loaded from the packaged ``config/*.yaml``.

    ``FlextMeltanoConfig`` already carries ``FlextSettings`` first (ENFORCE-042),
    so the class stays a frozen, YAML-validated config singleton. The YAML
    ``TapLdap:`` slice is exposed as JSON; the typed validated
    view lives behind ``u.TapLdap.tap_ldap()``.
    """

    TapLdap: Annotated[
        t.JsonMapping,
        m.Field(
            description="Packaged Entry catalog document for TapLdap.",
        ),
    ] = m.Field(default_factory=dict)


config: FlextTapLdapConfig
"""The process-wide frozen config singleton; resolved on first read."""


def __getattr__(name: str) -> FlextTapLdapConfig:
    """Resolve the config singleton only when it is read.

    Returns:
        The validated process-wide singleton.

    Raises:
        AttributeError: For any other name.

    """
    if name == "config":
        return FlextTapLdapConfig.fetch_global()
    raise AttributeError(name)


__all__: list[str] = ["FlextTapLdapConfig", "config"]
