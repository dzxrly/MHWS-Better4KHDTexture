from __future__ import annotations

from . import (
    APP_STREAMING_PROTECT_TARGETS,
    APP_STREAMING_PLATFORM_DATA_LIST,
    APP_STREAMING_PLATFORM_FIELD,
    APP_STREAMING_PLATFORM_TARGETS,
    APP_STREAMING_ROOT_CLASS,
    APP_STREAMING_SELECTED_PLATFORMS,
    FOLIAGE_MANAGER_ROOT_CLASS,
    FOLIAGE_MANAGER_TARGETS,
    GRAPHICS_DATA_LIST,
    GRAPHICS_EXPERIMENTAL_RAY_TRACE_FIELD,
    GRAPHICS_MANAGER_ROOT_CLASS,
    GRAPHICS_MANAGER_TARGETS,
    GRAPHICS_MESH_RENDERER_FIELD,
    GRAPHICS_MESH_RENDERER_TARGETS,
    GRAPHICS_MPMR_FIELD,
    GRAPHICS_MPMR_TARGETS,
    GRAPHICS_PC_EXPECTED_USAGES,
    GRAPHICS_PC_EXPERIMENTAL_RAY_TRACE_TARGETS,
    GRAPHICS_PC_EXPERIMENTAL_RAY_TRACE_RANGE_TARGETS,
    GRAPHICS_PC_HIGHEST_USAGE,
    GRAPHICS_PC_PLATFORM,
    GRAPHICS_PC_PRESET_TARGETS,
    GRAPHICS_PC_RAY_TRACING_TARGETS,
    GRAPHICS_PLATFORM_FIELD,
    GRAPHICS_RAY_TRACING_MANAGER_TARGETS,
    GRAPHICS_RAY_TRACING_MANAGER_FIELD,
    GRAPHICS_RAY_TRACING_FIELD,
    GRAPHICS_ROOT_CLASS,
    GRAPHICS_STREAMING_TEXTURE_LIMIT_EXPECTED_THRESHOLDS,
    GRAPHICS_STREAMING_TEXTURE_LIMIT_LIST,
    GRAPHICS_STREAMING_TEXTURE_LIMIT_MATCH_FIELD,
    GRAPHICS_STREAMING_TEXTURE_LIMIT_TARGETS,
    GRAPHICS_STREAMING_TEXTURE_SETTING_EXPECTED_QUALITIES,
    GRAPHICS_STREAMING_TEXTURE_SETTING_LIST,
    GRAPHICS_STREAMING_TEXTURE_SETTING_QUALITY_FIELD,
    GRAPHICS_STREAMING_TEXTURE_SETTING_TARGETS,
    GRAPHICS_STREAMING_MESH_LIMIT_LIST,
    GRAPHICS_STREAMING_MESH_LIMIT_EXPECTED_ENTRY_COUNT,
    GRAPHICS_STREAMING_MESH_LIMIT_TARGETS,
    GRAPHICS_USAGE_FIELD,
    GRASS_CULLING_DATA_LIST,
    GRASS_CULLING_DATA_TARGETS,
    GRASS_CULLING_ROOT_CLASS,
    GRASS_CULLING_ROOT_TARGETS,
    GRASS_CULLING_STAGE_DATA_LIST,
    MOSS_CULLING_ROOT_CLASS,
    MOSS_CULLING_TARGETS,
    OPTION_GRAPHICS_BLOOM_EXPECTED_OPTIONS,
    OPTION_GRAPHICS_BLOOM_TARGETS,
    OPTION_GRAPHICS_ITEMS_FIELD,
    OPTION_GRAPHICS_MESH_EXPECTED_OPTIONS,
    OPTION_GRAPHICS_MESH_OPTION_FIELD,
    OPTION_GRAPHICS_MESH_SETTING_FIELD,
    OPTION_GRAPHICS_MESH_TARGETS,
    OPTION_GRAPHICS_PRESET_EXPECTED_QUALITIES,
    OPTION_GRAPHICS_PRESET_PRESERVED_FIELDS,
    OPTION_GRAPHICS_PRESET_QUALITY_FIELD,
    OPTION_GRAPHICS_PRESET_ROOT_CLASS,
    OPTION_GRAPHICS_PRESET_TARGETS,
    OPTION_GRAPHICS_RAY_TRACING_EXPECTED_OPTIONS,
    OPTION_GRAPHICS_RAY_TRACING_OPTION_FIELD,
    OPTION_GRAPHICS_RAY_TRACING_SETTING_FIELD,
    OPTION_GRAPHICS_RAY_TRACING_TARGETS,
    OPTION_GRAPHICS_ROOT_CLASS,
    OPTION_GRAPHICS_SKY_CLOUD_EXPECTED_OPTIONS,
    OPTION_GRAPHICS_SKY_CLOUD_OPTION_FIELD,
    OPTION_GRAPHICS_SKY_CLOUD_SETTING_FIELD,
    OPTION_GRAPHICS_SKY_CLOUD_TARGETS,
    OPTION_GRAPHICS_TEXTURE_NO_DLC_FALLBACK,
    OPTION_GRAPHICS_TEXTURE_NO_DLC_HIGHEST,
    POST_EFFECT_COMMON_VFOG_TARGETS,
    RAY_TRACING_STAGE_DATA_LIST,
    RAY_TRACING_STAGE_EXPECTED_STAGES,
    RAY_TRACING_STAGE_EXPERIMENTAL_FIELD,
    RAY_TRACING_STAGE_ID_FIELD,
    RAY_TRACING_STAGE_ROOT_CLASS,
    RAY_TRACING_STAGE_TARGETS,
    FieldTargets,
    resolve_target_value,
)
from .enums import EnumLookup, enum_int
from .grass import match_grass_stage_entries
from .option_graphics import (
    gi_quality_entries,
    iter_highest_mappings,
    iter_highest_targets,
    preset_settings,
)
from .post_effect import match_common_volumetric_fog_controls
from .repack import JsonDict, fields, instance, iter_ref_fields, root_instance


