"""GeoJSON FeatureCollection helper for field GPS captures."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def append_geojson_point(
    geojson_path: Path,
    lat: float,
    lon: float,
    properties: dict[str, Any] | None = None,
) -> Path:
    geojson_path.parent.mkdir(parents=True, exist_ok=True)
    if geojson_path.is_file():
        data = json.loads(geojson_path.read_text(encoding="utf-8"))
    else:
        data = {"type": "FeatureCollection", "features": []}

    props = dict(properties or {})
    props.setdefault("timestamp", datetime.now(timezone.utc).isoformat())

    feature = {
        "type": "Feature",
        "geometry": {"type": "Point", "coordinates": [lon, lat]},
        "properties": props,
    }
    data.setdefault("features", []).append(feature)
    geojson_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return geojson_path
