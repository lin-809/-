#!/usr/bin/env python3
"""Generate a sharp, emotionally resonant tarot + astrology pitch."""

from __future__ import annotations

import argparse
import hashlib
import random
from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class TarotCard:
    """Simple container for a tarot card interpretation."""

    name: str
    keywords: List[str]
    direct_callout: str
    turnaround: str

    def craft_read(self) -> str:
        keywords = "、".join(self.keywords)
        return "\n".join(
            [
                f"塔羅指引：《{self.name}》──關鍵字：{keywords}。",
                f"現況直球告訴你：{self.direct_callout}",
                f"我要你現在就：{self.turnaround}",
            ]
        )


TAROT_LIBRARY: Dict[str, TarotCard] = {
    "The Fool": TarotCard(
        name="愚者",
        keywords=["重新啟程", "勇氣", "不確定"],
        direct_callout="你反覆懷疑自己的直覺，怕再踩雷，結果把所有可能都堵死。",
        turnaround="擁抱變動，把第一步走出去，命運才知道怎麼站在你這邊。",
    ),
    "The Magician": TarotCard(
        name="魔術師",
        keywords=["資源整合", "主動", "溝通"],
        direct_callout="你明明手握籌碼，卻一句話都不敢說，資源就在眼前流走。",
        turnaround="立刻把需求講清楚，給自己設定時限，別再被優柔寡斷拖垮。",
    ),
    "The High Priestess": TarotCard(
        name="女祭司",
        keywords=["沉靜", "洞察", "界線"],
        direct_callout="你看得透，卻選擇沉默，結果讓不值得的人在你頭上跳舞。",
        turnaround="清楚劃下界線，把能量收回來，留給真正會聽的人。",
    ),
    "The Empress": TarotCard(
        name="皇后",
        keywords=["滋養", "價值感", "吸引力"],
        direct_callout="你對別人付出得太大方，卻忘了自己的價值感早已透支。",
        turnaround="先好好犒賞自己，讓你的一致性說話，自然吸引該來的人。",
    ),
    "The Emperor": TarotCard(
        name="皇帝",
        keywords=["權威", "結構", "底線"],
        direct_callout="你說自己想掌控局面，卻連規則都沒定，怪不得被牽著鼻子走。",
        turnaround="重整秩序、寫下底線，讓別人知道你不是好惹的。",
    ),
    "The Lovers": TarotCard(
        name="戀人",
        keywords=["選擇", "契合", "親密"],
        direct_callout="你嘴上說想要靈魂伴侶，心裡卻一直拿前任當標準。",
        turnaround="說出你真正的渴望，給新的人一個與你並肩的空間。",
    ),
    "The Chariot": TarotCard(
        name="戰車",
        keywords=["行動", "決心", "勝利"],
        direct_callout="你腦子很清楚，但身體一直拖延，機會就在你猶豫時熄火。",
        turnaround="明天太遠，就今天，馬上提交、馬上敲定。",
    ),
    "Strength": TarotCard(
        name="力量",
        keywords=["柔韌", "耐心", "掌控"],
        direct_callout="你撐得住所有人的情緒，卻沒人管你心裡的疲憊。",
        turnaround="允許自己軟弱一次，把該請的支援請回來。",
    ),
    "The Hermit": TarotCard(
        name="隱者",
        keywords=["靜心", "自我對話", "策略"],
        direct_callout="你對外界充滿失望，索性把心門鎖死，連貴人的敲門聲都無感。",
        turnaround="用一個人安靜的時間，把接下來90天要走的路寫清楚。",
    ),
    "Wheel of Fortune": TarotCard(
        name="命運之輪",
        keywords=["轉折", "機運", "加速"],
        direct_callout="你一直等天時地利人和，卻忘了行動才是你最強的幸運符。",
        turnaround="趁勢投入，讓宇宙看到你願意投注的決心。",
    ),
}


