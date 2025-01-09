"""
游戏会话（Session）

封装单局游戏的完整状态：蛇、食物、障碍、分数、时长。
提供 update() 方法驱动每一步逻辑。
"""

import random
import time

from src.core.direction import Direction
from src.core.food import Food, spawnFood
from src.core.snake import Snake
from src.utils.constants import (
    DIFFICULTY_CONFIG,
    GRID_COLS,
    GRID_ROWS,
)


class Session:
    """单局游戏会话"""

    def __init__(self, difficulty: str = "normal") -> None:
        self.difficulty = difficulty
        self._config = DIFFICULTY_CONFIG[difficulty]

        # 初始化蛇（从网格中央偏左开始）
        startX = GRID_COLS // 2
        startY = GRID_ROWS // 2
        self.snake = Snake(startX, startY)

        # 障碍物
        self.obstacles: list[tuple[int, int]] = []
        self._generateObstacles()

        # 食物
        self.food: Food = self._newFood()

        # 计分
        self.score: int = 0
        self.foodEaten: int = 0
        self.multiplier: float = self._config["score_multiplier"]

        # 计时
        self._startTime: float = time.time()
        self.elapsed: float = 0.0  # 秒

        # 状态
        self.alive: bool = True

        # 移动节拍控制：累积时间（秒）
        self._stepInterval: float = 1.0 / self._config["speed"]
        self._accum: float = 0.0

    # ── 初始化辅助 ────────────────────────────────────────────────────────────

    def _generateObstacles(self) -> None:
        """随机生成障碍，避开蛇体初始位置"""
        count = self._config["obstacles"]
        occupied = set(self.snake.positions)
        # 给蛇留出安全半径（中央区域不生成障碍）
        safeZone = {
            (x, y)
            for x in range(GRID_COLS // 2 - 4, GRID_COLS // 2 + 5)
            for y in range(GRID_ROWS // 2 - 3, GRID_ROWS // 2 + 4)
        }
        candidates = [
            (x, y)
            for x in range(GRID_COLS)
            for y in range(GRID_ROWS)
            if (x, y) not in occupied and (x, y) not in safeZone
        ]
        random.shuffle(candidates)
        self.obstacles = candidates[:count]

    def _newFood(self) -> Food:
        """在非占用格生成新食物"""
        occupied = self.snake.positions + self.obstacles
        return spawnFood(occupied, self._config["bonus_food_chance"])

    # ── 对外接口 ──────────────────────────────────────────────────────────────

    def setDirection(self, direction: Direction) -> None:
        """传递方向输入给蛇"""
        if self.alive:
            self.snake.setDirection(direction)

    def update(self, dt: float) -> None:
        """
        推进游戏逻辑

        Args:
            dt: 距上一帧的时间间隔（秒）
        """
        if not self.alive:
            return

        self.elapsed = time.time() - self._startTime
        self._accum += dt

        # 未到移动节拍，不推进
        if self._accum < self._stepInterval:
            return
        self._accum -= self._stepInterval

        # 移动
        survived = self.snake.move(wallPass=self._config["wall_pass"])
        if not survived:
            self.alive = False
            return

        # 碰障碍
        if self.snake.collidesWithObstacle(self.obstacles):
            self.alive = False
            return

        # 吃食物
        if self.snake.head == self.food.pos:
            self.snake.grow()
            self.score += int(self.food.score * self.multiplier)
            self.foodEaten += 1
            self.food = self._newFood()

    @property
    def isAlive(self) -> bool:
        return self.alive
