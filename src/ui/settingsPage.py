"""
设置页面

提供默认难度选择功能。
"""

import pygame

from src.states.gameState import GameState
from src.ui.widgets import Button, Label
from src.utils.constants import (
    COLOR_BG,
    COLOR_TEXT_ACCENT,
    COLOR_TEXT_PRIMARY,
    COLOR_TEXT_SECONDARY,
    DIFFICULTY_CONFIG,
    DIFFICULTY_ORDER,
    FONT_SIZE_LARGE,
    FONT_SIZE_MEDIUM,
    FONT_SIZE_SMALL,
    WINDOW_WIDTH,
)


class SettingsPage:
    """设置页面"""

    def __init__(self, currentDifficulty: str = "normal") -> None:
        self._defaultDifficulty = currentDifficulty
        cx = WINDOW_WIDTH // 2
        btnW, btnH = 180, 46

        # 默认难度选择
        self._diffButtons = []
        for i, diff in enumerate(DIFFICULTY_ORDER):
            label = DIFFICULTY_CONFIG[diff]["label"]
            x = cx - 300 + i * 210
            btn = Button(
                pygame.Rect(x, 260, btnW, btnH),
                label,
                active=(diff == self._defaultDifficulty),
            )
            self._diffButtons.append((diff, btn))

        self._btnBack = Button(pygame.Rect(cx - 100, 460, 200, 50), "返回")

    def _updateActive(self) -> None:
        for diff, btn in self._diffButtons:
            btn.active = diff == self._defaultDifficulty

    def handleEvent(self, event: pygame.event.Event):
        """Returns: GameState.MENU | False"""
        for diff, btn in self._diffButtons:
            if btn.handleEvent(event):
                self._defaultDifficulty = diff
                self._updateActive()
                return False

        if self._btnBack.handleEvent(event):
            return GameState.MENU

        return False

    @property
    def defaultDifficulty(self) -> str:
        return self._defaultDifficulty

    def draw(self, surface: pygame.Surface) -> None:
        surface.fill(COLOR_BG)

        Label.renderText(
            surface,
            "设置",
            (WINDOW_WIDTH // 2, 80),
            fontSize=FONT_SIZE_LARGE,
            color=COLOR_TEXT_ACCENT,
            bold=True,
            anchor="center",
        )

        Label.renderText(
            surface,
            "默认难度",
            (WINDOW_WIDTH // 2, 210),
            fontSize=FONT_SIZE_MEDIUM,
            color=COLOR_TEXT_PRIMARY,
            anchor="center",
        )

        for _, btn in self._diffButtons:
            btn.draw(surface)

        Label.renderText(
            surface,
            f"当前默认：{DIFFICULTY_CONFIG[self._defaultDifficulty]['label']}",
            (WINDOW_WIDTH // 2, 330),
            fontSize=FONT_SIZE_SMALL,
            color=COLOR_TEXT_SECONDARY,
            anchor="center",
        )

        self._btnBack.draw(surface)