ASTRO_VOICES: Dict[str, Dict[str, str]] = {
    "aries": {
        "persona": "你是全場的引擎，但最近的火力一直被人潑冷水。",
        "alignment": "火星正對沖你的習慣宮，提醒你：不要再把衝動浪費在反覆試探。",
        "cta": "把戰場換成能放大成果的地方，我會教你怎麼扭轉局勢。",
    },
    "taurus": {
        "persona": "你想要的穩定不是幻想，但你心裡的安全感正在倒數計時。",
        "alignment": "金星逼你面對自我價值，該漲價、該出場的人，一個都別留。",
        "cta": "我會帶你用數據和直覺一起評估，讓你不再因為心軟而被動。",
    },
    "gemini": {
        "persona": "你腦洞無限，卻被別人的碎嘴拖下水，靈感浪費在無效社交。",
        "alignment": "水星逆行在溝通宮，要你重新訂下信息邊界。",
        "cta": "我們一起清理雜訊，讓你的聲音重新奪回主導權。",
    },
    "cancer": {
        "persona": "你渴望被看見，但總怕太強硬就失去人心。",
        "alignment": "月亮揭露你壓抑的渴望，是時候講出真正的需求。",
        "cta": "讓我教你在柔軟中帶刀，既被疼惜，也被尊重。",
    },
    "leo": {
        "persona": "你生來就該站在鎂光燈下，但最近的舞台讓你越演越委屈。",
        "alignment": "太陽提醒你校準方向，別把自尊交給不懂欣賞的人。",
        "cta": "我會替你定義下一個舞台，讓掌聲回歸。",
    },
    "virgo": {
        "persona": "你完美到讓人害怕接近，結果自己在瑣碎中耗盡光芒。",
        "alignment": "水星督促你精準聚焦，別再為不值得的細節熬夜。",
        "cta": "我會幫你劃出優先順序，讓效率變成你最性感的名片。",
    },
    "libra": {
        "persona": "你渴望平衡，但這份體貼正在默默掏空你的底線。",
        "alignment": "金星催促你選邊站，否則風向永遠不會站在你這邊。",
        "cta": "跟著我，重新談判每段關係，讓世界知道你值得更好的條件。",
    },
    "scorpio": {
        "persona": "你想掌握一切真相，但那些未說出口的渴望正在腐蝕你。",
        "alignment": "冥王星挖出你最深層的恐懼，是時候正視並轉化它。",
        "cta": "我會陪你突破心理防線，把陰影變成最強大的武器。",
    },
    "sagittarius": {
        "persona": "你想自由，但焦慮一直提醒你帳單和責任還在。",
        "alignment": "木星放大你的冒險魂，卻要你先做好長線布局。",
        "cta": "我會幫你訂出節奏，讓你邊飛邊賺，沒有後顧之憂。",
    },
    "capricorn": {
        "persona": "你早就比同齡人清醒，但你也最怕投入沒回報。",
        "alignment": "土星問你：你的紀律，是為誰在撐?",
        "cta": "我會帶你對齊野心與資源，每一步都算數。",
    },
    "aquarius": {
        "persona": "你敢走在前面，可惜身邊總有人拖你後腿。",
        "alignment": "天王星帶來突變，提醒你要敢於拆掉僵化的人際。",
        "cta": "我會教你設計全新的合作模式，讓創意不再被浪費。",
    },
    "pisces": {
        "persona": "你天生有感應力，但總被別人的情緒洪水淹沒。",
        "alignment": "海王星要你練習分辨真心與幻象。",
        "cta": "跟著我把能量收束，你的直覺將成為讓人折服的王牌。",
    },
}


def select_tarot(sun: str, focus: str | None) -> TarotCard:
    """Choose a tarot card deterministically based on the sun sign and focus."""

    seed_material = (sun or "mystery") + "::" + (focus or "transformation")
    digest = hashlib.sha256(seed_material.encode("utf-8")).digest()
    rng = random.Random(digest)
    return rng.choice(list(TAROT_LIBRARY.values()))


def format_focus(focus: str | None) -> str:
    if not focus:
        return "你自己最不敢面對的課題"
    return focus


def craft_pitch(sun: str, moon: str | None, rising: str | None, focus: str | None) -> str:
    """Create a sharp pitch mixing tarot and astrology language."""

    sun_key = sun.strip().lower()
    astro = ASTRO_VOICES.get(
        sun_key,
        {
            "persona": "你正在靈魂換季，不知道下一步要把誰留在身邊。",
            "alignment": "宇宙在催你做選擇，不作決定才是最大的風險。",
            "cta": "我會幫你算出最佳切入點，讓你不再被未知消耗。",
        },
    )

    tarot_card = select_tarot(sun_key, focus)
    focus_text = format_focus(focus)

    alignment_parts = [astro["alignment"]]
    if moon:
        alignment_parts.append(f"月亮落在{moon}的你，情緒敏感度爆表，不能再被忽略。")
    if rising:
        alignment_parts.append(f"上升{rising}的姿態早就洩漏你的野心，收不住就乾脆承認它。")

    sections = [
        f"{astro['persona']}我知道你現在最煩的是：{focus_text}。",
        "".join(alignment_parts),
        tarot_card.craft_read(),
        "這不是玄學灌雞湯，而是我結合星盤節奏與塔羅策略的行動方案。",
        astro["cta"],
        "私訊我，預約你的專屬深層解析，把猶豫通通翻篇。",
    ]

    return "\n\n".join(section for section in sections if section)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate a tarot + astrology marketing pitch in Mandarin."
    )
    parser.add_argument("sun", help="太陽星座，例如 Aries、Taurus。")
    parser.add_argument(
        "--moon",
        help="月亮星座，會加強情緒面。",
    )
    parser.add_argument(
        "--rising",
        help="上升星座，會點出對外展現的樣子。",
    )
    parser.add_argument(
        "--focus",
        help="受眾現在卡關的焦點，例如 '感情選擇' 或 '職涯突破'。",
    )

    args = parser.parse_args()
    pitch = craft_pitch(args.sun, args.moon, args.rising, args.focus)
    print(pitch)


if __name__ == "__main__":
    main()
