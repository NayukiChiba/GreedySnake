"""
全局常量配置

包含窗口尺寸、颜色、帧率、网格参数、难度配置等所有常量。
所有颜色均为 RGB 元组，无需外部资源文件。
"""

import os

# ── 路径 ──────────────────────────────────────────────────────────────────────
PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)
DATA_DIR = os.path.join(PROJECT_ROOT, "data")

# ── 窗口 ──────────────────────────────────────────────────────────────────────
WINDOW_TITLE = "贪吃蛇"
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
FPS = 60

# ── 网格 ──────────────────────────────────────────────────────────────────────
CELL_SIZE = 20  # 每格像素大小
GRID_COLS = 30  # 游戏区域列数
GRID_ROWS = 25  # 游戏区域行数
GRID_OFFSET_X = 50  # 游戏区域左边距
GRID_OFFSET_Y = 60  # 游戏区域上边距

# ── 颜色 ──────────────────────────────────────────────────────────────────────
COLOR_BG = (18, 18, 18)  # 整体背景
COLOR_GRID_BG = (25, 25, 35)  # 游戏区域背景
COLOR_GRID_LINE = (35, 35, 50)  # 网格线

COLOR_SNAKE_HEAD = (100, 220, 100)  # 蛇头
COLOR_SNAKE_BODY = (60, 180, 60)  # 蛇身
COLOR_SNAKE_BORDER = (30, 120, 30)  # 蛇身描边

COLOR_FOOD_NORMAL = (220, 80, 80)  # 普通食物
COLOR_FOOD_BONUS = (255, 200, 50)  # 高分食物
COLOR_FOOD_BORDER = (160, 40, 40)  # 食物描边

COLOR_OBSTACLE = (100, 100, 120)  # 障碍物
COLOR_OBSTACLE_BORDER = (70, 70, 90)

COLOR_TEXT_PRIMARY = (230, 230, 230)  # 主文本
COLOR_TEXT_SECONDARY = (160, 160, 180)  # 次要文本
COLOR_TEXT_ACCENT = (100, 220, 100)  # 强调文本（绿色）
COLOR_TEXT_WARNING = (220, 180, 60)  # 警告/高亮
COLOR_TEXT_DANGER = (220, 80, 80)  # 危险/错误

COLOR_BTN_NORMAL = (50, 50, 70)  # 按钮默认背景
COLOR_BTN_HOVER = (70, 70, 100)  # 按钮悬停背景
COLOR_BTN_ACTIVE = (40, 160, 80)  # 按钮激活/选中背景
COLOR_BTN_BORDER = (90, 90, 120)  # 按钮描边
COLOR_BTN_TEXT = (230, 230, 230)  # 按钮文字

COLOR_INPUT_BG = (35, 35, 50)  # 输入框背景
COLOR_INPUT_BORDER = (90, 90, 130)  # 输入框描边（非激活）
COLOR_INPUT_BORDER_ACTIVE = (100, 200, 100)  # 输入框激活描边
COLOR_CURSOR = (200, 200, 200)  # 光标颜色

COLOR_OVERLAY = (0, 0, 0, 180)  # 半透明遮罩（RGBA）
COLOR_PANEL = (30, 30, 45)  # 面板背景

COLOR_GOLD = (255, 215, 0)
COLOR_SILVER = (192, 192, 192)
COLOR_BRONZE = (205, 127, 50)

# ── 难度配置 ──────────────────────────────────────────────────────────────────
DIFFICULTY_CONFIG = {
    "easy": {
        "label": "简单",
        "speed": 6,  # 每秒步数
        "obstacles": 0,  # 障碍数量
        "wall_pass": True,  # 允许穿墙
        "bonus_food_chance": 0.15,  # 高分食物出现概率
        "score_multiplier": 1.0,
    },
    "normal": {
        "label": "普通",
        "speed": 10,
        "obstacles": 8,
        "wall_pass": False,
        "bonus_food_chance": 0.25,
        "score_multiplier": 1.5,
    },
    "hard": {
        "label": "困难",
        "speed": 16,
        "obstacles": 18,
        "wall_pass": False,
        "bonus_food_chance": 0.35,
        "score_multiplier": 2.5,
    },
}

DIFFICULTY_ORDER = ["easy", "normal", "hard"]

# ── 食物分值 ──────────────────────────────────────────────────────────────────
FOOD_SCORE_NORMAL = 10
FOOD_SCORE_BONUS = 30

# ── 排行榜 ──────────────────────────────────────────────────────────────────
LEADERBOARD_MAX_ENTRIES = 10  # 每档难度保留前 N 名
LEADERBOARD_FILE = os.path.join(DATA_DIR, "leaderboard.json")
NICKNAME_MAX_LEN = 12
NICKNAME_MIN_LEN = 1

# ── 字体大小 ──────────────────────────────────────────────────────────────────
FONT_SIZE_LARGE = 42
FONT_SIZE_MEDIUM = 28
FONT_SIZE_SMALL = 20
FONT_SIZE_TINY = 16

# ── 动画 ──────────────────────────────────────────────────────────────────────
BLINK_INTERVAL = 500  # 光标闪烁间隔（毫秒）
