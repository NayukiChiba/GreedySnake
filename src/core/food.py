"""
食物实体

管理食物坐标、类型（普通/高分）和分值。
"""

import random
from dataclasses import dataclass

from src.utils.constants import (
    FOOD_SCORE_BONUS,
    FOOD_SCORE_NORMAL,
    GRID_COLS,
    GRID_ROWS,
)


@dataclass
class Food:
    """食物实体"""

    x: int
    y: int
    is_bonus: bool = False  # True 表示高分食物

    @property
    def score(self) -> int:
        return FOOD_SCORE_BONUS if self.is_bonus else FOOD_SCORE_NORMAL

    @property
    def pos(self) -> tuple[int, int]:
        return (self.x, self.y)


def spawnFood(
    occupied: list[tuple[int, int]],
    bonus_chance: float = 0.2,
) -> Food:
    """
    在空格上随机生成一个食物

    Args:
        occupied: 已被占用的格子坐标列表（蛇身 + 障碍）
        bonus_chance: 高分食物出现概率 [0, 1]

    Returns:
        Food: 新食物对象
    """
    occupiedSet = set(occupied)
    # 收集所有空格
    available = [
        (x, y)
        for x in range(GRID_COLS)
        for y in range(GRID_ROWS)
        if (x, y) not in occupiedSet
    ]

    if not available:
        # 极少数情况：无空格，回退到随机位置
        x, y = random.randrange(GRID_COLS), random.randrange(GRID_ROWS)
    else:
        x, y = random.choice(available)

    isBonus = random.random() < bonus_chance
    return Food(x=x, y=y, is_bonus=isBonus)
