# Xiaohongshu Note Output Schema

会员空间平台 · 小红书笔记输出 Schema（draft 2020-12）：标题候选、正文分点、话题标签与
配图建议的字段级约束 + 注册表登记条目（S5-GW 桩先行）+ 字段说明表 + 10 份虚构样例 +
参数化校验测试。

All data fictional; no real personal or enterprise information; no client name; no
prices or amount computation anywhere.

GitHub URL note: the repository account name is the publishing account identifier
required by the platform delivery standard (public repo + URL in delivery note), not a
person appearing in the delivery content; all person/company names in the content are
fictional.

## What is inside

| Path | Content |
|---|---|
| schemas/ops/xiaohongshu_note.v1.json | Schema 文件（draft 2020-12，所有对象 additionalProperties=false） |
| registry/xiaohongshu_note.v1.registry.json | 注册表登记条目（S5-GW 桩先行对接点；校验通过只进复核队列、AI 不计算金额、lint_issues 系统写入） |
| docs/field_description_table.md | 字段说明表（逐字段约束 + 检查器补充校验规则文档化 + 样例索引） |
| samples/valid_01..05.json | 5 份合法虚构样例 |
| samples/invalid_01..05.json | 5 份非法虚构样例（含订单点名反例：标签带空格、11 个标签、配图 2 条、shot 越界） |
| tests/test_xhs_note_schema.py | 参数化校验测试（21 条） |
| tools/build_samples.py | 样例生成脚本（复现用） |
| verify_gates.py | per-AC 验证闸（真实 pytest 子集输出） |
| evidence/ | 原始输出：pytest、verify_gates |

## Running

Requirements: Python 3.11+，`jsonschema`、`pytest`（无其他依赖；测试纯本地运行，
无网络、无数据库等外部基础设施）。

```bash
pip install jsonschema pytest
python -m pytest -v
python verify_gates.py
python tools/build_samples.py    # 重新生成 10 份样例
```

## 集成点（stub 对接点）

| Dependency | Stub shape | Swap point |
|---|---|---|
| S5-GW 模型网关与 AI 复核队列 | registry/xiaohongshu_note.v1.registry.json 登记条目（schema_id/version/draft/routing/model_output_rules） | S5-GW 落地后按登记条目把 schema 注册进真实注册表 |
| 检查器补充校验（hook_type 互异） | 规则文档化于 docs/field_description_table.md「补充校验规则」+ registry supplementary_checks；参考实现在 tests/test_xhs_note_schema.py 的 hook_type_distinct | 检查器工单落地后按该规则实现 |

## 口径说明（订单未明文处的实现选择）

- 长度上限按 Unicode 码点计（与 draft 2020-12 maxLength 语义一致）；lead_emoji ≤2 字符
  以码点计，valid_03 覆盖双码点 emoji（☝️=U+261D U+FE0F，恰 2 码点）合法用例。
- title_options 三项 hook_type 互不相同由检查器补充校验（draft 2020-12 单 schema 不可
  表达数组内取值互异），本单按投标边界不实现检查器、只文档化规则；tests 内附参考实现
  供联调（invalid_05 可被该规则捕获）。
- lint_issues 顶层可选：由复核系统回写，模型输出校验时不含该字段。
- hashtags pattern `^#[^\s#]{1,15}$` 逐字采用订单正则（# 后 1–15 个非空白非 # 字符）。
- 样例全部虚构；文案不含价格，AI 不计算金额；校验通过只进复核队列（registry routing）。
