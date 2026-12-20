import importlib
from . import ui
#reload ui so Maya does not use an old version
importlib.reload(ui)


def show_tool():
    global snap_window
    try:
        snap_window.close()
    except Exception:
        pass
    snap_window = ui.SnapToolWindow()
    snap_window.show()