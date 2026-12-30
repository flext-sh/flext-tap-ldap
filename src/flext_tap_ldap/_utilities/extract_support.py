"""Tap LDAP extract-support helpers — stream rules, tap spec, entry packing.

All the tap's non-trivial logic lives here as a ``_utilities`` mixin composed
into the ``u`` facade; ``services/*`` stay thin orchestrators. Business rules are
read from the business rules under ``config.TapLdap`` (validated by
``u.TapLdap.tap_ldap()``) and packed into flext-meltano transport models.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from collections.abc import Sequence

from flext_ldap import u

from flext_tap_ldap import c, config, m, p, r, settings, t


class FlextTapLdapUtilitiesExtractSupport:
    """Extract helpers consumed by the tap services and CLI facade."""

    @staticmethod
    def tap_ldap() -> p.EntryCatalog:
        """Return the validated catalog of configured LDAP streams."""
        return m.EntryCatalog.from_document(config.TapLdap)

    @staticmethod
    def tap_spec() -> p.Meltano.TapSpec:
        """Build the Singer tap spec: config streams + settings config schema.

        Returns:
            The resulting ``m.Meltano.TapSpec``.

        """
        streams = tuple(
            m.Meltano.StreamSpec(
                name=rule.id,
                json_schema=u.strict_json_mapping_adapter().validate_python(
                    rule.payload(c.TapLdap.STREAM_SCHEMA_KEY),
                ),
                primary_keys=rule.texts(c.TapLdap.STREAM_PRIMARY_KEYS),
            )
            for rule in FlextTapLdapUtilitiesExtractSupport.tap_ldap().entries(
                c.TapLdap.STREAM_KIND
            )
        )
        return m.Meltano.TapSpec(
            tap_name=c.TapLdap.TAP_NAME,
            config_jsonschema=type(settings).model_json_schema(),
            streams=streams,
        )

    @staticmethod
    def stream_search(
        stream_name: str,
        source: t.JsonMapping,
    ) -> p.Result[p.Ldap.SearchOptions]:
        """Resolve a stream's business rules into typed LDAP search options.

        Args:
            stream_name: Singer stream name to resolve.
            source: Tap runtime config mapping providing the base DN.

        Returns:
            The resulting ``p.Result[p.Ldap.SearchOptions]``.

        """
        rule = next(
            (
                item
                for item in FlextTapLdapUtilitiesExtractSupport.tap_ldap().entries(
                    c.TapLdap.STREAM_KIND
                )
                if item.id == stream_name
            ),
            None,
        )
        if rule is None:
            return r[p.Ldap.SearchOptions].fail(f"Unknown stream: {stream_name}")
        return r[p.Ldap.SearchOptions].from_validation(
            {
                "base_dn": source.get("base_dn", (settings).TapLdap.base_dn),
                "filter_str": rule.text(c.TapLdap.STREAM_FILTER),
                "attributes": list(rule.texts(c.TapLdap.STREAM_ATTRIBUTES)),
            },
            m.Ldap.SearchOptions,
        )

    @staticmethod
    def connection(source: t.JsonMapping) -> p.Ldap.ConnectionConfig:
        """Build the LDAP connection config from the tap runtime config.

        Args:
            source: Tap runtime config mapping validated into the
                connection model.

        Returns:
            The resulting ``m.Ldap.ConnectionConfig``.

        """
        return m.Ldap.ConnectionConfig.model_validate(dict(source))

    @staticmethod
    def pack_entries(
        entries: Sequence[p.Ldif.Entry],
    ) -> Sequence[t.JsonMapping]:
        """Pack flext-ldap entries into Singer-native JSON records.

        Args:
            entries: flext-ldap directory entries to convert.

        Returns:
            The resulting ``Sequence[t.JsonMapping]``.

        """
        records: list[t.JsonMapping] = []
        for entry in entries:
            dn_value: t.JsonValue = entry.dn_str
            attributes = entry.attributes_dict
            record: t.JsonDict = {"dn": dn_value}
            for key, value in attributes.items():
                multiple: t.JsonValueList = list(value)
                record[key] = value[0] if len(value) == 1 else multiple
            records.append(record)
        return records


__all__: list[str] = ["FlextTapLdapUtilitiesExtractSupport"]