def verify_graphics_manager(data: JsonDict, enums: EnumLookup) -> list[str]:
    root = root_instance(data, GRAPHICS_MANAGER_ROOT_CLASS)
    messages: list[str] = []
    _expect_field_targets(
        root["fields"],
        GRAPHICS_MANAGER_TARGETS,
        enums,
        messages,
    )
    return messages


def verify_graphics_preset(data: JsonDict, enums: EnumLookup) -> list[str]:
    root = root_instance(data, GRAPHICS_ROOT_CLASS)
    root_fields = root["fields"]
    messages: list[str] = []

    mesh_renderer = fields(data, root_fields[GRAPHICS_MESH_RENDERER_FIELD])
    _expect_field_targets(
        mesh_renderer,
        GRAPHICS_MESH_RENDERER_TARGETS,
        enums,
        messages,
    )

    mpmr = fields(data, root_fields[GRAPHICS_MPMR_FIELD])
    _expect_field_targets(mpmr, GRAPHICS_MPMR_TARGETS, enums, messages)

    texture_settings = list(
        iter_ref_fields(
            data,
            root_fields[GRAPHICS_STREAMING_TEXTURE_SETTING_LIST],
        )
    )
    if len(texture_settings) != len(
        GRAPHICS_STREAMING_TEXTURE_SETTING_EXPECTED_QUALITIES
    ):
        raise AssertionError(
            f"expected {len(GRAPHICS_STREAMING_TEXTURE_SETTING_EXPECTED_QUALITIES)} "
            f"streaming texture setting entries, got {len(texture_settings)}"
        )
    for index, (texture_setting, expected_quality) in enumerate(
        zip(texture_settings, GRAPHICS_STREAMING_TEXTURE_SETTING_EXPECTED_QUALITIES)
    ):
        actual_quality = texture_setting.get(
            GRAPHICS_STREAMING_TEXTURE_SETTING_QUALITY_FIELD
        )
        resolved_quality = resolve_target_value(expected_quality, enums)
        if enum_int(actual_quality) != enum_int(resolved_quality):
            messages.append(
                f"StreamingTextureSetting[{index}]."
                f"{GRAPHICS_STREAMING_TEXTURE_SETTING_QUALITY_FIELD}: "
                f"expected {resolved_quality!r}, got {actual_quality!r}"
            )
        entry_messages: list[str] = []
        _expect_field_targets(
            texture_setting,
            GRAPHICS_STREAMING_TEXTURE_SETTING_TARGETS,
            enums,
            entry_messages,
        )
        messages.extend(
            f"StreamingTextureSetting[{index}].{message}" for message in entry_messages
        )

    texture_limits = list(
        iter_ref_fields(data, root_fields[GRAPHICS_STREAMING_TEXTURE_LIMIT_LIST])
    )
    if len(texture_limits) != len(GRAPHICS_STREAMING_TEXTURE_LIMIT_EXPECTED_THRESHOLDS):
        raise AssertionError(
            f"expected {len(GRAPHICS_STREAMING_TEXTURE_LIMIT_EXPECTED_THRESHOLDS)} "
            f"streaming texture limit entries, got {len(texture_limits)}"
        )
    for index, (texture_limit, expected_threshold) in enumerate(
        zip(texture_limits, GRAPHICS_STREAMING_TEXTURE_LIMIT_EXPECTED_THRESHOLDS)
    ):
        actual_threshold = texture_limit.get(
            GRAPHICS_STREAMING_TEXTURE_LIMIT_MATCH_FIELD
        )
        if actual_threshold != expected_threshold:
            messages.append(
                f"StreamingTextureLimit[{index}]."
                f"{GRAPHICS_STREAMING_TEXTURE_LIMIT_MATCH_FIELD}: "
                f"expected {expected_threshold}, got {actual_threshold!r}"
            )
        entry_messages: list[str] = []
        _expect_field_targets(
            texture_limit,
            GRAPHICS_STREAMING_TEXTURE_LIMIT_TARGETS,
            enums,
            entry_messages,
        )
        messages.extend(
            f"StreamingTextureLimit[{index}].{message}" for message in entry_messages
        )

    all_mesh_limits = list(
        iter_ref_fields(
            data,
            root_fields[GRAPHICS_STREAMING_MESH_LIMIT_LIST],
        )
    )
    if len(all_mesh_limits) != GRAPHICS_STREAMING_MESH_LIMIT_EXPECTED_ENTRY_COUNT:
        raise AssertionError(
            f"expected {GRAPHICS_STREAMING_MESH_LIMIT_EXPECTED_ENTRY_COUNT} "
            f"streaming mesh limit entries, got {len(all_mesh_limits)}"
        )
    for mesh_limit in all_mesh_limits:
        _expect_field_targets(
            mesh_limit,
            GRAPHICS_STREAMING_MESH_LIMIT_TARGETS,
            enums,
            messages,
        )

    manager = fields(data, root_fields[GRAPHICS_RAY_TRACING_MANAGER_FIELD])
    _expect_field_targets(
        manager, GRAPHICS_RAY_TRACING_MANAGER_TARGETS, enums, messages
    )

    high, *lower = gi_quality_entries(
        data=data,
        root_fields=root_fields,
        enums=enums,
    )
    for entry in lower:
        _expect_same_instance_payload(
            data=data,
            expected=high,
            actual=entry,
            messages=messages,
            context=f"Graphics.GIQualitySettings[{entry['_Type']}]",
            ignored_fields={"_Type"},
        )

    presets = _find_pc_graphics_presets(data, root_fields)
    template = next(
        preset
        for preset in presets
        if enum_int(preset.get(GRAPHICS_USAGE_FIELD)) == GRAPHICS_PC_HIGHEST_USAGE
    )
    for preset in presets:
        _expect_field_targets(preset, GRAPHICS_PC_PRESET_TARGETS, enums, messages)

        ray_tracing = fields(data, preset[GRAPHICS_RAY_TRACING_FIELD])
        _expect_field_targets(
            ray_tracing, GRAPHICS_PC_RAY_TRACING_TARGETS, enums, messages
        )

        experimental = fields(data, preset[GRAPHICS_EXPERIMENTAL_RAY_TRACE_FIELD])
        _expect_field_targets(
            experimental,
            GRAPHICS_PC_EXPERIMENTAL_RAY_TRACE_TARGETS,
            enums,
            messages,
        )
        _expect_field_targets(
            experimental,
            GRAPHICS_PC_EXPERIMENTAL_RAY_TRACE_RANGE_TARGETS,
            enums,
            messages,
        )

        usage = enum_int(preset.get(GRAPHICS_USAGE_FIELD))
        if usage != GRAPHICS_PC_HIGHEST_USAGE:
            _expect_same_instance_payload(
                data,
                template,
                preset,
                messages,
                f"PC[{GRAPHICS_PC_EXPECTED_USAGES[usage]}]",
                ignored_fields={GRAPHICS_PLATFORM_FIELD, GRAPHICS_USAGE_FIELD},
            )

    return messages


