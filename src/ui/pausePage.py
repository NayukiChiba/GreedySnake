"""
暂停页面（叠加半透明遮罩）
"""

import pygame

from src.states.gameState import GameState
from src.ui.widgets import Button, Label
from src.utils.constants import (
    COLOR_PANEL,
    COLOR_TEXT_ACCENT,
    FONT_SIZE_LARGE,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
)


class PausePage:
    """暂停覆盖层"""

    def __init__(self) -> None:
        cx = WINDOW_WIDTH // 2
        btnW, btnH = 220, 50

        self._btnResume = Button(
            pygame.Rect(cx - btnW // 2, 280, btnW, btnH), "继续游戏"
        )
        self._btnRestart = Button(
            pygame.Rect(cx - btnW // 2, 350, btnW, btnH), "重新开始"
        )
        self._btnMenu = Button(
            pygame.Rect(cx - btnW // 2, 420, btnW, btnH), "返回主菜单"
        )

        # 半透明遮罩 Surface
        self._overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        self._overlay.fill((0, 0, 0, 160))

    def handleEvent(self, event: pygame.event.Event):
        """
        Returns:
            "resume" | "restart" | GameState.MENU | False
        """
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_ESCAPE, pygame.K_p):
            return "resume"

        if self._btnResume.handleEvent(event):
            return "resume"
        if self._btnRestart.handleEvent(event):
            return "restart"
        if self._btnMenu.handleEvent(event):
            return GameState.MENU

        return False

    def draw(self, surface: pygame.Surface) -> None:
        # 遮罩
        surface.blit(self._overlay, (0, 0))

        # 面板
        panelRect = pygame.Rect(WINDOW_WIDTH // 2 - 150, 210, 300, 290)
        pygame.draw.rect(surface, COLOR_PANEL, panelRect, border_radius=10)

        Label.renderText(
            surface,
            "已暂停",
            (WINDOW_WIDTH // 2, 240),
            fontSize=FONT_SIZE_LARGE,
            color=COLOR_TEXT_ACCENT,
            bold=True,
            anchor="center",
        )

        self._btnResume.draw(surface)
        self._btnRestart.draw(surface)
        self._btnMenu.draw(surface)
