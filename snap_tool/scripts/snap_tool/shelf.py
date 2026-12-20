from maya import cmds
from maya import mel


def create_shelf():
    shelf_name = "SnapTool"
    top_shelf = mel.eval("$tmp = $gShelfTopLevel")

    if cmds.shelfLayout(shelf_name, exists=True):
        buttons = cmds.shelfLayout(shelf_name, query=True, childArray=True) or []
        for button in buttons:
            cmds.deleteUI(button)
    else:
        cmds.shelfLayout(shelf_name, parent=top_shelf)

    cmds.shelfButton(
        parent=shelf_name,
        label="Snap Tool",
        annotation="Open Snap Tool",
        image1="snap_tool.png",
        imageOverlayLabel="Snap Tool",
        command="import snap_tool.main; snap_tool.main.show_tool()",
        sourceType="python",
    )