def verify_ray_tracing_for_stage(data: JsonDict, enums: EnumLookup) -> list[str]:
    root = root_instance(data, RAY_TRACING_STAGE_ROOT_CLASS)
    root_fields = root["fields"]
    messages: list[str] = []
    entries = list(iter_ref_fields(data, root_fields[RAY_TRACING_STAGE_DATA_LIST]))
    if len(entries) != len(RAY_TRACING_STAGE_EXPECTED_STAGES):
        messages.append(
            f"RayTracingForStage.DataList: expected exactly "
            f"{len(RAY_TRACING_STAGE_EXPECTED_STAGES)} entries, got {len(entries)}"
        )
        return messages

    for index, (entry, expected_stage) in enumerate(
        zip(entries, RAY_TRACING_STAGE_EXPECTED_STAGES)
    ):
        expected = resolve_target_value(expected_stage, enums)
        actual = entry.get(RAY_TRACING_STAGE_ID_FIELD)
        if enum_int(actual) != enum_int(expected):
            messages.append(
                f"RayTracingForStage.DataList[{index}]."
                f"{RAY_TRACING_STAGE_ID_FIELD}: expected {expected!r}, got {actual!r}"
            )
        experimental = fields(data, entry[RAY_TRACING_STAGE_EXPERIMENTAL_FIELD])
        entry_messages: list[str] = []
        _expect_field_targets(
            experimental,
            RAY_TRACING_STAGE_TARGETS,
            enums,
            entry_messages,
        )
        messages.extend(
            f"RayTracingForStage.DataList[{index}].{message}"
            for message in entry_messages
        )
    return messages


