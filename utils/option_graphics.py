from __future__ import annotations

from collections.abc import Iterator

from . import (
    GRAPHICS_GI_EXPECTED_TYPES,
    OPTION_GRAPHICS_GROUND_LOD_TARGETS,
    OPTION_GRAPHICS_HIGHEST_OPTIONS,
    OPTION_GRAPHICS_HIGHEST_TARGETS,
    OPTION_GRAPHICS_ITEMS_FIELD,
    OPTION_GRAPHICS_PRESET_EXPECTED_QUALITIES,
    OPTION_GRAPHICS_PRESET_QUALITY_FIELD,
    FieldTargets,
    resolve_target_value,
)
from .enums import EnumLookup, enum_int
from .repack import JsonDict, fields, iter_ref_fields


def gi_quality_entries(
    data: JsonDict,
    root_fields: JsonDict,
    enums: EnumLookup,
) -> list[JsonDict]:
    entries = list(
        iter_ref_fields(
            data=data,
            refs=root_fields["_GIQualitySettings"],
        )
    )
    types = [enum_int(value=entry["_Type"]) for entry in entries]
    expected = [
        resolve_target_value(
            value=key,
            enums=enums,
        )
        for key in GRAPHICS_GI_EXPECTED_TYPES
    ]
    if types != expected:
        raise ValueError(f"_GIQualitySettings: expected types {expected}, got {types}")
    # The last row is OUTDOOR_LIGHT_PROBE, independent of the three quality levels.
    return entries[:-1]


def preset_settings(
    data: JsonDict,
    root_fields: JsonDict,
    enums: EnumLookup,
) -> list[JsonDict]:
    entries = list(
        iter_ref_fields(
            data=data,
            refs=root_fields["_Settings"],
        )
    )
    qualities = [
        enum_int(value=entry[OPTION_GRAPHICS_PRESET_QUALITY_FIELD]) for entry in entries
    ]
    expected = [
        resolve_target_value(
            value=key,
            enums=enums,
        )
        for key in OPTION_GRAPHICS_PRESET_EXPECTED_QUALITIES
    ]
    if qualities != expected:
        raise ValueError(f"_Settings: expected qualities {expected}, got {qualities}")
    return entries


def iter_highest_targets(
    data: JsonDict,
    name: str,
    highest: JsonDict,
) -> Iterator[tuple[str, JsonDict, FieldTargets]]:
    if name in OPTION_GRAPHICS_HIGHEST_TARGETS:
        yield name, highest, OPTION_GRAPHICS_HIGHEST_TARGETS[name]
    if name == "_SandSnowWaterQuality":
        for stage in iter_ref_fields(
            data=data,
            refs=highest["_GroundSwitchLodDistanceArray"],
        ):
            yield f"{name}[{stage['_StageID_Fixed']}]", stage, OPTION_GRAPHICS_GROUND_LOD_TARGETS


def iter_highest_mappings(
    data: JsonDict,
    root_fields: JsonDict,
    enums: EnumLookup,
) -> Iterator[tuple[str, JsonDict, list[JsonDict], set[str]]]:
    for name, highest_option in OPTION_GRAPHICS_HIGHEST_OPTIONS.items():
        setting = fields(
            data=data,
            ref=root_fields[name],
        )
        entries = list(
            iter_ref_fields(
                data=data,
                refs=setting[OPTION_GRAPHICS_ITEMS_FIELD],
            )
        )
        keys = [enum_int(value=entry["_Option"]) for entry in entries]
        highest_key = resolve_target_value(
            value=highest_option,
            enums=enums,
        )
        if None in keys or len(keys) != len(set(keys)) or highest_key not in keys:
            raise ValueError(
                f"{name} has invalid option IDs or is missing {highest_option[1]}"
            )
        highest = entries[keys.index(highest_key)]
        preserved_fields = {"_Option"}
        if name == "_TextureQuality":
            preserved_fields.add("_ValueNoDlc")
        if name == "_SandSnowWaterQuality":
            stage_orders = [
                tuple(
                    enum_int(value=stage["_StageID_Fixed"])
                    for stage in iter_ref_fields(
                        data=data,
                        refs=entry["_GroundSwitchLodDistanceArray"],
                    )
                )
                for entry in entries
            ]
            if not stage_orders[0] or any(
                order != stage_orders[0] for order in stage_orders
            ):
                raise ValueError(
                    f"{name} ground LOD stage IDs do not match across options"
                )
        yield name, highest, entries, preserved_fields
