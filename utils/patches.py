from __future__ import annotations

from copy import deepcopy
from typing import Any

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
    GRAPHICS_STREAMING_MESH_LIMIT_MATCH_FIELD,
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
from .repack import (
    JsonDict,
    fields,
    instance,
    iter_ref_fields,
    root_instance,
    set_field,
)


def patch_graphics_manager(data: JsonDict, enums: EnumLookup) -> list[str]:
    changes: list[str] = []
    root = root_instance(data, GRAPHICS_MANAGER_ROOT_CLASS)
    root_fields = root.get("fields")
    if not isinstance(root_fields, dict):
        raise ValueError(f"{GRAPHICS_MANAGER_ROOT_CLASS} root has no fields")
    _apply_field_targets(
        root_fields,
        GRAPHICS_MANAGER_TARGETS,
        enums,
        changes,
        "GraphicsManager",
    )
    return changes


def patch_graphics_preset(data: JsonDict, enums: EnumLookup) -> list[str]:
    changes: list[str] = []
    root = root_instance(data, GRAPHICS_ROOT_CLASS)
    root_fields = root.get("fields")
    if not isinstance(root_fields, dict):
        raise ValueError(f"{GRAPHICS_ROOT_CLASS} root has no fields")

    _patch_root_renderer_settings(data, root_fields, enums, changes)
    _patch_streaming_texture_setting(data, root_fields, enums, changes)
    _patch_streaming_texture_limit(data, root_fields, enums, changes)
    _patch_streaming_mesh_limits(data, root_fields, enums, changes)
    _patch_ray_tracing_manager(data, root_fields, enums, changes)
    high, *lower = gi_quality_entries(
        data=data,
        root_fields=root_fields,
        enums=enums,
    )
    for entry in lower:
        _copy_instance_payload(
            data=data,
            source=high,
            target=entry,
            changes=changes,
            context=f"Graphics.GIQualitySettings[{entry['_Type']}]",
            preserved_fields={"_Type"},
        )
    _patch_pc_graphics_presets(data, root_fields, enums, changes)
    return changes


def patch_ray_tracing_for_stage(data: JsonDict, enums: EnumLookup) -> list[str]:
    changes: list[str] = []
    root = root_instance(data, RAY_TRACING_STAGE_ROOT_CLASS)
    root_fields = root.get("fields")
    if not isinstance(root_fields, dict):
        raise ValueError(f"{RAY_TRACING_STAGE_ROOT_CLASS} root has no fields")

    entries = list(iter_ref_fields(data, root_fields.get(RAY_TRACING_STAGE_DATA_LIST)))
    if len(entries) != len(RAY_TRACING_STAGE_EXPECTED_STAGES):
        raise ValueError(
            f"RayTracingForStage.DataList must contain exactly "
            f"{len(RAY_TRACING_STAGE_EXPECTED_STAGES)} entries, got {len(entries)}"
        )

    for index, (entry, expected_stage) in enumerate(
        zip(entries, RAY_TRACING_STAGE_EXPECTED_STAGES)
    ):
        expected = resolve_target_value(expected_stage, enums)
        actual = entry.get(RAY_TRACING_STAGE_ID_FIELD)
        if enum_int(actual) != enum_int(expected):
            raise ValueError(
                f"RayTracingForStage.DataList[{index}]."
                f"{RAY_TRACING_STAGE_ID_FIELD}: expected {expected!r}, got {actual!r}"
            )
        # _Stage is an identity key. Validate it, but never rewrite it.
        experimental = fields(data, entry.get(RAY_TRACING_STAGE_EXPERIMENTAL_FIELD))
        _apply_field_targets(
            experimental,
            RAY_TRACING_STAGE_TARGETS,
            enums,
            changes,
            f"RayTracingForStage[{index}:Stage={enum_int(actual)}]",
        )
    return changes


