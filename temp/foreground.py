# import win32gui
# import win32con


# def foreground_window(hwnd, title):
#     name = win32gui.GetWindowText(hwnd)
#     if name.find(title) >= 0:
#         win32gui.SetWindowPos(
#             hwnd,
#             win32con.HWND_TOPMOST,
#             0,
#             0,
#             0,
#             0,
#             win32con.SWP_NOMOVE | win32con.SWP_NOSIZE,
#         )
#         return False

import time
import win32gui
import win32con

SWP_FLAGS = win32con.SWP_NOMOVE | win32con.SWP_NOSIZE
HWND_TOPMOST = win32con.HWND_TOPMOST


def _set_topmost(hwnd: int) -> None:
    win32gui.SetWindowPos(hwnd, HWND_TOPMOST, 0, 0, 0, 0, SWP_FLAGS)


def _find_hwnd_by_partial_title(part: str) -> int | None:
    found = {"hwnd": None}

    def enum_handler(hwnd, _):
        title = win32gui.GetWindowText(hwnd)
        if part and part in title:
            found["hwnd"] = hwnd
            return False
        return True

    win32gui.EnumWindows(enum_handler, None)
    return found["hwnd"]


def keep_topmost_when_not_minimized(
    title_substring: str, interval: float = 0.5
) -> None:
    while True:
        hwnd = _find_hwnd_by_partial_title(title_substring)
        if hwnd and win32gui.IsWindowVisible(hwnd):
            _set_topmost(hwnd)
        time.sleep(interval)
