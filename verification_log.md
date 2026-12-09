# Verification Log — Xiaohongshu Note Output Schema

真实命令 + 原始输出。环境与版本：

- OS: Windows（win32），bash（Git Bash）
- Python: 3.13.14（专用 venv，路径已从记录中移除）
- 依赖: jsonschema 4.26.0 / pytest 9.2.0（无其他依赖；测试纯本地运行，无网络、无数据库）
- 日期: 2026-12-09

脱敏说明（诚实披露）：evidence/ 内文件为本机真实运行后，将本机绝对路径统一替换为
`<repo-root>`（及解释器路径替换为占位符）的版本；除此之外内容未做任何编辑，
退出码与输出行均为原始值。

## 1. pytest 全套（AC1/AC2/AC3 + meta-schema + 检查器联调 + 结构护栏）

命令：`python -m pytest -v`

原始输出（全文，与 evidence/pytest_output.txt 同一次运行逐字一致，21 passed，exit 0）：

```
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.2.0, pluggy-1.7.0 -- <repo-root>
cachedir: .pytest_cache
rootdir: <repo-root>
configfile: pytest.ini
testpaths: tests
collecting ... collected 21 items

tests/test_xhs_note_schema.py::test_schema_matches_draft_2020_12_metaschema PASSED [  4%]
tests/test_xhs_note_schema.py::test_ac1_hashtag_with_space_fails PASSED  [  9%]
tests/test_xhs_note_schema.py::test_ac1_eleven_hashtags_fail PASSED      [ 14%]
tests/test_xhs_note_schema.py::test_ac2_shot_outside_vocabulary_fails PASSED [ 19%]
tests/test_xhs_note_schema.py::test_ac2_shot_enum_is_exactly_four_verbatim_values PASSED [ 23%]
tests/test_xhs_note_schema.py::test_ac3_valid_samples_pass[valid_01.json] PASSED [ 28%]
tests/test_xhs_note_schema.py::test_ac3_valid_samples_pass[valid_02.json] PASSED [ 33%]
tests/test_xhs_note_schema.py::test_ac3_valid_samples_pass[valid_03.json] PASSED [ 38%]
tests/test_xhs_note_schema.py::test_ac3_valid_samples_pass[valid_04.json] PASSED [ 42%]
tests/test_xhs_note_schema.py::test_ac3_valid_samples_pass[valid_05.json] PASSED [ 47%]
tests/test_xhs_note_schema.py::test_ac3_invalid_samples_fail[invalid_01.json] PASSED [ 52%]
tests/test_xhs_note_schema.py::test_ac3_invalid_samples_fail[invalid_02.json] PASSED [ 57%]
tests/test_xhs_note_schema.py::test_ac3_invalid_samples_fail[invalid_03.json] PASSED [ 61%]
tests/test_xhs_note_schema.py::test_ac3_invalid_samples_fail[invalid_04.json] PASSED [ 66%]
tests/test_xhs_note_schema.py::test_ac3_invalid_samples_fail[invalid_05.json] PASSED [ 71%]
tests/test_xhs_note_schema.py::test_ac3_sample_counts PASSED             [ 76%]
tests/test_xhs_note_schema.py::test_checker_hook_type_distinct_on_valid_samples PASSED [ 80%]
tests/test_xhs_note_schema.py::test_checker_hook_type_duplicate_caught_on_invalid_05 PASSED [ 85%]
tests/test_xhs_note_schema.py::test_invalid_05_hook_types_duplicate PASSED [ 90%]
tests/test_xhs_note_schema.py::test_all_objects_additional_properties_false PASSED [ 95%]
tests/test_xhs_note_schema.py::test_registry_entry_consistent_with_schema PASSED [100%]

============================= 21 passed in 0.54s ==============================
```

## 2. per-AC 验证闸

命令：`python verify_gates.py`；原始输出见 evidence/verify_gates_output.txt（同一次运行的逐字粘贴）：

```
[PASS] AC1 带空格的话题标签与 11 个标签的样例校验失败（单元测试）
       2 passed in 0.37s
[PASS] AC2 shot 取值不在 4 种之内的样例校验失败（单元测试）
       2 passed in 0.37s
[PASS] AC3 5 份合法样例全部通过、5 份非法样例全部失败（测试输出）
       11 passed in 0.36s
[PASS] 补充：meta-schema/检查器联调/结构护栏
       6 passed in 0.37s
============================================================
ALL GATES: PASS
```

## 3. 样例生成复现（真实命令）

命令：`python tools/build_samples.py`

真实输出（10 行 written，见 tools/build_samples.py 运行日志；样例文件已提交入仓）。
