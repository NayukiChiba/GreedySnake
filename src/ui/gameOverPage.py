"""
结算页面

展示当局分数、时长、食物数量，并提供昵称输入提交排行榜。
"""

import pygame

from src.services import leaderboard
from src.states.gameState import GameState
from src.ui.widgets import Button, Label, TextInput
from src.utils.constants import (
    COLOR_BG,
    COLOR_GOLD,
    COLOR_TEXT_ACCENT,
    COLOR_TEXT_DANGER,
    COLOR_TEXT_PRIMARY,
    COLOR_TEXT_SECONDARY,
    DIFFICULTY_CONFIG,
    FONT_SIZE_LARGE,
    FONT_SIZE_MEDIUM,
    FONT_SIZE_SMALL,
    WINDOW_WIDTH,
)


class GameOverPage:
    """结算页面"""

    def __init__(
        self,
        score: int,
        elapsed: float,
        foodEaten: int,
        difficulty: str,
    ) -> None:
        self.score = score
        self.elapsed = elapsed
        self.foodEaten = foodEaten
        self.difficulty = difficulty

        self._submitted = False
        self._submitMsg: str | None = None

        cx = WINDOW_WIDTH // 2

        # 昵称输入框
        self._input = TextInput(
            pygame.Rect(cx - 150, 275, 300, 40),
            placeholder="输入昵称",
        )

        # 四个按钮统一宽高，均匀排列，确保全部在窗口内
        self._btnSubmit = Button(pygame.Rect(cx - 120, 323, 240, 44), "提交成绩")
        self._btnLeaderboard = Button(pygame.Rect(cx - 120, 375, 240, 44), "查看排行榜")
        self._btnRestart = Button(pygame.Rect(cx - 120, 427, 240, 44), "再来一局")
        self._btnMenu = Button(pygame.Rect(cx - 120, 479, 240, 44), "返回主菜单")

    def handleEvent(self, event: pygame.event.Event):
        """
        Returns:
            "restart" | GameState.LEADERBOARD | GameState.MENU | False
        """
        self._input.handleEvent(event)

        if self._btnSubmit.handleEvent(event):
            self._trySubmit()
            return False

        if self._btnLeaderboard.handleEvent(event):
            return GameState.LEADERBOARD

        if self._btnRestart.handleEvent(event):
            return "restart"

        if self._btnMenu.handleEvent(event):
            return GameState.MENU

        return False

    def _trySubmit(self) -> None:
        """校验并提交成绩"""
        if self._submitted:
            return
        err = leaderboard.validateNickname(self._input.text)
        if err:
            self._input.error = err
            return
        leaderboard.addEntry(
            nickname=self._input.text,
            score=self.score,
            difficulty=self.difficulty,
            elapsed=self.elapsed,
        )
        self._submitted = True
        self._submitMsg = "成绩已提交！"

    def draw(self, surface: pygame.Surface) -> None:
        surface.fill(COLOR_BG)

        # 标题
        Label.renderText(
            surface,
            "游戏结束",
            (WINDOW_WIDTH // 2, 60),
            fontSize=FONT_SIZE_LARGE,
            color=COLOR_TEXT_DANGER,
            bold=True,
            anchor="center",
        )

        # 难度标签
        Label.renderText(
            surface,
            f"难度：{DIFFICULTY_CONFIG[self.difficulty]['label']}",
            (WINDOW_WIDTH // 2, 120),
            fontSize=FONT_SIZE_SMALL,
            color=COLOR_TEXT_SECONDARY,
            anchor="center",
        )

        # 三项数据
        m, s = divmod(int(self.elapsed), 60)
        stats = [
            ("得分", str(self.score), COLOR_GOLD),
            ("时长", f"{m:02d}:{s:02d}", COLOR_TEXT_PRIMARY),
            ("食物", str(self.foodEaten), COLOR_TEXT_ACCENT),
        ]
        for i, (label, value, color) in enumerate(stats):
            x = WINDOW_WIDTH // 2 - 180 + i * 180
            Label.renderText(
                surface,
                label,
                (x, 175),
                FONT_SIZE_SMALL,
                COLOR_TEXT_SECONDARY,
                anchor="center",
            )
            Label.renderText(
                surface,
                value,
                (x, 205),
                FONT_SIZE_MEDIUM,
                color,
                bold=True,
                anchor="center",
            )

        # 提交区
        if not self._submitted:
            Label.renderText(
                surface,
                "输入昵称保存成绩：",
                (WINDOW_WIDTH // 2, 250),
                FONT_SIZE_SMALL,
                COLOR_TEXT_PRIMARY,
                anchor="center",
            )
            self._input.draw(surface)
            self._btnSubmit.draw(surface)
        else:
            Label.renderText(
                surface,
                self._submitMsg or "",
                (WINDOW_WIDTH // 2, 340),
                FONT_SIZE_MEDIUM,
                COLOR_TEXT_ACCENT,
                anchor="center",
            )

        self._btnLeaderboard.draw(surface)
        self._btnRestart.draw(surface)
        self._btnMenu.draw(surface)
