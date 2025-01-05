"""
场景状态枚举

定义游戏中所有可能存在的页面状态。
"""

from enum import Enum, auto


class GameState(Enum):
    """游戏全局状态枚举"""

    MENU = auto()  # 主菜单
    DIFFICULTY_SELECT = auto()  # 难度选择
    PLAYING = auto()  # 游戏中
    PAUSED = auto()  # 暂停
    GAME_OVER = auto()  # 结算/游戏结束
    LEADERBOARD = auto()  # 排行榜
    SETTINGS = auto()  # 设置
