# -*- coding: utf-8 -*-
"""pytest — 订单验收标准逐条映射（schema 校验测试，纯本地运行，无网络、无基础设施依赖）。

AC1: 带空格的话题标签与 11 个标签的样例校验失败（单元测试）
AC2: shot 取值不在 4 种之内的样例校验失败（单元测试）
AC3: 5 份合法样例全部通过、5 份非法样例全部失败（测试输出）
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator, ValidationError

REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = REPO_ROOT / "schemas" / "ops" / "xiaohongshu_note.v1.json"
SAMPLES = REPO_ROOT / "samples"

SCHEMA = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
VALIDATOR = Draft202012Validator(SCHEMA)
VALID = sorted(SAMPLES.glob("valid_*.json"))
INVALID = sorted(SAMPLES.glob("invalid_*.json"))

# 检查器补充校验（文档化于 docs/field_description_table.md 与 registry 条目）：
# title_options 三项 hook_type 互不相同 —— draft 2020-12 无法在单 schema 内表达
def hook_type_distinct(data) -> bool:
    hooks = [t.get("hook_type") for t in data.get("title_options", [])]
    return len(hooks) == len(set(hooks))


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def first_error_path(data: dict) -> str:
    errs = sorted(VALIDATOR.iter_errors(data), key=lambda e: list(e.absolute_path))
    e = errs[0]
    return "$" + "".join(f"[{p}]" if isinstance(p, int) else f".{p}" for p in e.absolute_path)


# ---------- meta-schema ----------

def test_schema_matches_draft_2020_12_metaschema():
    """Schema 自身通过 draft 2020-12 元 schema 校验。"""
    Draft202012Validator.check_schema(SCHEMA)


# ---------- AC1 ----------

def test_ac1_hashtag_with_space_fails():
    """AC1: 带空格的话题标签校验失败，路径指向 hashtags。"""
    data = load(SAMPLES / "invalid_01.json")
    errs = list(VALIDATOR.iter_errors(data))
    assert errs, "sample with spaced hashtag must fail"
    assert any("$..hashtags" in first_error_path(data) or
               any(p == "hashtags" for p in e.absolute_path) for e in errs)
    path = first_error_path(data)
    assert ".hashtags" in path


def test_ac1_eleven_hashtags_fail():
    """AC1: 11 个标签的样例校验失败（maxItems=10），路径指向 hashtags。"""
    data = load(SAMPLES / "invalid_02.json")
    errs = list(VALIDATOR.iter_errors(data))
    assert errs, "sample with 11 hashtags must fail"
    assert len(data["hashtags"]) == 11
    assert ".hashtags" in first_error_path(data)


# ---------- AC2 ----------

def test_ac2_shot_outside_vocabulary_fails():
    """AC2: shot 取值不在 4 种之内的样例校验失败，路径指向 image_suggestions。"""
    data = load(SAMPLES / "invalid_04.json")
    errs = list(VALIDATOR.iter_errors(data))
    assert errs, "sample with out-of-vocabulary shot must fail"
    assert any(e.schema_path and "shot" in str(e.schema_path) or
               any(p == "shot" for p in e.absolute_path) for e in errs)
    path = first_error_path(data)
    assert ".image_suggestions" in path and ".shot" in path


def test_ac2_shot_enum_is_exactly_four_verbatim_values():
    """AC2 辅助：shot 枚举恰为订单逐字 4 值。"""
    assert SCHEMA["properties"]["image_suggestions"]["items"]["properties"]["shot"]["enum"] == \
        ["全景", "近景", "特写", "细节"]


# ---------- AC3 ----------

@pytest.mark.parametrize("sample", VALID, ids=[p.name for p in VALID])
def test_ac3_valid_samples_pass(sample):
    """AC3: 5 份合法样例全部通过（参数化）。"""
    data = load(sample)
    errs = list(VALIDATOR.iter_errors(data))
    assert errs == [], f"{sample.name} unexpected errors: {[e.message for e in errs]}"


@pytest.mark.parametrize("sample", INVALID, ids=[p.name for p in INVALID])
def test_ac3_invalid_samples_fail(sample):
    """AC3: 5 份非法样例全部失败（参数化）。"""
    data = load(sample)
    errs = list(VALIDATOR.iter_errors(data))
    assert errs, f"{sample.name} unexpectedly validated"


def test_ac3_sample_counts():
    """AC3: 样例数量恰为 5 合法 + 5 非法。"""
    assert len(VALID) == 5
    assert len(INVALID) == 5


# ---------- 补充校验（检查器规则，联调用） ----------

def test_checker_hook_type_distinct_on_valid_samples():
    """检查器补充校验：全部合法样例三项 hook_type 互不相同。"""
    for sample in VALID:
        assert hook_type_distinct(load(sample)), sample.name


def test_checker_hook_type_duplicate_caught_on_invalid_05():
    """检查器补充校验：invalid_05 的 hook_type 重复被检查器规则捕获（schema 不可表达）。"""
    data = load(SAMPLES / "invalid_05.json")
    assert not hook_type_distinct(data)
    # schema 校验同样失败（4 项标题超 maxItems=3）
    assert list(VALIDATOR.iter_errors(data)), "invalid_05 must also fail schema validation"


def test_invalid_05_hook_types_duplicate():
    """invalid_05 三项以上 hook_type 重复的明细断言（供检查器联调）。"""
    data = load(SAMPLES / "invalid_05.json")
    hooks = [t["hook_type"] for t in data["title_options"]]
    assert len(hooks) != len(set(hooks))


# ---------- 结构护栏 ----------

def test_all_objects_additional_properties_false():
    """订单约束：所有对象 additionalProperties=false（逐一断言）。"""
    objects = [SCHEMA] + [p for p in SCHEMA["properties"].values() if p.get("type") == "object"] \
        + [p["items"] for p in SCHEMA["properties"].values()
           if isinstance(p, dict) and isinstance(p.get("items"), dict)]
    for obj in objects:
        if isinstance(obj, dict) and obj.get("type") == "object":
            assert obj.get("additionalProperties") is False, obj.get("title", obj)


def test_registry_entry_consistent_with_schema():
    """registry 条目与 schema 文件路径、版本一致（登记到注册表）。"""
    registry = json.loads((REPO_ROOT / "registry" / "xiaohongshu_note.v1.registry.json")
                          .read_text(encoding="utf-8"))
    assert registry["schema_path"] == "schemas/ops/xiaohongshu_note.v1.json"
    assert registry["draft"] == "2020-12"
    assert registry["version"] == "v1"
    assert registry["routing"]["on_valid"] == "review_queue_only"
    assert registry["routing"]["direct_send"] is False
