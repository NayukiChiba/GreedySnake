"""
排行榜页面
"""

import pygame

from src.services import leaderboard
from src.states.gameState import GameState
from src.ui.widgets import Button, Label
from src.utils.constants import (
    COLOR_BG,
    COLOR_BRONZE,
    COLOR_GOLD,
    COLOR_SILVER,
    COLOR_TEXT_ACCENT,
    COLOR_TEXT_DANGER,
    COLOR_TEXT_PRIMARY,
    COLOR_TEXT_SECONDARY,
    COLOR_TEXT_WARNING,
    DIFFICULTY_CONFIG,
    DIFFICULTY_ORDER,
    FONT_SIZE_LARGE,
    FONT_SIZE_MEDIUM,
    FONT_SIZE_SMALL,
    FONT_SIZE_TINY,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
)

# 名次颜色
RANK_COLORS = [COLOR_GOLD, COLOR_SILVER, COLOR_BRONZE]


class LeaderboardPage:
    """排行榜页面"""

    def __init__(self, selectedDifficulty: str = "normal") -> None:
        self._selected = selectedDifficulty
        self._confirmClear = False  # 二次确认清空标记
        self._refreshData()

        cx = WINDOW_WIDTH // 2
        btnW, btnH = 160, 40

        # 难度切换按钮
        self._diffButtons = []
        for i, diff in enumerate(DIFFICULTY_ORDER):
            label = DIFFICULTY_CONFIG[diff]["label"]
            x = cx - 260 + i * 195
            btn = Button(
                pygame.Rect(x, 110, btnW, btnH),
                label,
                active=(diff == self._selected),
            )
            self._diffButtons.append((diff, btn))

        # 底部操作
        self._btnClear = Button(
            pygame.Rect(cx - 230, WINDOW_HEIGHT - 55, 160, 40), "清空榜单"
        )
        self._btnConfirm = Button(
            pygame.Rect(cx - 60, WINDOW_HEIGHT - 55, 120, 40), "确认清空"
        )
        self._btnCancel = Button(
            pygame.Rect(cx + 70, WINDOW_HEIGHT - 55, 100, 40), "取消"
        )
        self._btnBack = Button(
            pygame.Rect(cx + 90, WINDOW_HEIGHT - 55, 140, 40), "返回"
        )

    def _refreshData(self) -> None:
        self._entries = leaderboard.getEntries(self._selected)

    def _updateActive(self) -> None:
        for diff, btn in self._diffButtons:
            btn.active = diff == self._selected

    def handleEvent(self, event: pygame.event.Event):
        """Returns: GameState.MENU | False"""
        # 难度切换
        for diff, btn in self._diffButtons:
            if btn.handleEvent(event):
                self._selected = diff
                self._updateActive()
                self._refreshData()
                self._confirmClear = False
                return False

        if not self._confirmClear:
            if self._btnClear.handleEvent(event):
                self._confirmClear = True
                return False
            if self._btnBack.handleEvent(event):
                return GameState.MENU
        else:
            if self._btnConfirm.handleEvent(event):
                leaderboard.clearLeaderboard(self._selected)
                self._refreshData()
                self._confirmClear = False
                return False
            if self._btnCancel.handleEvent(event):
                self._confirmClear = False
                return False

        return False

    def draw(self, surface: pygame.Surface) -> None:
        surface.fill(COLOR_BG)

        Label.renderText(
            surface,
            "排行榜",
            (WINDOW_WIDTH // 2, 55),
            fontSize=FONT_SIZE_LARGE,
            color=COLOR_TEXT_ACCENT,
            bold=True,
            anchor="center",
        )

        # 难度切换
        for _, btn in self._diffButtons:
            btn.draw(surface)

        # 表头
        headerY = 165
        cols = [120, 300, 460, 580, 680]
        headers = ["名次", "昵称", "分数", "时长", "难度"]
        for x, h in zip(cols, headers):
            Label.renderText(
                surface,
                h,
                (x, headerY),
                FONT_SIZE_TINY,
                COLOR_TEXT_SECONDARY,
                anchor="center",
            )

        # 分隔线
        pygame.draw.line(
            surface,
            (60, 60, 80),
            (80, headerY + 22),
            (WINDOW_WIDTH - 80, headerY + 22),
        )

        # 条目
        if not self._entries:
            Label.renderText(
                surface,
                "暂无记录",
                (WINDOW_WIDTH // 2, 300),
                FONT_SIZE_MEDIUM,
                COLOR_TEXT_SECONDARY,
                anchor="center",
            )
        else:
            for idx, entry in enumerate(self._entries):
                y = 200 + idx * 36
                rankColor = RANK_COLORS[idx] if idx < 3 else COLOR_TEXT_PRIMARY

                # 高亮背景（前三名）
                if idx < 3:
                    hlRect = pygame.Rect(80, y - 4, WINDOW_WIDTH - 160, 30)
                    hlSurf = pygame.Surface(
                        (hlRect.width, hlRect.height), pygame.SRCALPHA
                    )
                    hlSurf.fill((*rankColor[:3], 20))
                    surface.blit(hlSurf, hlRect)

                m, s = divmod(int(entry["elapsed"]), 60)
                values = [
                    str(idx + 1),
                    entry["nickname"],
                    str(entry["score"]),
                    f"{m:02d}:{s:02d}",
                    DIFFICULTY_CONFIG[entry["difficulty"]]["label"],
                ]
                textColors = [
                    rankColor,
                    COLOR_TEXT_PRIMARY,
                    COLOR_TEXT_WARNING,
                    COLOR_TEXT_PRIMARY,
                    COLOR_TEXT_SECONDARY,
                ]
                for x, val, color in zip(cols, values, textColors):
                    Label.renderText(
                        surface, val, (x, y), FONT_SIZE_SMALL, color, anchor="center"
                    )

        # 底部按钮
        if not self._confirmClear:
            self._btnClear.draw(surface)
            self._btnBack.draw(surface)
        else:
            Label.renderText(
                surface,
                "确定清空此难度榜单？",
                (WINDOW_WIDTH // 2, WINDOW_HEIGHT - 90),
                FONT_SIZE_SMALL,
                COLOR_TEXT_DANGER,
                anchor="center",
            )
            self._btnConfirm.draw(surface)
            self._btnCancel.draw(surface)