def patch_post_effect_common(data: JsonDict, enums: EnumLookup) -> list[str]:
    changes: list[str] = []
    for guid, param in match_common_volumetric_fog_controls(data):
        _apply_field_targets(
            param,
            POST_EFFECT_COMMON_VFOG_TARGETS,
            enums,
            changes,
            f"PostEffectCommon.VolumetricFogControl[{guid}]",
        )
    return changes


def patch_option_graphics(data: JsonDict, enums: EnumLookup) -> list[str]:
    changes: list[str] = []
    root = root_instance(data, OPTION_GRAPHICS_ROOT_CLASS)
    root_fields = root.get("fields")
    if not isinstance(root_fields, dict):
        raise ValueError(f"{OPTION_GRAPHICS_ROOT_CLASS} root has no fields")

    mesh_setting = fields(data, root_fields.get(OPTION_GRAPHICS_MESH_SETTING_FIELD))
    _patch_keyed_target_list(
        data,
        mesh_setting.get(OPTION_GRAPHICS_ITEMS_FIELD),
        OPTION_GRAPHICS_MESH_OPTION_FIELD,
        OPTION_GRAPHICS_MESH_EXPECTED_OPTIONS,
        OPTION_GRAPHICS_MESH_TARGETS,
        enums,
        changes,
        "OptionGraphics.MeshQuality",
    )

    sky_cloud_setting = fields(
        data,
        root_fields.get(OPTION_GRAPHICS_SKY_CLOUD_SETTING_FIELD),
    )
    _patch_keyed_target_list(
        data,
        sky_cloud_setting.get(OPTION_GRAPHICS_ITEMS_FIELD),
        OPTION_GRAPHICS_SKY_CLOUD_OPTION_FIELD,
        OPTION_GRAPHICS_SKY_CLOUD_EXPECTED_OPTIONS,
        OPTION_GRAPHICS_SKY_CLOUD_TARGETS,
        enums,
        changes,
        "OptionGraphics.SkyCloudQuality",
    )

    ray_tracing_setting = fields(
        data,
        root_fields.get(OPTION_GRAPHICS_RAY_TRACING_SETTING_FIELD),
    )
    _patch_keyed_target_list(
        data=data,
        refs=ray_tracing_setting[OPTION_GRAPHICS_ITEMS_FIELD],
        key_field=OPTION_GRAPHICS_RAY_TRACING_OPTION_FIELD,
        expected_keys=OPTION_GRAPHICS_RAY_TRACING_EXPECTED_OPTIONS,
        targets=OPTION_GRAPHICS_RAY_TRACING_TARGETS,
        enums=enums,
        changes=changes,
        context="OptionGraphics.RayTracing",
    )
    bloom = fields(
        data=data,
        ref=root_fields["_Bloom"],
    )
    _patch_keyed_exact_target_list(
        data=data,
        refs=bloom[OPTION_GRAPHICS_ITEMS_FIELD],
        key_field="_Option",
        expected_keys=OPTION_GRAPHICS_BLOOM_EXPECTED_OPTIONS,
        targets=OPTION_GRAPHICS_BLOOM_TARGETS,
        enums=enums,
        changes=changes,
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
            _apply_field_targets(
                target=target,
                targets=targets,
                enums=enums,
                changes=changes,
                context=f"OptionGraphics.{path}",
            )
        for entry in entries:
            if entry is highest:
                continue
            context = f"OptionGraphics.{name}[{entry['_Option']}]"
            _copy_instance_payload(
                data=data,
                source=highest,
                target=entry,
                changes=changes,
                context=context,
                preserved_fields=preserved_fields,
            )
            if name == "_TextureQuality":
                set_field(
                    target=entry,
                    name="_ValueNoDlc",
                    value=OPTION_GRAPHICS_TEXTURE_NO_DLC_FALLBACK,
                    changes=changes,
                    context=context,
                )
    return changes


def patch_option_graphics_preset(data: JsonDict, enums: EnumLookup) -> list[str]:
    changes: list[str] = []
    root = root_instance(data, OPTION_GRAPHICS_PRESET_ROOT_CLASS)
    root_fields = root.get("fields")
    if not isinstance(root_fields, dict):
        raise ValueError(f"{OPTION_GRAPHICS_PRESET_ROOT_CLASS} root has no fields")

    ultra, *lower = preset_settings(
        data=data,
        root_fields=root_fields,
        enums=enums,
    )
    for entry in lower:
        _copy_instance_payload(
            data=data,
            source=ultra,
            target=entry,
            changes=changes,
            context=f"OptionGraphicsPreset.Settings[{entry[OPTION_GRAPHICS_PRESET_QUALITY_FIELD]}]",
            preserved_fields=OPTION_GRAPHICS_PRESET_PRESERVED_FIELDS,
        )
    for name, targets in OPTION_GRAPHICS_PRESET_TARGETS.items():
        _patch_keyed_target_list(
            data=data,
            refs=root_fields[name],
            key_field=OPTION_GRAPHICS_PRESET_QUALITY_FIELD,
            expected_keys=OPTION_GRAPHICS_PRESET_EXPECTED_QUALITIES,
            targets=targets,
            enums=enums,
            changes=changes,
            context=f"OptionGraphicsPreset.{name}",
        )
    return changes


def patch_app_streaming(data: JsonDict, enums: EnumLookup) -> list[str]:
    changes: list[str] = []
    root = root_instance(data, APP_STREAMING_ROOT_CLASS)
    root_fields = root.get("fields")
    if not isinstance(root_fields, dict):
        raise ValueError(f"{APP_STREAMING_ROOT_CLASS} root has no fields")

    platform_refs = root_fields.get(APP_STREAMING_PLATFORM_DATA_LIST)
    found_platforms: set[int] = set()
    for platform_fields in iter_ref_fields(data, platform_refs):
        platform = enum_int(platform_fields.get(APP_STREAMING_PLATFORM_FIELD))
        if platform not in APP_STREAMING_SELECTED_PLATFORMS:
            continue
        found_platforms.add(platform)
        platform_name = APP_STREAMING_SELECTED_PLATFORMS[platform]
        _apply_field_targets(
            platform_fields,
            APP_STREAMING_PLATFORM_TARGETS,
            enums,
            changes,
            platform_name,
        )
        for list_name, targets in APP_STREAMING_PROTECT_TARGETS.items():
            _patch_protect_list(
                data,
                platform_fields.get(list_name),
                targets,
                enums,
                changes,
                f"{platform_name}.{list_name}",
            )
    missing_platforms = set(APP_STREAMING_SELECTED_PLATFORMS) - found_platforms
    if missing_platforms:
        raise ValueError(
            f"AppStreaming platforms not found: {sorted(missing_platforms)}"
        )
    return changes


def patch_grass_culling(data: JsonDict, enums: EnumLookup) -> list[str]:
    changes: list[str] = []
    root = root_instance(data, GRASS_CULLING_ROOT_CLASS)
    root_fields = root.get("fields")
    if not isinstance(root_fields, dict):
        raise ValueError(f"{GRASS_CULLING_ROOT_CLASS} root has no fields")
    stage_entries = list(
        iter_ref_fields(data, root_fields.get(GRASS_CULLING_STAGE_DATA_LIST))
    )
    stage_matches = match_grass_stage_entries(stage_entries, enums)

    _apply_field_targets(
        root_fields,
        GRASS_CULLING_ROOT_TARGETS,
        enums,
        changes,
        "GrassCulling",
    )
    _patch_exact_target_list(
        data,
        root_fields.get(GRASS_CULLING_DATA_LIST),
        GRASS_CULLING_DATA_TARGETS,
        enums,
        changes,
        "GrassCulling.Data",
    )
    for index, stage, culling_mode, entry, targets in stage_matches:
        _apply_field_targets(
            entry,
            targets,
            enums,
            changes,
            f"GrassCulling.StageData[{index}:Stage={stage},Mode={culling_mode}]",
        )
    return changes


def patch_moss_culling(data: JsonDict, enums: EnumLookup) -> list[str]:
    changes: list[str] = []
    root = root_instance(
        data=data,
        class_suffix=MOSS_CULLING_ROOT_CLASS,
    )
    _apply_field_targets(
        target=root["fields"],
        targets=MOSS_CULLING_TARGETS,
        enums=enums,
        changes=changes,
        context="MossCulling",
    )
    return changes


def patch_foliage_manager(data: JsonDict, enums: EnumLookup) -> list[str]:
    changes: list[str] = []
    root = root_instance(
        data=data,
        class_suffix=FOLIAGE_MANAGER_ROOT_CLASS,
    )
    _apply_field_targets(
        target=root["fields"],
        targets=FOLIAGE_MANAGER_TARGETS,
        enums=enums,
        changes=changes,
        context="FoliageManager",
    )
    return changes


def _patch_root_renderer_settings(
    data: JsonDict,
    root_fields: JsonDict,
    enums: EnumLookup,
    changes: list[str],
) -> None:
    mesh_renderer = fields(data, root_fields.get(GRAPHICS_MESH_RENDERER_FIELD))
    _apply_field_targets(
        mesh_renderer,
        GRAPHICS_MESH_RENDERER_TARGETS,
        enums,
        changes,
        "Graphics.MeshRendererSetting",
    )

    mpmr = fields(data, root_fields.get(GRAPHICS_MPMR_FIELD))
    _apply_field_targets(
        mpmr,
        GRAPHICS_MPMR_TARGETS,
        enums,
        changes,
        "Graphics.MPMR",
    )


def _patch_streaming_texture_setting(
    data: JsonDict,
    root_fields: JsonDict,
    enums: EnumLookup,
    changes: list[str],
) -> None:
    refs = root_fields.get(GRAPHICS_STREAMING_TEXTURE_SETTING_LIST)
    entries = list(iter_ref_fields(data, refs))
    if len(entries) != len(GRAPHICS_STREAMING_TEXTURE_SETTING_EXPECTED_QUALITIES):
        raise ValueError(
            f"expected {len(GRAPHICS_STREAMING_TEXTURE_SETTING_EXPECTED_QUALITIES)} "
            f"streaming texture setting entries, got {len(entries)}"
        )

    for index, (entry, expected_quality) in enumerate(
        zip(entries, GRAPHICS_STREAMING_TEXTURE_SETTING_EXPECTED_QUALITIES)
    ):
        expected = resolve_target_value(expected_quality, enums)
        actual = entry.get(GRAPHICS_STREAMING_TEXTURE_SETTING_QUALITY_FIELD)
        if enum_int(actual) != enum_int(expected):
            raise ValueError(
                f"streaming texture setting entry {index} has unexpected quality: "
                f"expected {expected!r}, got {actual!r}"
            )
        _apply_field_targets(
            entry,
            GRAPHICS_STREAMING_TEXTURE_SETTING_TARGETS,
            enums,
            changes,
            f"Graphics.StreamingTextureSetting[{index}:Quality={enum_int(actual)}]",
        )


def _patch_streaming_texture_limit(
    data: JsonDict,
    root_fields: JsonDict,
    enums: EnumLookup,
    changes: list[str],
) -> None:
    refs = root_fields.get(GRAPHICS_STREAMING_TEXTURE_LIMIT_LIST)
    entries = list(iter_ref_fields(data, refs))
    if len(entries) != len(GRAPHICS_STREAMING_TEXTURE_LIMIT_EXPECTED_THRESHOLDS):
        raise ValueError(
            f"expected {len(GRAPHICS_STREAMING_TEXTURE_LIMIT_EXPECTED_THRESHOLDS)} "
            f"streaming texture limit entries, got {len(entries)}"
        )
    for index, (entry, expected_threshold) in enumerate(
        zip(entries, GRAPHICS_STREAMING_TEXTURE_LIMIT_EXPECTED_THRESHOLDS)
    ):
        actual_threshold = entry.get(GRAPHICS_STREAMING_TEXTURE_LIMIT_MATCH_FIELD)
        if actual_threshold != expected_threshold:
            raise ValueError(
                f"streaming texture limit entry {index} has unexpected threshold: "
                f"expected {expected_threshold}, got {actual_threshold!r}"
            )
        _apply_field_targets(
            entry,
            GRAPHICS_STREAMING_TEXTURE_LIMIT_TARGETS,
            enums,
            changes,
            f"Graphics.StreamingTextureLimit[{index}:VRAM={actual_threshold}MB]",
        )


def _patch_streaming_mesh_limits(
    data: JsonDict,
    root_fields: JsonDict,
    enums: EnumLookup,
    changes: list[str],
) -> None:
    refs = root_fields.get(GRAPHICS_STREAMING_MESH_LIMIT_LIST)
    all_entries = list(iter_ref_fields(data, refs))
    if len(all_entries) != GRAPHICS_STREAMING_MESH_LIMIT_EXPECTED_ENTRY_COUNT:
        raise ValueError(
            f"expected {GRAPHICS_STREAMING_MESH_LIMIT_EXPECTED_ENTRY_COUNT} "
            f"streaming mesh limit entries, got {len(all_entries)}"
        )
    for index, entry in enumerate(all_entries):
        quality = enum_int(entry.get(GRAPHICS_STREAMING_MESH_LIMIT_MATCH_FIELD))
        _apply_field_targets(
            entry,
            GRAPHICS_STREAMING_MESH_LIMIT_TARGETS,
            enums,
            changes,
            f"Graphics.StreamingMeshLimit[{index}:Quality={quality}]",
        )


def _patch_ray_tracing_manager(
    data: JsonDict,
    root_fields: JsonDict,
    enums: EnumLookup,
    changes: list[str],
) -> None:
    manager = fields(data, root_fields.get(GRAPHICS_RAY_TRACING_MANAGER_FIELD))
    _apply_field_targets(
        manager,
        GRAPHICS_RAY_TRACING_MANAGER_TARGETS,
        enums,
        changes,
        "Graphics.RayTracingManagerSetting",
    )


def _patch_pc_graphics_presets(
    data: JsonDict,
    root_fields: JsonDict,
    enums: EnumLookup,
    changes: list[str],
) -> None:
    data_list = root_fields.get(GRAPHICS_DATA_LIST)
    targets = [
        entry
        for entry in iter_ref_fields(data, data_list)
        if enum_int(entry.get(GRAPHICS_PLATFORM_FIELD)) == GRAPHICS_PC_PLATFORM
    ]
    if not targets:
        raise ValueError(
            f"PC graphics presets (_Platform={GRAPHICS_PC_PLATFORM}) not found"
        )
    found_usages = {enum_int(target.get(GRAPHICS_USAGE_FIELD)) for target in targets}
    expected_usages = set(GRAPHICS_PC_EXPECTED_USAGES)
    if len(targets) != len(expected_usages) or found_usages != expected_usages:
        raise ValueError(
            "PC graphics preset usage set mismatch: "
            f"expected {sorted(expected_usages)}, got {sorted(found_usages)} "
            f"across {len(targets)} entries"
        )

    template = next(
        target
        for target in targets
        if enum_int(target.get(GRAPHICS_USAGE_FIELD)) == GRAPHICS_PC_HIGHEST_USAGE
    )
    template_context = "Graphics.PC[Usage=PC_Highest(103)]"
    _apply_field_targets(
        template,
        GRAPHICS_PC_PRESET_TARGETS,
        enums,
        changes,
        template_context,
    )

    ray_tracing = fields(data, template.get(GRAPHICS_RAY_TRACING_FIELD))
    _apply_field_targets(
        ray_tracing,
        GRAPHICS_PC_RAY_TRACING_TARGETS,
        enums,
        changes,
        f"{template_context}.RayTracing",
    )

    experimental = fields(data, template.get(GRAPHICS_EXPERIMENTAL_RAY_TRACE_FIELD))
    _apply_field_targets(
        experimental,
        GRAPHICS_PC_EXPERIMENTAL_RAY_TRACE_TARGETS,
        enums,
        changes,
        f"{template_context}.ExperimentalRayTrace",
    )
    _apply_field_targets(
        experimental,
        GRAPHICS_PC_EXPERIMENTAL_RAY_TRACE_RANGE_TARGETS,
        enums,
        changes,
        f"{template_context}.ExperimentalRayTrace",
    )

    for index, target in enumerate(targets):
        usage = enum_int(target.get(GRAPHICS_USAGE_FIELD))
        if usage == GRAPHICS_PC_HIGHEST_USAGE:
            continue
        usage_name = GRAPHICS_PC_EXPECTED_USAGES[usage]
        _copy_instance_payload(
            data,
            template,
            target,
            changes,
            f"Graphics.PC[{index}:Usage={usage_name}({usage})]",
            preserved_fields={GRAPHICS_PLATFORM_FIELD, GRAPHICS_USAGE_FIELD},
        )


def _copy_instance_payload(
    data: JsonDict,
    source: JsonDict,
    target: JsonDict,
    changes: list[str],
    context: str,
    preserved_fields: set[str] | None = None,
    visited_refs: set[tuple[int, int]] | None = None,
) -> None:
    if preserved_fields is None:
        preserved_fields = set()
    if visited_refs is None:
        visited_refs = set()
    source_names = set(source) - preserved_fields
    target_names = set(target) - preserved_fields
    if source_names != target_names:
        raise ValueError(
            f"{context} fields do not match the source option or preset: "
            f"missing={sorted(source_names - target_names)}, "
            f"extra={sorted(target_names - source_names)}"
        )

    for name in source:
        if name in preserved_fields:
            continue
        source_value = source[name]
        target_value = target[name]
        if _is_instance_ref(source_value):
            if not _is_instance_ref(target_value):
                raise ValueError(f"{context}.{name} is not a compatible instance ref")
            source_ref = int(source_value["ref_instance_id"])
            target_ref = int(target_value["ref_instance_id"])
            ref_pair = (source_ref, target_ref)
            if ref_pair in visited_refs:
                continue
            visited_refs.add(ref_pair)
            source_instance = instance(data, source_value)
            target_instance = instance(data, target_value)
            if source_instance.get("_class") != target_instance.get("_class"):
                raise ValueError(
                    f"{context}.{name} class mismatch: "
                    f"{source_instance.get('_class')!r} != {target_instance.get('_class')!r}"
                )
            source_fields = source_instance.get("fields")
            target_fields = target_instance.get("fields")
            if not isinstance(source_fields, dict) or not isinstance(
                target_fields, dict
            ):
                raise ValueError(f"{context}.{name} referenced instance has no fields")
            _copy_instance_payload(
                data,
                source_fields,
                target_fields,
                changes,
                f"{context}.{name}",
                visited_refs=visited_refs,
            )
        elif isinstance(source_value, list) and _contains_instance_refs(source_value):
            if not isinstance(target_value, list) or len(source_value) != len(
                target_value
            ):
                raise ValueError(f"{context}.{name} reference list shape mismatch")
            for item_index, (source_item, target_item) in enumerate(
                zip(source_value, target_value)
            ):
                if not _is_instance_ref(source_item) or not _is_instance_ref(
                    target_item
                ):
                    raise ValueError(
                        f"{context}.{name}[{item_index}] is not a compatible instance ref"
                    )
                ref_pair = (
                    int(source_item["ref_instance_id"]),
                    int(target_item["ref_instance_id"]),
                )
                if ref_pair in visited_refs:
                    continue
                visited_refs.add(ref_pair)
                source_instance = instance(data, source_item)
                target_instance = instance(data, target_item)
                source_fields = source_instance.get("fields")
                target_fields = target_instance.get("fields")
                if (
                    source_instance.get("_class") != target_instance.get("_class")
                    or not isinstance(source_fields, dict)
                    or not isinstance(target_fields, dict)
                ):
                    raise ValueError(
                        f"{context}.{name}[{item_index}] reference structure mismatch"
                    )
                _copy_instance_payload(
                    data,
                    source_fields,
                    target_fields,
                    changes,
                    f"{context}.{name}[{item_index}]",
                    visited_refs=visited_refs,
                )
        else:
            if _is_instance_ref(target_value) or (
                isinstance(target_value, list) and _contains_instance_refs(target_value)
            ):
                raise ValueError(f"{context}.{name} reference structure mismatch")
            set_field(target, name, deepcopy(source_value), changes, context)


def _is_instance_ref(value: object) -> bool:
    return isinstance(value, dict) and isinstance(value.get("ref_instance_id"), int)


def _contains_instance_refs(values: list[object]) -> bool:
    return any(_is_instance_ref(value) for value in values)


def _patch_protect_list(
    data: JsonDict,
    refs: Any,
    targets: list[FieldTargets],
    enums: EnumLookup,
    changes: list[str],
    context: str,
) -> None:
    entries = list(iter_ref_fields(data, refs))
    if len(entries) < len(targets):
        raise ValueError(f"{context} must contain at least {len(targets)} entries")
    for index, expected in enumerate(targets):
        entry = entries[index]
        _apply_field_targets(
            entry,
            expected,
            enums,
            changes,
            f"{context}[{index}]",
        )


def _patch_exact_target_list(
    data: JsonDict,
    refs: Any,
    targets: list[FieldTargets],
    enums: EnumLookup,
    changes: list[str],
    context: str,
) -> None:
    entries = list(iter_ref_fields(data, refs))
    if len(entries) != len(targets):
        raise ValueError(
            f"{context} must contain exactly {len(targets)} entries, got {len(entries)}"
        )
    for index, (entry, expected) in enumerate(zip(entries, targets)):
        _apply_field_targets(
            entry,
            expected,
            enums,
            changes,
            f"{context}[{index}]",
        )


def _patch_keyed_target_list(
    data: JsonDict,
    refs: Any,
    key_field: str,
    expected_keys: tuple[object, ...],
    targets: FieldTargets,
    enums: EnumLookup,
    changes: list[str],
    context: str,
) -> None:
    _patch_keyed_exact_target_list(
        data,
        refs,
        key_field,
        expected_keys,
        tuple(targets for _ in expected_keys),
        enums,
        changes,
        context,
    )


def _patch_keyed_exact_target_list(
    data: JsonDict,
    refs: Any,
    key_field: str,
    expected_keys: tuple[object, ...],
    targets: tuple[FieldTargets, ...],
    enums: EnumLookup,
    changes: list[str],
    context: str,
) -> None:
    if len(targets) != len(expected_keys):
        raise ValueError(
            f"{context} defines {len(expected_keys)} keys but {len(targets)} targets"
        )
    entries = list(iter_ref_fields(data, refs))
    if len(entries) != len(expected_keys):
        raise ValueError(
            f"{context} must contain exactly {len(expected_keys)} entries, "
            f"got {len(entries)}"
        )
    for index, (entry, expected_key, entry_targets) in enumerate(
        zip(entries, expected_keys, targets)
    ):
        expected = resolve_target_value(expected_key, enums)
        actual = entry.get(key_field)
        if enum_int(actual) != enum_int(expected):
            raise ValueError(
                f"{context}[{index}].{key_field}: "
                f"expected {expected!r}, got {actual!r}"
            )
        # The key controls the menu identity/text. Validate it, but never rewrite it.
        _apply_field_targets(
            entry,
            entry_targets,
            enums,
            changes,
            f"{context}[{index}:Key={enum_int(actual)}]",
        )


def _apply_field_targets(
    target: JsonDict,
    targets: FieldTargets,
    enums: EnumLookup,
    changes: list[str],
    context: str,
) -> None:
    for field_name, value in targets.items():
        set_field(
            target, field_name, resolve_target_value(value, enums), changes, context
        )
