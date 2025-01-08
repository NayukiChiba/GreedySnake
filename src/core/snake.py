"""
蛇实体

管理蛇的身体位置、方向、移动、进食和碰撞判定。
"""

from collections import deque

from src.core.direction import Direction
from src.utils.constants import GRID_COLS, GRID_ROWS


class Snake:
    """蛇实体"""

    def __init__(self, startX: int, startY: int) -> None:
        # body 头在前，尾在后
        self.body: deque[tuple[int, int]] = deque(
            [(startX, startY), (startX - 1, startY), (startX - 2, startY)]
        )
        self.direction: Direction = Direction.RIGHT
        # 缓冲下一帧要执行的方向（防止单帧多次反向）
        self._nextDirection: Direction = Direction.RIGHT
        # 本帧是否吃到食物（需要增长）
        self._grow: bool = False

    # ── 属性 ──────────────────────────────────────────────────────────────────

    @property
    def head(self) -> tuple[int, int]:
        return self.body[0]

    @property
    def positions(self) -> list[tuple[int, int]]:
        return list(self.body)

    @property
    def length(self) -> int:
        return len(self.body)

    # ── 控制 ──────────────────────────────────────────────────────────────────

    def setDirection(self, newDir: Direction) -> None:
        """
        设置下一步方向，忽略反向输入。
        同一帧内只有第一次有效（防止两次输入穿透自身）。
        """
        if newDir != self._nextDirection.opposite():
            self._nextDirection = newDir

    # ── 逻辑更新 ──────────────────────────────────────────────────────────────

    def move(self, wallPass: bool = False) -> bool:
        """
        执行一步移动。

        Args:
            wallPass: 是否允许穿墙（到达边界时从对侧出现）

        Returns:
            bool: 移动后是否存活（False 表示撞墙或撞自身）
        """
        self.direction = self._nextDirection
        dx, dy = self.direction.value
        headX, headY = self.head
        newX = headX + dx
        newY = headY + dy

        if wallPass:
            newX %= GRID_COLS
            newY %= GRID_ROWS
        else:
            # 撞墙判定
            if not (0 <= newX < GRID_COLS and 0 <= newY < GRID_ROWS):
                return False

        newHead = (newX, newY)

        # 撞自身判定（不包含尾巴，因为尾巴本帧会移走——除非吃食物）
        bodyWithoutTail = list(self.body)[:-1] if not self._grow else list(self.body)
        if newHead in bodyWithoutTail:
            return False

        # 执行移动
        self.body.appendleft(newHead)
        if self._grow:
            self._grow = False  # 消耗增长标记，不移除尾巴
        else:
            self.body.pop()

        return True

    def grow(self) -> None:
        """标记下一步移动时增长蛇身"""
        self._grow = True

    def collidesWithObstacle(self, obstacles: list[tuple[int, int]]) -> bool:
        """检查蛇头是否碰到障碍物"""
        return self.head in obstacles

    def reset(self, startX: int, startY: int) -> None:
        """重置蛇到初始状态"""
        self.body = deque(
            [(startX, startY), (startX - 1, startY), (startX - 2, startY)]
        )
        self.direction = Direction.RIGHT
        self._nextDirection = Direction.RIGHT
        self._grow = False
