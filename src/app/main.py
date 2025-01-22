"""
应用程序主循环

负责初始化 pygame、管理状态机、分发事件、驱动帧更新与渲染。
"""

import sys

import pygame

from src.states.gameState import GameState
from src.ui.difficultyPage import DifficultyPage
from src.ui.gameOverPage import GameOverPage
from src.ui.gamePage import GamePage
from src.ui.leaderboardPage import LeaderboardPage
from src.ui.menuPage import MenuPage
from src.ui.pausePage import PausePage
from src.ui.settingsPage import SettingsPage
from src.utils.constants import FPS, WINDOW_HEIGHT, WINDOW_TITLE, WINDOW_WIDTH


class App:
    """应用程序主类，管理页面状态机与主循环"""

    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption(WINDOW_TITLE)
        self._screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self._clock = pygame.time.Clock()

        # 默认难度（可由设置页面修改）
        self._defaultDifficulty = "normal"

        # 初始化所有页面
        self._menuPage = MenuPage()
        self._difficultyPage = DifficultyPage(self._defaultDifficulty)
        self._gamePage: GamePage = GamePage(self._defaultDifficulty)
        self._pausePage = PausePage()
        self._gameOverPage: GameOverPage | None = None
        self._leaderboardPage = LeaderboardPage(self._defaultDifficulty)
        self._settingsPage = SettingsPage(self._defaultDifficulty)

        self._state = GameState.MENU

    # ── 状态切换 ──────────────────────────────────────────────────────────────

    def _switchTo(self, state: GameState) -> None:
        """执行状态切换，按需刷新页面数据"""
        self._state = state
        if state == GameState.LEADERBOARD:
            # 刷新排行榜页（保持当前难度筛选）
            self._leaderboardPage = LeaderboardPage(self._defaultDifficulty)
        elif state == GameState.MENU:
            pass  # 主菜单无状态，直接切换

    def _startGame(self, difficulty: str) -> None:
        """启动新一局游戏"""
        self._gamePage = GamePage(difficulty)
        self._state = GameState.PLAYING

    def _restartGame(self) -> None:
        """用相同难度重新开始"""
        self._gamePage.restart()
        self._state = GameState.PLAYING

    # ── 事件处理 ──────────────────────────────────────────────────────────────

    def _handleEvents(self) -> bool:
        """
        处理所有事件并分发给当前页面。

        Returns:
            bool: 是否应该退出程序
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return True
            if event.type == pygame.KEYDOWN and event.key == pygame.K_F4:
                mods = pygame.key.get_mods()
                if mods & pygame.KMOD_ALT:
                    return True

            result = self._dispatchEvent(event)
            if result is True:  # 明确返回 True 表示退出
                return True

        return False

    def _dispatchEvent(self, event: pygame.event.Event):
        """将事件分发给当前活跃页面"""
        state = self._state

        if state == GameState.MENU:
            result = self._menuPage.handleEvent(event)
            if result is False:
                return  # 未触发
            if result is None:
                return True  # 退出
            self._switchTo(result)

        elif state == GameState.DIFFICULTY_SELECT:
            result = self._difficultyPage.handleEvent(event)
            if result is False:
                return
            if isinstance(result, tuple) and result[0] == "start":
                self._startGame(result[1])
            elif isinstance(result, GameState):
                self._switchTo(result)

        elif state == GameState.PLAYING:
            result = self._gamePage.handleEvent(event)
            if isinstance(result, GameState):
                self._switchTo(result)

        elif state == GameState.PAUSED:
            result = self._pausePage.handleEvent(event)
            if result == "resume":
                # resume() 清除 _paused 并进入等待输入状态
                self._gamePage.resume()
                self._state = GameState.PLAYING
            elif result == "restart":
                self._restartGame()
            elif isinstance(result, GameState):
                self._switchTo(result)

        elif state == GameState.GAME_OVER:
            if self._gameOverPage:
                result = self._gameOverPage.handleEvent(event)
                if result == "restart":
                    self._restartGame()
                elif isinstance(result, GameState):
                    self._switchTo(result)

        elif state == GameState.LEADERBOARD:
            result = self._leaderboardPage.handleEvent(event)
            if isinstance(result, GameState):
                self._switchTo(result)

        elif state == GameState.SETTINGS:
            result = self._settingsPage.handleEvent(event)
            if isinstance(result, GameState):
                self._defaultDifficulty = self._settingsPage.defaultDifficulty
                self._switchTo(result)

    # ── 逻辑更新 ──────────────────────────────────────────────────────────────

    def _update(self, dt: float) -> None:
        """推进当前页面逻辑"""
        if self._state == GameState.PLAYING:
            result = self._gamePage.update(dt)
            if result == GameState.GAME_OVER:
                session = self._gamePage.session
                self._gameOverPage = GameOverPage(
                    score=session.score,
                    elapsed=session.elapsed,
                    foodEaten=session.foodEaten,
                    difficulty=self._gamePage.difficulty,
                )
                self._state = GameState.GAME_OVER

    # ── 渲染 ──────────────────────────────────────────────────────────────────

    def _draw(self) -> None:
        """渲染当前页面"""
        state = self._state

        if state == GameState.MENU:
            self._menuPage.draw(self._screen)

        elif state == GameState.DIFFICULTY_SELECT:
            self._difficultyPage.draw(self._screen)

        elif state == GameState.PLAYING:
            self._gamePage.draw(self._screen)

        elif state == GameState.PAUSED:
            # 先渲染游戏作为背景，再叠加暂停面板
            self._gamePage.draw(self._screen)
            self._pausePage.draw(self._screen)

        elif state == GameState.GAME_OVER:
            if self._gameOverPage:
                self._gameOverPage.draw(self._screen)

        elif state == GameState.LEADERBOARD:
            self._leaderboardPage.draw(self._screen)

        elif state == GameState.SETTINGS:
            self._settingsPage.draw(self._screen)

        pygame.display.flip()

    # ── 主循环 ────────────────────────────────────────────────────────────────

    def run(self) -> None:
        """启动主循环"""
        while True:
            dt = self._clock.tick(FPS) / 1000.0  # 转换为秒

            if self._handleEvents():
                break

            self._update(dt)
            self._draw()

        pygame.quit()
        sys.exit(0)


def main() -> None:
    app = App()
    app.run()


if __name__ == "__main__":
    main()
