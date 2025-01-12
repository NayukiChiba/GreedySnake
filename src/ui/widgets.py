"""
UI 基础组件

包含 Button、TextInput、Label 等可复用控件。
所有绘制均使用 pygame 内置 API，不依赖外部资源。
"""

import pygame

from src.utils.constants import (
    BLINK_INTERVAL,
    COLOR_BTN_ACTIVE,
    COLOR_BTN_BORDER,
    COLOR_BTN_HOVER,
    COLOR_BTN_NORMAL,
    COLOR_BTN_TEXT,
    COLOR_CURSOR,
    COLOR_INPUT_BG,
    COLOR_INPUT_BORDER,
    COLOR_INPUT_BORDER_ACTIVE,
    COLOR_TEXT_DANGER,
    COLOR_TEXT_PRIMARY,
    COLOR_TEXT_SECONDARY,
    FONT_SIZE_MEDIUM,
    FONT_SIZE_SMALL,
    NICKNAME_MAX_LEN,
)


def _getFont(size: int, bold: bool = False) -> pygame.font.Font:
    """获取系统字体，优先使用支持中文的字体"""
    for name in ["microsoftyahei", "simhei", "simsun", "arial"]:
        font = pygame.font.SysFont(name, size, bold=bold)
        if font:
            return font
    return pygame.font.SysFont(None, size, bold=bold)


class Button:
    """矩形按钮控件"""

    def __init__(
        self,
        rect: pygame.Rect,
        text: str,
        fontSize: int = FONT_SIZE_MEDIUM,
        active: bool = False,
    ) -> None:
        self.rect = rect
        self.text = text
        self.fontSize = fontSize
        self.active = active  # 是否为选中/激活状态
        self._hovered = False
        self._font = _getFont(fontSize)

    def handleEvent(self, event: pygame.event.Event) -> bool:
        """
        处理鼠标事件。

        Returns:
            bool: 是否被点击
        """
        if event.type == pygame.MOUSEMOTION:
            self._hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                return True
        return False

    def draw(self, surface: pygame.Surface) -> None:
        """绘制按钮"""
        # 背景
        if self.active:
            bgColor = COLOR_BTN_ACTIVE
        elif self._hovered:
            bgColor = COLOR_BTN_HOVER
        else:
            bgColor = COLOR_BTN_NORMAL

        pygame.draw.rect(surface, bgColor, self.rect, border_radius=6)
        pygame.draw.rect(surface, COLOR_BTN_BORDER, self.rect, width=1, border_radius=6)

        # 文字居中
        textSurf = self._font.render(self.text, True, COLOR_BTN_TEXT)
        textRect = textSurf.get_rect(center=self.rect.center)
        surface.blit(textSurf, textRect)


class TextInput:
    """单行文本输入框"""

    def __init__(
        self,
        rect: pygame.Rect,
        placeholder: str = "",
        maxLen: int = NICKNAME_MAX_LEN,
        fontSize: int = FONT_SIZE_SMALL,
    ) -> None:
        self.rect = rect
        self.placeholder = placeholder
        self.maxLen = maxLen
        self._font = _getFont(fontSize)
        self.text: str = ""
        self.focused: bool = False
        self._cursorVisible: bool = True
        self._lastBlink: int = 0
        self.error: str | None = None  # 校验错误信息

    def handleEvent(self, event: pygame.event.Event) -> None:
        """处理键盘和鼠标事件"""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self.focused = self.rect.collidepoint(event.pos)

        if not self.focused:
            return

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
                self.error = None
            elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                pass  # 由外层处理提交
            elif event.unicode and len(self.text) < self.maxLen:
                char = event.unicode
                # 过滤控制字符
                if char.isprintable():
                    self.text += char
                    self.error = None

    def draw(self, surface: pygame.Surface) -> None:
        """绘制输入框"""
        # 背景
        pygame.draw.rect(surface, COLOR_INPUT_BG, self.rect, border_radius=4)

        # 描边
        borderColor = COLOR_INPUT_BORDER_ACTIVE if self.focused else COLOR_INPUT_BORDER
        pygame.draw.rect(surface, borderColor, self.rect, width=1, border_radius=4)

        # 文字内容
        displayText = self.text if self.text else self.placeholder
        displayColor = COLOR_TEXT_PRIMARY if self.text else COLOR_TEXT_SECONDARY
        textSurf = self._font.render(displayText, True, displayColor)
        # 留出内边距
        textRect = textSurf.get_rect(midleft=(self.rect.left + 10, self.rect.centery))
        # 裁剪到输入框内
        surface.set_clip(self.rect.inflate(-4, -4))
        surface.blit(textSurf, textRect)
        surface.set_clip(None)

        # 光标
        if self.focused:
            now = pygame.time.get_ticks()
            if now - self._lastBlink >= BLINK_INTERVAL:
                self._cursorVisible = not self._cursorVisible
                self._lastBlink = now
            if self._cursorVisible:
                cursorX = textRect.right + 2 if self.text else self.rect.left + 10
                cursorX = min(cursorX, self.rect.right - 6)
                pygame.draw.line(
                    surface,
                    COLOR_CURSOR,
                    (cursorX, self.rect.top + 6),
                    (cursorX, self.rect.bottom - 6),
                    1,
                )

        # 错误信息
        if self.error:
            errFont = _getFont(14)
            errSurf = errFont.render(self.error, True, COLOR_TEXT_DANGER)
            surface.blit(errSurf, (self.rect.left, self.rect.bottom + 4))


class Label:
    """静态文本标签"""

    def __init__(
        self,
        text: str,
        pos: tuple[int, int],
        fontSize: int = FONT_SIZE_SMALL,
        color: tuple[int, int, int] = COLOR_TEXT_PRIMARY,
        bold: bool = False,
        anchor: str = "topleft",  # topleft | center | topright
    ) -> None:
        self.text = text
        self.pos = pos
        self.color = color
        self.anchor = anchor
        self._font = _getFont(fontSize, bold=bold)

    def draw(self, surface: pygame.Surface) -> None:
        surf = self._font.render(self.text, True, self.color)
        rect = surf.get_rect()
        setattr(rect, self.anchor, self.pos)
        surface.blit(surf, rect)

    @staticmethod
    def renderText(
        surface: pygame.Surface,
        text: str,
        pos: tuple[int, int],
        fontSize: int = FONT_SIZE_SMALL,
        color: tuple[int, int, int] = COLOR_TEXT_PRIMARY,
        bold: bool = False,
        anchor: str = "topleft",
    ) -> pygame.Rect:
        """一次性渲染文字，返回绘制区域"""
        font = _getFont(fontSize, bold=bold)
        surf = font.render(text, True, color)
        rect = surf.get_rect()
        setattr(rect, anchor, pos)
        surface.blit(surf, rect)
        return rect
