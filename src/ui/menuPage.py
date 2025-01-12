"""
主菜单页面
"""

import pygame

from src.states.gameState import GameState
from src.ui.widgets import Button, Label
from src.utils.constants import (
    COLOR_BG,
    COLOR_TEXT_ACCENT,
    COLOR_TEXT_SECONDARY,
    FONT_SIZE_LARGE,
    FONT_SIZE_SMALL,
    WINDOW_WIDTH,
)


class MenuPage:
    """主菜单页面"""

    def __init__(self) -> None:
        cx = WINDOW_WIDTH // 2
        btnW, btnH = 240, 50
        startY = 260

        self._buttons = [
            Button(pygame.Rect(cx - btnW // 2, startY, btnW, btnH), "开始游戏"),
            Button(pygame.Rect(cx - btnW // 2, startY + 70, btnW, btnH), "排行榜"),
            Button(pygame.Rect(cx - btnW // 2, startY + 140, btnW, btnH), "设置"),
            Button(pygame.Rect(cx - btnW // 2, startY + 210, btnW, btnH), "退出"),
        ]
        self._actions = [
            GameState.DIFFICULTY_SELECT,
            GameState.LEADERBOARD,
            GameState.SETTINGS,
            None,  # None 表示退出
        ]

    def handleEvent(self, event: pygame.event.Event) -> GameState | None:
        """
        Returns:
            GameState: 需要切换的目标状态，None 表示退出游戏，未触发则返回 False
        """
        for btn, action in zip(self._buttons, self._actions):
            if btn.handleEvent(event):
                return action  # action=None 时也返回，由调用方判断
        return False  # 未触发任何按钮

    def draw(self, surface: pygame.Surface) -> None:
        surface.fill(COLOR_BG)

        # 标题
        Label.renderText(
            surface,
            "贪吃蛇",
            (WINDOW_WIDTH // 2, 100),
            fontSize=FONT_SIZE_LARGE,
            color=COLOR_TEXT_ACCENT,
            bold=True,
            anchor="center",
        )
        Label.renderText(
            surface,
            "GreedySnake",
            (WINDOW_WIDTH // 2, 155),
            fontSize=FONT_SIZE_SMALL,
            color=COLOR_TEXT_SECONDARY,
            anchor="center",
        )

        for btn in self._buttons:
            btn.draw(surface)
