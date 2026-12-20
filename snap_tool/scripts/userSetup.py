from maya import cmds

def _init_snap_tool():
    from snap_tool import shelf
    shelf.create_shelf()

if not cmds.about(batch=True):
    cmds.evalDeferred(_init_snap_tool)