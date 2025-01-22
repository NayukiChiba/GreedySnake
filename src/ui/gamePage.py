"""
游戏页面

负责渲染游戏区域（网格、蛇、食物、障碍）和 HUD（分数、时长）。
"""

import pygame

from src.core.direction import Direction
from src.core.session import Session
from src.states.gameState import GameState
from src.ui.widgets import Label
from src.utils.constants import (
    CELL_SIZE,
    COLOR_BG,
    COLOR_FOOD_BONUS,
    COLOR_FOOD_BORDER,
    COLOR_FOOD_NORMAL,
    COLOR_GRID_BG,
    COLOR_GRID_LINE,
    COLOR_OBSTACLE,
    COLOR_OBSTACLE_BORDER,
    COLOR_SNAKE_BODY,
    COLOR_SNAKE_BORDER,
    COLOR_SNAKE_HEAD,
    COLOR_TEXT_ACCENT,
    COLOR_TEXT_PRIMARY,
    COLOR_TEXT_SECONDARY,
    COLOR_TEXT_WARNING,
    DIFFICULTY_CONFIG,
    FONT_SIZE_MEDIUM,
    FONT_SIZE_SMALL,
    FONT_SIZE_TINY,
    GRID_COLS,
    GRID_OFFSET_X,
    GRID_OFFSET_Y,
    GRID_ROWS,
    WINDOW_WIDTH,
)

# 游戏区域像素大小
GRID_PX_W = GRID_COLS * CELL_SIZE
GRID_PX_H = GRID_ROWS * CELL_SIZE

# 方向键映射
KEY_DIRECTION = {
    pygame.K_UP: Direction.UP,
    pygame.K_w: Direction.UP,
    pygame.K_DOWN: Direction.DOWN,
    pygame.K_s: Direction.DOWN,
    pygame.K_LEFT: Direction.LEFT,
    pygame.K_a: Direction.LEFT,
    pygame.K_RIGHT: Direction.RIGHT,
    pygame.K_d: Direction.RIGHT,
}


def _cellRect(x: int, y: int) -> pygame.Rect:
    """将网格坐标转换为屏幕像素 Rect"""
    return pygame.Rect(
        GRID_OFFSET_X + x * CELL_SIZE,
        GRID_OFFSET_Y + y * CELL_SIZE,
        CELL_SIZE,
        CELL_SIZE,
    )


