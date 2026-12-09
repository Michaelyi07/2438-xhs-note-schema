# 字段说明表 — schemas/ops/xiaohongshu_note.v1.json

Schema 版本：draft 2020-12。所有对象 additionalProperties=false。长度上限按 Unicode
码点计（与 JSON Schema draft 2020-12 maxLength 语义一致）。样例全部虚构。

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| title_options | array | minItems=3, maxItems=3（正好 3 项） | 标题候选。每项含 text（≤20 字）与 hook_type |
| title_options[].text | string | maxLength 20 | 标题正文，≤20 字 |
| title_options[].hook_type | string | enum: question / number / scene | 钩子类型：提问式 / 数字式 / 场景式 |
| body_points | array | minItems=3, maxItems=6 | 正文分点 |
| body_points[].lead_emoji | string 或 null | maxLength 2，可空 | 分点前导 emoji，≤2 字符（码点口径；valid_03 覆盖双码点 emoji ☝️ 恰 2 码点合法） |
| body_points[].text | string | maxLength 200 | 分点正文，≤200 字 |
| closing_cta | string | maxLength 60 | 结尾行动引导 |
| hashtags | array | minItems=5, maxItems=10；每项 pattern ^#[^\s#]{1,15}$ | 话题标签：# 开头、不含空格、不含第二个 #、# 后 1–15 个字符 |
| image_suggestions | array | minItems=3, maxItems=6 | 配图建议 |
| image_suggestions[].scene | string | maxLength 60 | 画面场景描述 |
| image_suggestions[].shot | string | enum: 全景 / 近景 / 特写 / 细节（逐字） | 镜头取值，仅此 4 种 |
| image_suggestions[].note | string | maxLength 60 | 拍摄备注 |
| lint_issues | array 或 null，顶层可选 | items: {code, message} | 复核系统写入的 lint 结果；由系统写入，不属于模型输出 |

## 补充校验规则（由检查器执行，schema 内不可表达）

1. **title_options 三项 hook_type 互不相同**：draft 2020-12 无法表达「同一数组内各元素
   取值互异」的约束。该规则由检查器（S5-GW 侧）在 schema 校验通过后补充校验；本单按
   投标边界不实现检查器，规则在此文档化并登记于 registry 条目的 supplementary_checks。
   合法样例中的三项 hook_type 已满足互异；非法样例另含一项 hook_type 重复（invalid_05）
   供检查器联调用。
2. **校验通过的内容只进复核队列，不得直接对外发送**：见 registry 条目 routing 字段。
3. **AI 不计算金额**：模型输出不得包含金额计算结果；样例文案不含价格。
4. **lint_issues 由系统写入**：模型输出校验时应不含该字段；schema 将其定义为可选以
   便复核系统回写（回写后的记录走系统内部格式，不重复进模型校验）。

## 样例索引

| 文件 | 类别 | 触发点 |
|---|---|---|
| samples/valid_01.json … valid_05.json | 合法 | 全部通过 schema 校验（5/5） |
| samples/invalid_01.json | 非法 | hashtags 含空格的标签 |
| samples/invalid_02.json | 非法 | hashtags 11 个（超 maxItems=10） |
| samples/invalid_03.json | 非法 | image_suggestions 仅 2 条（低于 minItems=3） |
| samples/invalid_04.json | 非法 | shot 取值「中景」（不在 4 种枚举内） |
| samples/invalid_05.json | 非法 | title_options 4 项（超 maxItems=3），且三项 hook_type 重复（供检查器联调） |
