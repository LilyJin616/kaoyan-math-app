# -*- coding: utf-8 -*-
"""
合并考研数学（数一/数二可切换）16 章必背考点、公式推导、结论证明、例题与每日公式测验，
生成离线 JSON：www/data/math_chapters.json
"""
import json
import os
from math_data_part1 import MATH_CHAPTERS_PART1
from math_data_part2 import MATH_CHAPTERS_PART2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "www", "data")
os.makedirs(OUT_DIR, exist_ok=True)


def build():
    chapters = MATH_CHAPTERS_PART1 + MATH_CHAPTERS_PART2
    seen = set()

    def calc_stats(subset):
        pts = must = fms = drv = prf = exs = qz = 0
        for ch in subset:
            for p in ch["points"]:
                pts += 1
                if p["priority"] == "must":
                    must += 1
                fms += len(p.get("formulas") or [])
                if p.get("derivation"):
                    drv += 1
                if p.get("proof"):
                    prf += 1
            exs += len(ch.get("examples") or [])
            qz += len(ch.get("formulaQuizzes") or [])
        return {
            "chapters": len(subset),
            "points": pts,
            "mustPoints": must,
            "formulas": fms,
            "derivations": drv,
            "proofs": prf,
            "examples": exs,
            "formulaQuizzes": qz,
        }

    for ch in chapters:
        assert ch["id"] not in seen, f"Duplicate chapter id {ch['id']}"
        seen.add(ch["id"])
        ch["formulaCount"] = sum(len(p.get("formulas") or []) for p in ch["points"])
        ch["mustCount"] = sum(1 for p in ch["points"] if p["priority"] == "must")
        ch["proofCount"] = sum(1 for p in ch["points"] if p.get("proof"))
        ch["exampleCount"] = len(ch.get("examples") or [])
        ch["quizCount"] = len(ch.get("formulaQuizzes") or [])

    math1_chs = chapters
    math2_chs = [c for c in chapters if c["scope"] != "math1"]

    payload = {
        "version": "2027.1",
        "title": "研数通 · 考研数学（数一/数二）必背考点与公式精解",
        "stats": {
            "math1": calc_stats(math1_chs),
            "math2": calc_stats(math2_chs),
        },
        "chapters": chapters,
    }

    out_path = os.path.join(OUT_DIR, "math_chapters.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))

    kb = os.path.getsize(out_path) / 1024
    print(f"Built {out_path} ({kb:.1f} KB)")
    print("Stats:", json.dumps(payload["stats"], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    build()