class GamePage:
    """游戏页面"""

    def __init__(self, difficulty: str = "normal") -> None:
        self.difficulty = difficulty
        self.session = Session(difficulty)
        self._paused = False
        # True 时等待玩家按方向键后再开始移动
        self._waitingForInput: bool = True

    def restart(self, difficulty: str | None = None) -> None:
        """重新开始游戏"""
        if difficulty:
            self.difficulty = difficulty
        self.session = Session(self.difficulty)
        self._paused = False
        self._waitingForInput = True

    def resume(self) -> None:
        """从暂停恢复，等待玩家按方向键后再继续移动"""
        self._paused = False
        self._waitingForInput = True

    def handleEvent(self, event: pygame.event.Event):
        """
        Returns:
            GameState.PAUSED | GameState.GAME_OVER | False
        """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE or event.key == pygame.K_p:
                self._paused = True
                return GameState.PAUSED

            direction = KEY_DIRECTION.get(event.key)
            if direction:
                self._waitingForInput = False  # 有方向输入，解除等待
                self.session.setDirection(direction)

        return False

    def update(self, dt: float):
        """推进游戏逻辑"""
        if self._paused or self._waitingForInput:
            return False
        self.session.update(dt)
        if not self.session.isAlive:
            return GameState.GAME_OVER
        return False

    def draw(self, surface: pygame.Surface) -> None:
        surface.fill(COLOR_BG)
        self._drawGrid(surface)
        self._drawObstacles(surface)
        self._drawFood(surface)
        self._drawSnake(surface)
        self._drawHUD(surface)
        if self._waitingForInput:
            self._drawWaitingHint(surface)

    # ── 内部绘制方法 ──────────────────────────────────────────────────────────

    def _drawGrid(self, surface: pygame.Surface) -> None:
        """绘制游戏区背景和网格线"""
        gridRect = pygame.Rect(GRID_OFFSET_X, GRID_OFFSET_Y, GRID_PX_W, GRID_PX_H)
        pygame.draw.rect(surface, COLOR_GRID_BG, gridRect)

        # 竖线
        for col in range(GRID_COLS + 1):
            x = GRID_OFFSET_X + col * CELL_SIZE
            pygame.draw.line(
                surface,
                COLOR_GRID_LINE,
                (x, GRID_OFFSET_Y),
                (x, GRID_OFFSET_Y + GRID_PX_H),
            )
        # 横线
        for row in range(GRID_ROWS + 1):
            y = GRID_OFFSET_Y + row * CELL_SIZE
            pygame.draw.line(
                surface,
                COLOR_GRID_LINE,
                (GRID_OFFSET_X, y),
                (GRID_OFFSET_X + GRID_PX_W, y),
            )

    def _drawObstacles(self, surface: pygame.Surface) -> None:
        for ox, oy in self.session.obstacles:
            rect = _cellRect(ox, oy)
            inner = rect.inflate(-2, -2)
            pygame.draw.rect(surface, COLOR_OBSTACLE, inner, border_radius=2)
            pygame.draw.rect(
                surface, COLOR_OBSTACLE_BORDER, inner, width=1, border_radius=2
            )

    def _drawFood(self, surface: pygame.Surface) -> None:
        food = self.session.food
        rect = _cellRect(food.x, food.y)
        inner = rect.inflate(-4, -4)
        color = COLOR_FOOD_BONUS if food.is_bonus else COLOR_FOOD_NORMAL
        pygame.draw.rect(surface, color, inner, border_radius=3)
        pygame.draw.rect(surface, COLOR_FOOD_BORDER, inner, width=1, border_radius=3)

    def _drawSnake(self, surface: pygame.Surface) -> None:
        positions = self.session.snake.positions
        for i, (sx, sy) in enumerate(positions):
            rect = _cellRect(sx, sy)
            inner = rect.inflate(-2, -2)
            color = COLOR_SNAKE_HEAD if i == 0 else COLOR_SNAKE_BODY
            pygame.draw.rect(surface, color, inner, border_radius=3)
            pygame.draw.rect(
                surface, COLOR_SNAKE_BORDER, inner, width=1, border_radius=3
            )

    def _drawWaitingHint(self, surface: pygame.Surface) -> None:
        """等待玩家输入时在游戏区中央显示提示"""
        hintY = GRID_OFFSET_Y + GRID_PX_H // 2 - 12
        Label.renderText(
            surface,
            "按 WASD / 方向键 开始",
            (GRID_OFFSET_X + GRID_PX_W // 2, hintY),
            fontSize=FONT_SIZE_SMALL,
            color=COLOR_TEXT_WARNING,
            anchor="center",
        )

    def _drawHUD(self, surface: pygame.Surface) -> None:
        """绘制顶部信息栏"""
        cfg = DIFFICULTY_CONFIG[self.difficulty]

        # 分数
        Label.renderText(
            surface,
            f"分数: {self.session.score}",
            (GRID_OFFSET_X, 20),
            fontSize=FONT_SIZE_MEDIUM,
            color=COLOR_TEXT_ACCENT,
            bold=True,
        )

        # 难度
        Label.renderText(
            surface,
            f"难度: {cfg['label']}",
            (WINDOW_WIDTH // 2, 20),
            fontSize=FONT_SIZE_SMALL,
            color=COLOR_TEXT_SECONDARY,
            anchor="center",
        )

        # 时长
        elapsed = int(self.session.elapsed)
        m, s = divmod(elapsed, 60)
        Label.renderText(
            surface,
            f"{m:02d}:{s:02d}",
            (GRID_OFFSET_X + GRID_PX_W, 20),
            fontSize=FONT_SIZE_SMALL,
            color=COLOR_TEXT_PRIMARY,
            anchor="topright",
        )

        # 暂停提示
        Label.renderText(
            surface,
            "ESC 暂停",
            (GRID_OFFSET_X + GRID_PX_W, GRID_OFFSET_Y + GRID_PX_H + 10),
            fontSize=FONT_SIZE_TINY,
            color=COLOR_TEXT_SECONDARY,
            anchor="topright",
        )