def verify_post_effect_common(data: JsonDict, enums: EnumLookup) -> list[str]:
    messages: list[str] = []
    for guid, param in match_common_volumetric_fog_controls(data):
        entry_messages: list[str] = []
        _expect_field_targets(
            param, POST_EFFECT_COMMON_VFOG_TARGETS, enums, entry_messages
        )
        messages.extend(
            f"PostEffectCommon.VolumetricFogControl[{guid}].{message}"
            for message in entry_messages
        )
    return messages


def verify_option_graphics(data: JsonDict, enums: EnumLookup) -> list[str]:
    root = root_instance(data, OPTION_GRAPHICS_ROOT_CLASS)
    root_fields = root["fields"]
    messages: list[str] = []

    mesh_setting = fields(data, root_fields[OPTION_GRAPHICS_MESH_SETTING_FIELD])
    _expect_keyed_target_list(
        data,
        mesh_setting[OPTION_GRAPHICS_ITEMS_FIELD],
        OPTION_GRAPHICS_MESH_OPTION_FIELD,
        OPTION_GRAPHICS_MESH_EXPECTED_OPTIONS,
        OPTION_GRAPHICS_MESH_TARGETS,
        enums,
        messages,
        "OptionGraphics.MeshQuality",
    )

    sky_cloud_setting = fields(
        data,
        root_fields[OPTION_GRAPHICS_SKY_CLOUD_SETTING_FIELD],
    )
    _expect_keyed_target_list(
        data,
        sky_cloud_setting[OPTION_GRAPHICS_ITEMS_FIELD],
        OPTION_GRAPHICS_SKY_CLOUD_OPTION_FIELD,
        OPTION_GRAPHICS_SKY_CLOUD_EXPECTED_OPTIONS,
        OPTION_GRAPHICS_SKY_CLOUD_TARGETS,
        enums,
        messages,
        "OptionGraphics.SkyCloudQuality",
    )

    ray_tracing_setting = fields(
        data,
        root_fields[OPTION_GRAPHICS_RAY_TRACING_SETTING_FIELD],
    )
    _expect_keyed_target_list(
        data=data,
        refs=ray_tracing_setting[OPTION_GRAPHICS_ITEMS_FIELD],
        key_field=OPTION_GRAPHICS_RAY_TRACING_OPTION_FIELD,
        expected_keys=OPTION_GRAPHICS_RAY_TRACING_EXPECTED_OPTIONS,
        targets=OPTION_GRAPHICS_RAY_TRACING_TARGETS,
        enums=enums,
        messages=messages,
        context="OptionGraphics.RayTracing",
    )
    bloom = fields(
        data=data,
        ref=root_fields["_Bloom"],
    )
    _expect_keyed_exact_target_list(
        data=data,
        refs=bloom[OPTION_GRAPHICS_ITEMS_FIELD],
        key_field="_Option",
        expected_keys=OPTION_GRAPHICS_BLOOM_EXPECTED_OPTIONS,
        targets=OPTION_GRAPHICS_BLOOM_TARGETS,
        enums=enums,
        messages=messages,
        context="OptionGraphics.Bloom",
    )
    for name, highest, entries, preserved_fields in iter_highest_mappings(
        data=data,
        root_fields=root_fields,
        enums=enums,
    ):
        for path, target, targets in iter_highest_targets(
            data=data,
            name=name,
            highest=highest,
        ):
            entry_messages: list[str] = []
            _expect_field_targets(
                target=target,
                targets=targets,
                enums=enums,
                messages=entry_messages,
            )
            messages.extend(
                f"OptionGraphics.{path}.{message}" for message in entry_messages
            )
        for entry in entries:
            context = f"OptionGraphics.{name}[{entry['_Option']}]"
            if entry is not highest:
                _expect_same_instance_payload(
                    data=data,
                    expected=highest,
                    actual=entry,
                    messages=messages,
                    context=context,
                    ignored_fields=preserved_fields,
                )
            if name == "_TextureQuality":
                expected_no_dlc = (
                    OPTION_GRAPHICS_TEXTURE_NO_DLC_HIGHEST
                    if entry is highest
                    else OPTION_GRAPHICS_TEXTURE_NO_DLC_FALLBACK
                )
                if entry["_ValueNoDlc"] != expected_no_dlc:
                    messages.append(
                        f"{context}._ValueNoDlc: expected {expected_no_dlc}"
                    )
    return messages


