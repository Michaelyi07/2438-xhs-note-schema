# -*- coding: utf-8 -*-
"""build_samples.py — 生成 10 份虚构样例（5 合法 + 5 非法）。

运行：python tools/build_samples.py   # 在仓库根目录执行
全部文案虚构，不含真实个人/企业信息，不含价格与金额计算。
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "samples"

VALID = [
    {
        "name": "valid_01.json",
        "note": "标准结构：3 标题（三 hook_type 各一）、3 分点、5 标签、3 配图",
        "data": {
            "title_options": [
                {"text": "为什么聚会都选这里", "hook_type": "question"},
                {"text": "3 个理由选这个场地", "hook_type": "number"},
                {"text": "下雨天也能野餐的院子", "hook_type": "scene"},
            ],
            "body_points": [
                {"lead_emoji": "🌿", "text": "整层落地窗，绿植围绕，随手一拍就是氛围感大片。"},
                {"lead_emoji": "🍳", "text": "开放式厨房可以自带食材，朋友一起动手做一顿饭。"},
                {"lead_emoji": None, "text": "投影和音响都配好了，沙发区躺下就能看电影。"},
            ],
            "closing_cta": "想知道档期和套餐细节，评论区聊聊，帮你对到场地方案。",
            "hashtags": ["#聚会场地", "#周末去哪儿", "#城市漫游", "#小众打卡", "#朋友聚会"],
            "image_suggestions": [
                {"scene": "落地窗前的沙发区，绿植与阳光", "shot": "全景", "note": "横构图，交代空间层次"},
                {"scene": "开放式厨房料理台特写", "shot": "特写", "note": "突出厨具质感"},
                {"scene": "傍晚灯串亮起的院子", "shot": "近景", "note": "暖色调，人物虚化"},
            ],
        },
    },
    {
        "name": "valid_02.json",
        "note": "6 分点 + 10 标签 + 6 配图（边界上限）",
        "data": {
            "title_options": [
                {"text": "团建场地这样挑", "hook_type": "number"},
                {"text": "你家的会议室该升级了", "hook_type": "question"},
                {"text": "写字楼里的露营下午", "hook_type": "scene"},
            ],
            "body_points": [
                {"lead_emoji": "📍", "text": "地铁直达，拎包入住式的团建动线。"},
                {"lead_emoji": "🎯", "text": "自带破冰道具墙，主持环节不用另外找灵感。"},
                {"lead_emoji": "🍜", "text": "可预约轻食茶歇，费用规则以门店公示为准。"},
                {"lead_emoji": None, "text": "独立小间可以分组讨论，互不打扰。"},
                {"lead_emoji": "📷", "text": "出片机位提前踩好点，团队合照不翻车。"},
                {"lead_emoji": "🧩", "text": "桌游角自由取用，收尾环节不冷场。"},
            ],
            "closing_cta": "把你的团队人数和偏好发在评论区，帮你对一遍动线。",
            "hashtags": ["#团建", "#公司活动", "#场地推荐", "#办公空间", "#团队氛围",
                         "#下午茶", "#城市探店", "#工作日快乐", "#灵感角落", "#效率工具"],
            "image_suggestions": [
                {"scene": "前台与导视墙", "shot": "全景", "note": "交代整体环境"},
                {"scene": "分组讨论小间", "shot": "近景", "note": "有人物互动"},
                {"scene": "破冰道具墙", "shot": "细节", "note": "色彩丰富"},
                {"scene": "茶歇桌面", "shot": "特写", "note": "食物摆盘"},
                {"scene": "窗边座位", "shot": "近景", "note": "自然光"},
                {"scene": "整体动线俯拍", "shot": "全景", "note": "无人机或高位"},
            ],
        },
    },
    {
        "name": "valid_03.json",
        "note": "lead_emoji 双码点 emoji（☝️=U+261D U+FE0F，恰 2 码点 ≤2 字符合法）+ 可空 emoji + 单码点 emoji",
        "data": {
            "title_options": [
                {"text": "生日局去哪里办", "hook_type": "question"},
                {"text": "一场生日会的 5 个细节", "hook_type": "number"},
                {"text": "气球拱门下的生日惊喜", "hook_type": "scene"},
            ],
            "body_points": [
                {"lead_emoji": "☝️", "text": "布置清单先看这一条，气球与灯串可自带，也接受到场协助。"},
                {"lead_emoji": "🎂", "text": "甜品桌可自带蛋糕，冷藏柜提前预约。"},
                {"lead_emoji": None, "text": "音响可以放歌单，麦和支架都有。"},
            ],
            "closing_cta": "生日局想怎么布置，评论区说说你的主题。",
            "hashtags": ["#生日布置", "#生日会", "#聚会灵感", "#仪式感", "#场地攻略", "#朋友惊喜"],
            "image_suggestions": [
                {"scene": "气球拱门正面", "shot": "全景", "note": "配色统一"},
                {"scene": "蛋糕与甜品桌", "shot": "特写", "note": "蜡烛点燃瞬间"},
            ] + [
                {"scene": "灯串下的合影区", "shot": "近景", "note": "人物居中"},
            ],
        },
    },
    {
        "name": "valid_04.json",
        "note": "标准结构变体：分点 4 项、标签 8 个、配图 5 条",
        "data": {
            "title_options": [
                {"text": "读书会场地怎么选", "hook_type": "question"},
                {"text": "办一场读书会的清单", "hook_type": "number"},
                {"text": "雨天窗边的读书角落", "hook_type": "scene"},
            ],
            "body_points": [
                {"lead_emoji": "📚", "text": "书架可当背景墙，自带书也能现场交换。"},
                {"lead_emoji": "☕", "text": "咖啡机可用，豆子自带或到场购买。"},
                {"lead_emoji": None, "text": "圆桌布局方便讨论，白板随时可用。"},
                {"lead_emoji": "🌙", "text": "晚间时段灯光柔和，适合夜读分享。"},
            ],
            "closing_cta": "下一期读什么，评论区投票决定。",
            "hashtags": ["#读书会", "#城市夜读", "#书店巡礼", "#阅读打卡", "#独立书店",
                         "#慢生活", "#纸质书", "#分享会"],
            "image_suggestions": [
                {"scene": "书架墙正面", "shot": "全景", "note": "层板细节可见"},
                {"scene": "圆桌讨论区", "shot": "近景", "note": "书本摊开"},
                {"scene": "咖啡拉花", "shot": "特写", "note": "热气可见"},
                {"scene": "窗边单人座", "shot": "细节", "note": "光影对比"},
                {"scene": "夜间灯光氛围", "shot": "近景", "note": "暖黄光"},
            ],
        },
    },
    {
        "name": "valid_05.json",
        "note": "hook_type 顺序变化 + lead_emoji 全空（null）",
        "data": {
            "title_options": [
                {"text": "露营风办公室长啥样", "hook_type": "scene"},
                {"text": "改造办公室的 4 步", "hook_type": "number"},
                {"text": "为什么工位也需要氛围", "hook_type": "question"},
            ],
            "body_points": [
                {"lead_emoji": None, "text": "帐篷造型的会议角，坐垫随手一放就能开会。"},
                {"lead_emoji": None, "text": "挂毯与串灯把角落隔出松弛感。"},
                {"lead_emoji": None, "text": "绿植选耐阴品种，打理成本低。"},
            ],
            "closing_cta": "想抄作业的话，把你的工位照片发评论区。",
            "hashtags": ["#工位改造", "#办公室好物", "#氛围感", "#露营风", "#桌面布置"],
            "image_suggestions": [
                {"scene": "帐篷会议角", "shot": "全景", "note": "整体视角"},
                {"scene": "串灯细节", "shot": "细节", "note": "夜拍"},
                {"scene": "绿植角落", "shot": "近景", "note": "层次感"},
            ],
        },
    },
]

INVALID = [
    {
        "name": "invalid_01.json",
        "note": "hashtags 含空格的标签（订单点名反例）",
        "data": {
            "title_options": [
                {"text": "聚会场地怎么选", "hook_type": "question"},
                {"text": "3 个选场地要点", "hook_type": "number"},
                {"text": "院子里的一场聚会", "hook_type": "scene"},
            ],
            "body_points": [
                {"lead_emoji": "🌿", "text": "绿植环绕的沙发区。"},
                {"lead_emoji": None, "text": "开放式厨房可自带食材。"},
                {"lead_emoji": "🎬", "text": "投影音响齐备。"},
            ],
            "closing_cta": "评论区聊聊你的需求。",
            "hashtags": ["#聚会场地", "#周末去 哪儿", "#城市漫游", "#小众打卡", "#朋友聚会"],
            "image_suggestions": [
                {"scene": "沙发区", "shot": "全景", "note": "横构图"},
                {"scene": "厨房", "shot": "特写", "note": "质感"},
                {"scene": "院子", "shot": "近景", "note": "暖色调"},
            ],
        },
    },
    {
        "name": "invalid_02.json",
        "note": "hashtags 11 个（超 maxItems=10，订单点名反例）",
        "data": {
            "title_options": [
                {"text": "团建怎么不冷场", "hook_type": "question"},
                {"text": "团建环节清单", "hook_type": "number"},
                {"text": "山顶营地的一天", "hook_type": "scene"},
            ],
            "body_points": [
                {"lead_emoji": "🧭", "text": "破冰与分组。"},
                {"lead_emoji": None, "text": "动线与茶歇。"},
                {"lead_emoji": "🏆", "text": "复盘与颁奖。"},
            ],
            "closing_cta": "评论区对动线。",
            "hashtags": ["#团建", "#公司活动", "#场地推荐", "#团队氛围", "#下午茶",
                         "#城市探店", "#工作日快乐", "#灵感角落", "#效率工具", "#周末", "#户外"],
            "image_suggestions": [
                {"scene": "营地全景", "shot": "全景", "note": "高位俯拍"},
                {"scene": "篝火", "shot": "近景", "note": "夜拍"},
                {"scene": "奖牌", "shot": "特写", "note": "反光"},
            ],
        },
    },
    {
        "name": "invalid_03.json",
        "note": "image_suggestions 仅 2 条（低于 minItems=3，订单点名反例）",
        "data": {
            "title_options": [
                {"text": "生日局去哪里办", "hook_type": "question"},
                {"text": "生日会细节清单", "hook_type": "number"},
                {"text": "灯串下的惊喜时刻", "hook_type": "scene"},
            ],
            "body_points": [
                {"lead_emoji": "🎉", "text": "布置可自带。"},
                {"lead_emoji": None, "text": "蛋糕可自带冷藏。"},
                {"lead_emoji": "🎵", "text": "歌单自由点播。"},
            ],
            "closing_cta": "评论区说主题。",
            "hashtags": ["#生日布置", "#生日会", "#聚会灵感", "#仪式感", "#场地攻略"],
            "image_suggestions": [
                {"scene": "气球拱门", "shot": "全景", "note": "配色统一"},
                {"scene": "蛋糕桌", "shot": "特写", "note": "点燃瞬间"},
            ],
        },
    },
    {
        "name": "invalid_04.json",
        "note": "shot 取值「中景」不在 4 种枚举内（订单点名反例）",
        "data": {
            "title_options": [
                {"text": "读书会怎么开场", "hook_type": "question"},
                {"text": "读书会筹备清单", "hook_type": "number"},
                {"text": "窗边的读书角落", "hook_type": "scene"},
            ],
            "body_points": [
                {"lead_emoji": "📚", "text": "书架背景墙。"},
                {"lead_emoji": None, "text": "圆桌讨论布局。"},
                {"lead_emoji": "☕", "text": "咖啡机可用。"},
            ],
            "closing_cta": "评论区投票下期书目。",
            "hashtags": ["#读书会", "#城市夜读", "#阅读打卡", "#独立书店", "#慢生活"],
            "image_suggestions": [
                {"scene": "书架墙", "shot": "中景", "note": "层板细节"},
                {"scene": "圆桌", "shot": "近景", "note": "书本摊开"},
                {"scene": "咖啡", "shot": "特写", "note": "热气"},
            ],
        },
    },
    {
        "name": "invalid_05.json",
        "note": "title_options 4 项（超 maxItems=3）；同时三项 hook_type 重复（供检查器补充校验联调）",
        "data": {
            "title_options": [
                {"text": "聚会场地怎么选", "hook_type": "question"},
                {"text": "3 个选场地要点", "hook_type": "question"},
                {"text": "选场地的隐藏项", "hook_type": "question"},
                {"text": "多出来的第四个标题", "hook_type": "scene"},
            ],
            "body_points": [
                {"lead_emoji": "🌿", "text": "沙发区氛围。"},
                {"lead_emoji": None, "text": "厨房可自带食材。"},
                {"lead_emoji": "🎬", "text": "投影与音响。"},
            ],
            "closing_cta": "评论区聊聊。",
            "hashtags": ["#聚会场地", "#周末去哪儿", "#城市漫游", "#小众打卡", "#朋友聚会"],
            "image_suggestions": [
                {"scene": "沙发区", "shot": "全景", "note": "横构图"},
                {"scene": "厨房", "shot": "特写", "note": "质感"},
                {"scene": "院子", "shot": "近景", "note": "暖色调"},
            ],
        },
    },
]


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for item in VALID + INVALID:
        path = OUT / item["name"]
        path.write_text(
            json.dumps(item["data"], ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        print("written:", path.relative_to(ROOT), "-", item["note"])


if __name__ == "__main__":
    main()
