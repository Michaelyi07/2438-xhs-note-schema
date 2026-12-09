# -*- coding: utf-8 -*-
"""verify_gates.py — per-AC verification gates (pytest-subset mode).

每条 AC 跑一个聚焦 pytest 子集，报告真实 pytest summary 行；exit 0 仅当全过。
GATES 表按本单验收标准填（AC 描述 -> 测试节点名列表）。
"""
from __future__ import annotations

import subprocess
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

PY = sys.executable
TEST_FILE = "tests/test_xhs_note_schema.py"
GATES = [
    ("AC1 带空格的话题标签与 11 个标签的样例校验失败（单元测试）",
     ["test_ac1_hashtag_with_space_fails",
      "test_ac1_eleven_hashtags_fail"]),
    ("AC2 shot 取值不在 4 种之内的样例校验失败（单元测试）",
     ["test_ac2_shot_outside_vocabulary_fails",
      "test_ac2_shot_enum_is_exactly_four_verbatim_values"]),
    ("AC3 5 份合法样例全部通过、5 份非法样例全部失败（测试输出）",
     ["test_ac3_valid_samples_pass",
      "test_ac3_invalid_samples_fail",
      "test_ac3_sample_counts"]),
    ("补充：meta-schema/检查器联调/结构护栏",
     ["test_schema_matches_draft_2020_12_metaschema",
      "test_checker_hook_type_distinct_on_valid_samples",
      "test_checker_hook_type_duplicate_caught_on_invalid_05",
      "test_invalid_05_hook_types_duplicate",
      "test_all_objects_additional_properties_false",
      "test_registry_entry_consistent_with_schema"]),
]


def main() -> None:
    ok_all = True
    for name, tests in GATES:
        nodeids = [f"{TEST_FILE}::{t}" for t in tests]
        r = subprocess.run([PY, "-m", "pytest", "-q", "--tb=short", *nodeids],
                           capture_output=True, text=True)
        lines = (r.stdout or "").strip().splitlines()
        summary = lines[-1] if lines else "(no output)"
        ok = r.returncode == 0
        ok_all = ok_all and ok
        print(f"[{'PASS' if ok else 'FAIL'}] {name}\n       {summary}")
    print("=" * 60)
    print("ALL GATES:", "PASS" if ok_all else "FAIL")
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
