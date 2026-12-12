"""Behavioral e2e tests for the tap-ldap Singer CLI contract.

Runs the REAL installed console script through the flext-cli SSOT runner
(``u.Cli.capture``) and asserts the observable stdout catalog, exactly as an
orchestrator invokes the tap. All fixed data comes from the shared
``c.Tests`` constants.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from tests import c, m, t, tm, u

if TYPE_CHECKING:
    from pathlib import Path


class TestsFlextTapLdapIntegration:
    """Observable-contract tests for the real tap-ldap Singer CLI."""

    # Singer discovery builds the full catalog against the real tap CLI and
    # therefore uses the config-owned slow-item budget.
    pytestmark = c.Tests.MARK.slow

    @staticmethod
    def _discover_streams(tmp_path: Path) -> tuple[bool, list[t.JsonMapping]]:
        config_path = tmp_path / "config.json"
        write_result = u.Cli.json_write(
            config_path,
            {
                "base_dn": c.Tests.BASE_DN,
                "host": c.Tests.HOST,
                "port": c.Tests.PORT,
            },
        )
        tm.ok(write_result)
        result = u.Cli.run(
            [
                c.Tests.CONSOLE_SCRIPT,
                c.Tests.FLAG_CONFIG,
                str(config_path),
                c.Tests.FLAG_DISCOVER,
            ],
            m.Cli.RunRequest(
                **dict(m.Cli.ProcessOptions(remove_env_keys=("PYTHONPATH",)))
            ),
        ).map(lambda output: output.stdout.strip())
        if not result.success:
            return False, []
        catalog = u.Cli.JSON_MAPPING_ADAPTER.validate_json(result.value.stdout)
        streams = [
            u.Cli.JSON_MAPPING_ADAPTER.validate_python(entry)
            for entry in u.Cli.JSON_LIST_ADAPTER.validate_python(catalog["streams"])
        ]
        return True, streams

    def test_discover_publishes_every_standard_ldap_stream(
        self,
        tmp_path: Path,
    ) -> None:
        """Discovery advertises every standard LDAP stream at exit 0."""
        success, streams = self._discover_streams(tmp_path)
        tm.ok(success)
        stream_ids = [str(entry["tap_stream_id"]) for entry in streams]
        for expected in c.Tests.STANDARD_STREAMS:
            tm.that(stream_ids, has=expected)

    def test_discover_streams_declare_dn_primary_key(self, tmp_path: Path) -> None:
        """Each discovered stream declares the LDAP dn as its key property."""
        success, streams = self._discover_streams(tmp_path)
        tm.ok(success)
        for entry in streams:
            keys = u.Cli.JSON_LIST_ADAPTER.validate_python(entry["key_properties"])
            tm.that(list(keys), eq=list(c.Tests.PRIMARY_KEY))