def verify_option_graphics_preset(data: JsonDict, enums: EnumLookup) -> list[str]:
    root = root_instance(data, OPTION_GRAPHICS_PRESET_ROOT_CLASS)
    root_fields = root["fields"]
    messages: list[str] = []
    ultra, *lower = preset_settings(
        data=data,
        root_fields=root_fields,
        enums=enums,
    )
    for entry in lower:
        _expect_same_instance_payload(
            data=data,
            expected=ultra,
            actual=entry,
            messages=messages,
            context=f"OptionGraphicsPreset.Settings[{entry[OPTION_GRAPHICS_PRESET_QUALITY_FIELD]}]",
            ignored_fields=OPTION_GRAPHICS_PRESET_PRESERVED_FIELDS,
        )
    for name, targets in OPTION_GRAPHICS_PRESET_TARGETS.items():
        _expect_keyed_target_list(
            data=data,
            refs=root_fields[name],
            key_field=OPTION_GRAPHICS_PRESET_QUALITY_FIELD,
            expected_keys=OPTION_GRAPHICS_PRESET_EXPECTED_QUALITIES,
            targets=targets,
            enums=enums,
            messages=messages,
            context=f"OptionGraphicsPreset.{name}",
        )
    return messages


def verify_app_streaming(data: JsonDict, enums: EnumLookup) -> list[str]:
    root = root_instance(data, APP_STREAMING_ROOT_CLASS)
    messages: list[str] = []
    found_platforms: set[int] = set()
    for platform_fields in iter_ref_fields(
        data,
        root["fields"][APP_STREAMING_PLATFORM_DATA_LIST],
    ):
        if (
            enum_int(platform_fields.get(APP_STREAMING_PLATFORM_FIELD))
            not in APP_STREAMING_SELECTED_PLATFORMS
        ):
            continue
        platform = enum_int(platform_fields.get(APP_STREAMING_PLATFORM_FIELD))
        found_platforms.add(platform)
        _expect_field_targets(
            platform_fields,
            APP_STREAMING_PLATFORM_TARGETS,
            enums,
            messages,
        )
        for list_name, targets in APP_STREAMING_PROTECT_TARGETS.items():
            entries = list(iter_ref_fields(data, platform_fields[list_name]))
            if len(entries) < len(targets):
                raise AssertionError(
                    f"platform {platform} {list_name} must contain at least "
                    f"{len(targets)} entries"
                )
            for entry, values in zip(entries, targets):
                _expect_field_targets(entry, values, enums, messages)
    missing_platforms = set(APP_STREAMING_SELECTED_PLATFORMS) - found_platforms
    if missing_platforms:
        raise AssertionError(
            f"AppStreaming platforms not found: {sorted(missing_platforms)}"
        )
    return messages


