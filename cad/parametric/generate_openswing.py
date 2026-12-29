#!/usr/bin/env python3
"""OpenSwing v7 Parametric CAD Generator (Unified 3.50-inch Round Steel & Hybrid Wood Architecture)."""
import json

CONFIG = {
    "tier": "CORE_ALL_STEEL",  # Options: HYBRID_WOOD_4X4, CORE_ALL_STEEL, PRO_ALL_STEEL
    "top_beam_od_mm": 88.9,    # 3.50 inches
    "splice_od_mm": 82.55,     # 3.25 inches (0.010 in slip fit inside 0.120 in wall)
    "wall_mm": 3.05,           # 0.120 inches (11-gauge)
    "beam_half_len_mm": 1511.3,# 59.50 inches (under 60-inch OSH Cut powder coat limit)
    "leg_splay_deg": 14.0,     # 28 degrees included front-to-back
    "apex_flange_pitch_mm": 110.0,
    "stations_mm": [711.2, 1219.2, 1511.3, 1803.4, 2311.4]
}

if __name__ == "__main__":
    with open("openswing_v7_dimensions.json", "w") as f:
        json.dump(CONFIG, f, indent=2)
    print("Exported openswing_v7_dimensions.json for STEP/DXF generation.")
