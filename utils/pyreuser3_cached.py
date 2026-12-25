from __future__ import annotations

from pathlib import Path
from typing import Any

from pyreuser3 import RSZ_MAGIC, USR_MAGIC, REUser3Converter, User3Exporter

from .enums import EnumLookup


class CachedREUser3Converter:
    """Reuse PyREUser3 exporter metadata and schema across all user3 operations."""

    def __init__(
        self,
        schema_path: Path,
        il2cpp_dump_path: Path,
        tree_depth: int | str = "auto",
        user_magic: int = USR_MAGIC,
        rsz_magic: int = RSZ_MAGIC,
    ) -> None:
        converter = REUser3Converter(
            schema_path=schema_path,
            il2cpp_dump_path=il2cpp_dump_path,
            tree_depth=tree_depth,
            user_magic=user_magic,
            rsz_magic=rsz_magic,
        )

        def new_exporter(json_format: str) -> User3Exporter:
            exporter = converter._new_exporter(
                user3_root=Path.cwd(),
                output_root=Path.cwd(),
                exclude_regexes=[],
                json_format=json_format,
            )
            converter._prepare_exporter_metadata(exporter=exporter)
            return exporter

        # The parser uses the format to select validation and preserve null strings.
        self.exporter = new_exporter(json_format="readable")
        self.repack_exporter = new_exporter(json_format="repack")
        metadata = converter._get_cached_il2cpp_metadata()
        self.enums = EnumLookup(data=metadata[0])
        self.packer = converter._new_packer(output_root=Path.cwd())

    def readable(self, user3_path: Path, round_floats: bool = True) -> Any:
        tree = self.exporter._parse_user3(Path(user3_path))
        tree = self.exporter._postprocess_enum_nodes(tree)
        tree = self.exporter._finalize_export_tree(tree)
        if round_floats:
            return self.exporter._round_export_floats(tree)
        return tree

    def repack(self, user3_path: Path) -> Any:
        return self.repack_exporter._parse_user3_pack(user3_path=Path(user3_path))

    def pack(self, data: Any) -> bytes:
        return self.packer.pack(data)
