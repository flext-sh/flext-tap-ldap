"""FLEXT service orchestrator for tap-ldap — declarative Singer tap.

Thin facade over ``meltano.Tap``: declares the tap by building a
``m.Meltano.TapSpec`` from config business rules and delegating record fetching
to ``FlextTapLdapExtractService``. flext-meltano owns every ``singer_sdk`` detail.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from typing import Annotated, override

from flext_meltano import FlextMeltanoTapServiceBase

from flext_tap_ldap import c, m, p, t, u
from flext_tap_ldap.services import FlextTapLdapExtractService


class FlextTapLdapService(FlextMeltanoTapServiceBase):
    """Declarative tap-ldap orchestrator built from config + settings SSOT."""

    tap_name: Annotated[
        t.NonEmptyStr,
        m.Field(description="Canonical Singer tap identifier."),
    ] = c.TapLdap.TAP_NAME

    @override
    def create_tap_instance(
        self,
        settings: p.Settings | None = None,
    ) -> p.Meltano.SingerTapInstance:
        """Build the declarative Singer tap from config streams + a fetcher.

        Args:
            settings: Unused; the tap is built from the config SSOT.

        Returns:
            The resulting ``p.Meltano.SingerTapInstance``.

        """
        _ = settings
        tap: p.Meltano.SingerTapInstance = self.build_declarative_tap(
            u.TapLdap.tap_spec(),
            FlextTapLdapExtractService(),
        )
        return tap


tap_ldap: FlextTapLdapService
"""The process-wide tap_ldap facade singleton; resolved on first read."""


def __getattr__(name: str) -> FlextTapLdapService:
    """Resolve the tap_ldap singleton only when it is read.

    Returns:
        The validated process-wide singleton.

    Raises:
        AttributeError: For any other name.

    """
    if name == "tap_ldap":
        return FlextTapLdapService.fetch_global()
    raise AttributeError(name)


__all__: list[str] = ["FlextTapLdapService", "tap_ldap"]
