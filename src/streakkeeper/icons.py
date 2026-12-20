from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon, QPainter, QPixmap
from PySide6.QtSvg import QSvgRenderer


LOGO = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
  <defs>
    <linearGradient id="heat" x1="0" y1="0" x2="0.35" y2="1">
      <stop stop-color="#ffca60"/>
      <stop offset="1" stop-color="#ff592c"/>
    </linearGradient>
  </defs>
  <path fill="url(#heat)" d="M14 1C15 8 4 11 4 19a12 12 0 0 0 24 0c0-4-2-8-5-10
    0 3-1 5-3 6C22 9 19 4 14 1Z"/>
  <path d="m11 20 3.5 3.5 7-7" fill="none" stroke="#29180f" stroke-width="3.2"
    stroke-linejoin="round" stroke-linecap="round"/>
</svg>
"""

NAV_PATHS = {
    "overview": "M3 3h7v7H3z M14 3h7v7h-7z M3 14h7v7H3z M14 14h7v7h-7z",
    "music": "M13 16a5 5 0 1 1-5-5 M13 16V3h2q1 5 6 5v3q-5 0-8-3",
    "study": "M2 5q5-2 10 1 5-3 10-1v14q-5-2-10 1-5-3-10-1z M12 6v14",
    "history": "M3 5v5h5 M3 10a9 9 0 1 1 2 8 M12 7v5l3 2",
    "settings": "M3 7h4m6 0h8 M3 17h9m6 0h3 M7 7a3 3 0 1 0 6 0 3 3 0 1 0-6 0 M12 17a3 3 0 1 0 6 0 3 3 0 1 0-6 0",
}


def render(svg, size):
    pixmap = QPixmap(size, size)
    pixmap.fill(Qt.GlobalColor.transparent)
    with QPainter(pixmap) as painter:
        QSvgRenderer(svg.encode()).render(painter)
    return pixmap


def app_icon():
    icon = QIcon()
    for size in (16, 20, 24, 32, 48, 64, 128, 256):
        icon.addPixmap(render(LOGO, size))
    return icon


def navigation_icon(name):
    icon = QIcon()
    for state, color in ((QIcon.State.Off, "#b8c2d2"), (QIcon.State.On, "#ff995c")):
        svg = f"""
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">
          <path d="{NAV_PATHS[name]}" fill="none" stroke="{color}" stroke-width="1.8"
            stroke-linejoin="round" stroke-linecap="round"/>
        </svg>
        """
        for size in (18, 36):
            icon.addPixmap(render(svg, size), QIcon.Mode.Normal, state)
    return icon
