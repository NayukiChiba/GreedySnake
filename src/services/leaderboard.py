"""
排行榜服务

负责成绩的读取、写入、排序和按难度分组查询。
数据持久化为本地 JSON 文件。
"""

import json
import os
import time
from typing import Any

from src.utils.constants import (
    DATA_DIR,
    DIFFICULTY_ORDER,
    LEADERBOARD_FILE,
    LEADERBOARD_MAX_ENTRIES,
    NICKNAME_MAX_LEN,
    NICKNAME_MIN_LEN,
)

# 成绩条目类型
EntryType = dict[str, Any]


def _defaultData() -> dict[str, list[EntryType]]:
    """返回空排行榜数据结构"""
    return {diff: [] for diff in DIFFICULTY_ORDER}


def loadLeaderboard() -> dict[str, list[EntryType]]:
    """
    从文件加载排行榜数据。

    Returns:
        Dict: 按难度分组的成绩列表，读取失败时返回空榜
    """
    if not os.path.exists(LEADERBOARD_FILE):
        return _defaultData()

    try:
        with open(LEADERBOARD_FILE, encoding="utf-8") as f:
            raw = json.load(f)
        # 验证结构，兜底缺失的难度键
        data = _defaultData()
        for diff in DIFFICULTY_ORDER:
            if diff in raw and isinstance(raw[diff], list):
                data[diff] = raw[diff]
        return data
    except Exception:
        # 数据损坏：回退到空榜
        return _defaultData()


def saveLeaderboard(data: dict[str, list[EntryType]]) -> None:
    """
    将排行榜数据写入文件（先写临时文件再覆盖，降低损坏风险）。

    Args:
        data: 排行榜数据字典
    """
    os.makedirs(DATA_DIR, exist_ok=True)
    tmpFile = LEADERBOARD_FILE + ".tmp"
    try:
        content = json.dumps(data, ensure_ascii=False, indent=2)
        with open(tmpFile, "w", encoding="utf-8") as f:
            f.write(content)
        # 原子替换
        if os.path.exists(LEADERBOARD_FILE):
            os.replace(tmpFile, LEADERBOARD_FILE)
        else:
            os.rename(tmpFile, LEADERBOARD_FILE)
    except Exception as e:
        print(f"排行榜保存失败: {e}")
        if os.path.exists(tmpFile):
            try:
                os.remove(tmpFile)
            except Exception:
                pass


def _sortEntries(entries: list[EntryType]) -> list[EntryType]:
    """
    按规则排序：分数降序 → 用时升序 → 时间戳升序（先达成者优先）
    """
    return sorted(
        entries,
        key=lambda e: (-e["score"], e["elapsed"], e["timestamp"]),
    )


def addEntry(
    nickname: str,
    score: int,
    difficulty: str,
    elapsed: float,
) -> dict[str, list[EntryType]]:
    """
    添加一条成绩记录并保存。

    Args:
        nickname: 玩家昵称
        score: 分数
        difficulty: 难度键
        elapsed: 局内时长（秒）

    Returns:
        Dict: 更新后的排行榜数据
    """
    data = loadLeaderboard()
    entry: EntryType = {
        "nickname": nickname.strip()[:NICKNAME_MAX_LEN],
        "score": max(0, score),
        "difficulty": difficulty,
        "elapsed": round(elapsed, 2),
        "timestamp": time.time(),
    }
    data[difficulty].append(entry)
    data[difficulty] = _sortEntries(data[difficulty])[:LEADERBOARD_MAX_ENTRIES]
    saveLeaderboard(data)
    return data


def getEntries(difficulty: str) -> list[EntryType]:
    """
    查询指定难度的排行榜条目。

    Args:
        difficulty: 难度键

    Returns:
        List[EntryType]: 已排序的成绩列表
    """
    data = loadLeaderboard()
    return data.get(difficulty, [])


def clearLeaderboard(difficulty: str | None = None) -> None:
    """
    清空排行榜。

    Args:
        difficulty: 指定难度则只清空该档，None 则清空全部
    """
    data = loadLeaderboard()
    if difficulty:
        data[difficulty] = []
    else:
        data = _defaultData()
    saveLeaderboard(data)


def validateNickname(nickname: str) -> str | None:
    """
    校验昵称合法性。

    Returns:
        str: 错误提示（None 表示合法）
    """
    stripped = nickname.strip()
    if len(stripped) < NICKNAME_MIN_LEN:
        return "昵称不能为空"
    if len(stripped) > NICKNAME_MAX_LEN:
        return f"昵称最多 {NICKNAME_MAX_LEN} 个字符"
    return None