def verify_grass_culling(data: JsonDict, enums: EnumLookup) -> list[str]:
    root = root_instance(data, GRASS_CULLING_ROOT_CLASS)
    root_fields = root["fields"]
    messages: list[str] = []
    _expect_field_targets(
        root_fields,
        GRASS_CULLING_ROOT_TARGETS,
        enums,
        messages,
    )
    _expect_exact_target_list(
        data,
        root_fields[GRASS_CULLING_DATA_LIST],
        GRASS_CULLING_DATA_TARGETS,
        enums,
        messages,
        "GrassCulling.Data",
    )
    stage_entries = list(
        iter_ref_fields(data, root_fields[GRASS_CULLING_STAGE_DATA_LIST])
    )
    try:
        matches = match_grass_stage_entries(stage_entries, enums)
    except ValueError as exc:
        messages.append(str(exc))
        return messages
    for index, stage, culling_mode, entry, targets in matches:
        entry_messages: list[str] = []
        _expect_field_targets(entry, targets, enums, entry_messages)
        messages.extend(
            f"GrassCulling.StageData[{index}:Stage={stage},Mode={culling_mode}]."
            f"{message}"
            for message in entry_messages
        )
    return messages


def verify_moss_culling(data: JsonDict, enums: EnumLookup) -> list[str]:
    root = root_instance(
        data=data,
        class_suffix=MOSS_CULLING_ROOT_CLASS,
    )
    messages: list[str] = []
    _expect_field_targets(
        target=root["fields"],
        targets=MOSS_CULLING_TARGETS,
        enums=enums,
        messages=messages,
    )
    return messages


def verify_foliage_manager(data: JsonDict, enums: EnumLookup) -> list[str]:
    root = root_instance(
        data=data,
        class_suffix=FOLIAGE_MANAGER_ROOT_CLASS,
    )
    messages: list[str] = []
    _expect_field_targets(
        target=root["fields"],
        targets=FOLIAGE_MANAGER_TARGETS,
        enums=enums,
        messages=messages,
    )
    return messages


