"""Behavioral tests for the tap-ldap extract-support helpers.

Expected values are read from the ``u.TapLdap.tap_ldap()`` business-rule
SSOT view, so the tests stay valid for any configured stream set.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from tests import c, tm, u


class TestsFlextTapLdapExtractSupport:
    """Public-contract behavior for ``u.TapLdap`` extract helpers."""

    @staticmethod
    def test_tap_spec_declares_every_configured_stream() -> None:
        """The tap spec mirrors the configured stream rules and tap name."""
        spec = u.TapLdap.tap_spec()
        entries = u.TapLdap.tap_ldap().entries(c.TapLdap.STREAM_KIND)

        tm.that(spec.tap_name, eq=c.TapLdap.TAP_NAME)
        tm.that(
            [stream.name for stream in spec.streams],
            eq=[entry.id for entry in entries],
        )
        tm.that(
            [list(stream.primary_keys) for stream in spec.streams],
            eq=[list(entry.texts(c.TapLdap.STREAM_PRIMARY_KEYS)) for entry in entries],
        )
        tm.that(
            [stream.json_schema for stream in spec.streams],
            eq=[entry.payload(c.TapLdap.STREAM_SCHEMA_KEY) for entry in entries],
        )

    @staticmethod
    def test_stream_search_resolves_configured_rule() -> None:
        """A configured stream resolves into its filter, attributes and base DN."""
        source = {"base_dn": c.Tests.BASE_DN}
        for entry in u.TapLdap.tap_ldap().entries(c.TapLdap.STREAM_KIND):
            options = tm.ok(u.TapLdap.stream_search(entry.id, source))

            tm.that(options.filter_str, eq=entry.text(c.TapLdap.STREAM_FILTER))
            tm.that(
                list(options.attributes or ()),
                eq=list(entry.texts(c.TapLdap.STREAM_ATTRIBUTES)),
            )
            tm.that(options.base_dn, eq=c.Tests.BASE_DN)

    @staticmethod
    def test_stream_search_fails_without_base_dn() -> None:
        """An empty base DN is a failed result, never a raised exception."""
        for entry in u.TapLdap.tap_ldap().entries(c.TapLdap.STREAM_KIND):
            tm.fail(u.TapLdap.stream_search(entry.id, {"base_dn": ""}))

    @staticmethod
    def test_stream_search_rejects_unknown_stream() -> None:
        """An undeclared stream name fails instead of guessing a rule."""
        entries = u.TapLdap.tap_ldap().entries(c.TapLdap.STREAM_KIND)
        unknown = "-".join(entry.id for entry in entries) + "-unknown"

        tm.fail(u.TapLdap.stream_search(unknown, {}))
