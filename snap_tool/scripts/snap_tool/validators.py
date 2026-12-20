import maya.cmds as cmds

#return an error message depending on the cause
def check_snap(obj, target):
    #if there is no object selected
    if obj is None:
        return "Select an object to snap"
    #if there is no mesh in the scene
    if not target:
        return "There is no target mesh in the scene"
    #if the target was deleted or no longer exist
    if not cmds.objExists(target):
        return "The target no longer exists"
    #if the target and the selected object are the same (we cannot snap an object on itself)
    if obj == target:
        return "An object can't be snapped onto itself"
    #if it's already snapped
    if is_already_snapped(obj):
        return "This object is already snapped"


def is_already_snapped(obj):
    #if the object selected is the group, we can already verify it ends with _snap_grp it means it is already snapped so we finish the function here
    if obj.endswith("_snap_grp"):
        return True

    #select the parents list of the object selected (return a list but in this case we only need the first member of the list)
    parent_list = cmds.listRelatives(obj, parent=True)
    #if there is no parents it means there is no groups it means not already snapped, so the function end returning fase
    if not parent_list:
        return False
    #take the firs item of the list and if it ends with _snap_grp, end the function and return true
    if parent_list[0].endswith("_snap_grp"):
        return True
    else:
        return False

#if the snapped object was deleted or no longer exist
def check_snapped_object(obj):
    if not cmds.objExists(obj):
        return "The snapped object no longer exists"

#verification before the reset and the detach
def can_reset_or_detach(obj):
    if obj is None:
        return "Select a snapped object"

    if not is_already_snapped(obj):
        return "this object is not snapped"