def _find_pc_graphics_presets(data: JsonDict, root_fields: JsonDict) -> list[JsonDict]:
    entries = [
        entry
        for entry in iter_ref_fields(data, root_fields[GRAPHICS_DATA_LIST])
        if enum_int(entry.get(GRAPHICS_PLATFORM_FIELD)) == GRAPHICS_PC_PLATFORM
    ]
    if not entries:
        raise AssertionError("PC graphics presets not found")
    found_usages = {enum_int(entry.get(GRAPHICS_USAGE_FIELD)) for entry in entries}
    expected_usages = set(GRAPHICS_PC_EXPECTED_USAGES)
    if len(entries) != len(expected_usages) or found_usages != expected_usages:
        raise AssertionError(
            "PC graphics preset usage set mismatch: "
            f"expected {sorted(expected_usages)}, got {sorted(found_usages)} "
            f"across {len(entries)} entries"
        )
    return entries


def _expect_same_instance_payload(
    data: JsonDict,
    expected: JsonDict,
    actual: JsonDict,
    messages: list[str],
    context: str,
    ignored_fields: set[str] | None = None,
    visited_refs: set[tuple[int, int]] | None = None,
) -> None:
    if ignored_fields is None:
        ignored_fields = set()
    if visited_refs is None:
        visited_refs = set()
    expected_names = set(expected) - ignored_fields
    actual_names = set(actual) - ignored_fields
    if expected_names != actual_names:
        messages.append(
            f"{context}: field mismatch versus the source option or preset: "
            f"missing={sorted(expected_names - actual_names)}, "
            f"extra={sorted(actual_names - expected_names)}"
        )
        return

    for name in expected:
        if name in ignored_fields:
            continue
        expected_value = expected[name]
        actual_value = actual[name]
        if _is_instance_ref(expected_value):
            if not _is_instance_ref(actual_value):
                messages.append(f"{context}.{name}: expected compatible instance ref")
                continue
            expected_ref = int(expected_value["ref_instance_id"])
            actual_ref = int(actual_value["ref_instance_id"])
            ref_pair = (expected_ref, actual_ref)
            if ref_pair in visited_refs:
                continue
            visited_refs.add(ref_pair)
            expected_instance = instance(data, expected_value)
            actual_instance = instance(data, actual_value)
            if expected_instance.get("_class") != actual_instance.get("_class"):
                messages.append(
                    f"{context}.{name}: class mismatch versus the source option or preset: "
                    f"{expected_instance.get('_class')!r} != "
                    f"{actual_instance.get('_class')!r}"
                )
                continue
            expected_fields = expected_instance.get("fields")
            actual_fields = actual_instance.get("fields")
            if not isinstance(expected_fields, dict) or not isinstance(
                actual_fields, dict
            ):
                messages.append(f"{context}.{name}: referenced instance has no fields")
                continue
            _expect_same_instance_payload(
                data,
                expected_fields,
                actual_fields,
                messages,
                f"{context}.{name}",
                visited_refs=visited_refs,
            )
        elif isinstance(expected_value, list) and _contains_instance_refs(
            expected_value
        ):
            if not isinstance(actual_value, list) or len(expected_value) != len(
                actual_value
            ):
                messages.append(f"{context}.{name}: reference list shape mismatch")
                continue
            for index, (expected_item, actual_item) in enumerate(
                zip(expected_value, actual_value)
            ):
                if not _is_instance_ref(expected_item) or not _is_instance_ref(
                    actual_item
                ):
                    messages.append(
                        f"{context}.{name}[{index}]: expected compatible instance ref"
                    )
                    continue
                ref_pair = (
                    int(expected_item["ref_instance_id"]),
                    int(actual_item["ref_instance_id"]),
                )
                if ref_pair in visited_refs:
                    continue
                visited_refs.add(ref_pair)
                expected_instance = instance(data, expected_item)
                actual_instance = instance(data, actual_item)
                expected_fields = expected_instance.get("fields")
                actual_fields = actual_instance.get("fields")
                if (
                    expected_instance.get("_class") != actual_instance.get("_class")
                    or not isinstance(expected_fields, dict)
                    or not isinstance(actual_fields, dict)
                ):
                    messages.append(
                        f"{context}.{name}[{index}]: reference structure mismatch"
                    )
                    continue
                _expect_same_instance_payload(
                    data,
                    expected_fields,
                    actual_fields,
                    messages,
                    f"{context}.{name}[{index}]",
                    visited_refs=visited_refs,
                )
        elif actual_value != expected_value:
            messages.append(
                f"{context}.{name}: expected template value "
                f"{expected_value!r}, got {actual_value!r}"
            )


