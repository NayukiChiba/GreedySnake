"""
难度选择页面
"""

import pygame

from src.states.gameState import GameState
from src.ui.widgets import Button, Label
from src.utils.constants import (
    COLOR_BG,
    COLOR_TEXT_ACCENT,
    COLOR_TEXT_SECONDARY,
    DIFFICULTY_CONFIG,
    DIFFICULTY_ORDER,
    FONT_SIZE_LARGE,
    FONT_SIZE_MEDIUM,
    FONT_SIZE_SMALL,
    WINDOW_WIDTH,
)


class DifficultyPage:
    """难度选择页面"""

    def __init__(self, currentDifficulty: str = "normal") -> None:
        self._selected = currentDifficulty
        cx = WINDOW_WIDTH // 2
        btnW, btnH = 200, 50

        # 三档难度按钮
        self._diffButtons: list[tuple[str, Button]] = []
        for i, diff in enumerate(DIFFICULTY_ORDER):
            label = DIFFICULTY_CONFIG[diff]["label"]
            x = cx - 330 + i * 220
            btn = Button(
                pygame.Rect(x, 250, btnW, btnH),
                label,
                active=(diff == self._selected),
            )
            self._diffButtons.append((diff, btn))

        # 确认 / 返回
        self._btnStart = Button(
            pygame.Rect(cx - 120, 460, 240, 55), "开始游戏", fontSize=FONT_SIZE_MEDIUM
        )
        self._btnBack = Button(pygame.Rect(cx - 120, 530, 240, 45), "返回")

    def _updateActive(self) -> None:
        for diff, btn in self._diffButtons:
            btn.active = diff == self._selected

    def handleEvent(self, event: pygame.event.Event):
        """
        Returns:
            ("start", difficulty) | GameState.MENU | False
        """
        for diff, btn in self._diffButtons:
            if btn.handleEvent(event):
                self._selected = diff
                self._updateActive()
                return False

        if self._btnStart.handleEvent(event):
            return ("start", self._selected)

        if self._btnBack.handleEvent(event):
            return GameState.MENU

        return False

    def draw(self, surface: pygame.Surface) -> None:
        surface.fill(COLOR_BG)

        Label.renderText(
            surface,
            "选择难度",
            (WINDOW_WIDTH // 2, 100),
            fontSize=FONT_SIZE_LARGE,
            color=COLOR_TEXT_ACCENT,
            bold=True,
            anchor="center",
        )

        # 各难度说明
        for i, diff in enumerate(DIFFICULTY_ORDER):
            cfg = DIFFICULTY_CONFIG[diff]
            cx = WINDOW_WIDTH // 2 - 330 + i * 220 + 100
            # 按钮
            _, btn = self._diffButtons[i]
            btn.draw(surface)

            # 说明文字
            descLines = [
                f"速度：{cfg['speed']} 步/秒",
                f"障碍：{cfg['obstacles']} 个",
                f"穿墙：{'是' if cfg['wall_pass'] else '否'}",
                f"倍率：×{cfg['score_multiplier']}",
            ]
            for j, line in enumerate(descLines):
                color = (
                    COLOR_TEXT_ACCENT
                    if diff == self._selected
                    else COLOR_TEXT_SECONDARY
                )
                Label.renderText(
                    surface,
                    line,
                    (cx, 320 + j * 24),
                    fontSize=FONT_SIZE_SMALL,
                    color=color,
                    anchor="center",
                )

        self._btnStart.draw(surface)
        self._btnBack.draw(surface)