def _is_instance_ref(value: object) -> bool:
    return isinstance(value, dict) and isinstance(value.get("ref_instance_id"), int)


def _contains_instance_refs(values: list[object]) -> bool:
    return any(_is_instance_ref(value) for value in values)


def _expect(target: JsonDict, name: str, expected: object, messages: list[str]) -> None:
    actual = target.get(name)
    # PyREUser3 0.6.0 exposes enum scalars in repack JSON as labels such as
    # "[3] StreamingTextureResolution_1024". Older releases returned the raw
    # integer. Treat both representations as the same value while leaving bool,
    # float, and ordinary string comparisons strict.
    if type(expected) is int and enum_int(actual) == expected:
        return
    if actual != expected:
        messages.append(f"{name}: expected {expected!r}, got {actual!r}")


def _expect_field_targets(
    target: JsonDict,
    targets: FieldTargets,
    enums: EnumLookup,
    messages: list[str],
) -> None:
    for name, value in targets.items():
        _expect(target, name, resolve_target_value(value, enums), messages)


def _expect_exact_target_list(
    data: JsonDict,
    refs: object,
    targets: list[FieldTargets],
    enums: EnumLookup,
    messages: list[str],
    context: str,
) -> None:
    entries = list(iter_ref_fields(data, refs))
    if len(entries) != len(targets):
        messages.append(
            f"{context}: expected exactly {len(targets)} entries, got {len(entries)}"
        )
        return
    for index, (entry, expected) in enumerate(zip(entries, targets)):
        entry_messages: list[str] = []
        _expect_field_targets(entry, expected, enums, entry_messages)
        messages.extend(f"{context}[{index}].{message}" for message in entry_messages)


def _expect_keyed_target_list(
    data: JsonDict,
    refs: object,
    key_field: str,
    expected_keys: tuple[object, ...],
    targets: FieldTargets,
    enums: EnumLookup,
    messages: list[str],
    context: str,
) -> None:
    _expect_keyed_exact_target_list(
        data,
        refs,
        key_field,
        expected_keys,
        tuple(targets for _ in expected_keys),
        enums,
        messages,
        context,
    )


def _expect_keyed_exact_target_list(
    data: JsonDict,
    refs: object,
    key_field: str,
    expected_keys: tuple[object, ...],
    targets: tuple[FieldTargets, ...],
    enums: EnumLookup,
    messages: list[str],
    context: str,
) -> None:
    if len(targets) != len(expected_keys):
        messages.append(
            f"{context}: expected {len(expected_keys)} targets, got {len(targets)}"
        )
        return
    entries = list(iter_ref_fields(data, refs))
    if len(entries) != len(expected_keys):
        messages.append(
            f"{context}: expected exactly {len(expected_keys)} entries, "
            f"got {len(entries)}"
        )
        return
    for index, (entry, expected_key, entry_targets) in enumerate(
        zip(entries, expected_keys, targets)
    ):
        expected = resolve_target_value(expected_key, enums)
        actual = entry.get(key_field)
        if enum_int(actual) != enum_int(expected):
            messages.append(
                f"{context}[{index}].{key_field}: "
                f"expected {expected!r}, got {actual!r}"
            )
        entry_messages: list[str] = []
        _expect_field_targets(entry, entry_targets, enums, entry_messages)
        messages.extend(f"{context}[{index}].{message}" for message in entry_messages)
