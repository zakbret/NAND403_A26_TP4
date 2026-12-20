import maya.cmds as cmds

def snap_object(obj, target):
    #create an empty group named with the object
    group = cmds.group(empty=True, name=obj + "_snap_grp")

    #place the group where the object is
    position = cmds.xform(obj, query=True, translation=True, worldSpace=True)
    cmds.xform(group, translation=position, worldSpace=True)

    #put the object in the group
    cmds.parent(obj, group)
    #put the object on the group, so offset 0 and rotation 0 = the surface
    cmds.setAttr(obj + ".translate", 0, 0, 0)
    cmds.setAttr(obj + ".rotate", 0, 0, 0)

    #the group stay snapped on the target
    cmds.geometryConstraint(target, group)

    #select the group so it can be moved right away
    cmds.select(group)

    return group, obj

def set_offset(obj, value):
    #move the object along the surface normal (local Y of the group)
    cmds.setAttr(obj + ".translateY", value)

def set_rotation(obj, value):
    #spin the object around the surface normal
    cmds.setAttr(obj + ".rotateY", value)

def set_scale(obj, value):
    #uniform scale on the 3 axes
    cmds.setAttr(obj + ".scale", value, value, value)

def set_orient(group, target, follow_surface):
    #find the normal constraint of the group (list with one item)
    constraints = cmds.listRelatives(group, type="normalConstraint")

    #if the box is checked and there is no constraints, then create it
    if follow_surface and not constraints:
        cmds.normalConstraint(target, group, aimVector=(0, 1, 0), upVector=(0, 0, 1))

    #if the box is not checked and there is constraints, then delete it and set the rotation to 0
    if not follow_surface and constraints:
        cmds.delete(constraints)
        cmds.setAttr(group + ".rotate", 0, 0, 0)

#take all the meshes
def get_meshes():
    meshes = []
    for shape in cmds.ls(type="mesh"):
        meshes.append(cmds.listRelatives(shape, parent=True)[0])
    return meshes

#if the selection is empty return None, then the validator shows the error message
def get_selected_object():
    selection = cmds.ls(selection=True)
    if not selection:
        return None
    return selection[0]

def set_parent(group, target, parented):
    #find the parent of the group
    current_parent = cmds.listRelatives(group, parent=True)

    #if the box is checked and there is not parents, then put the group under the target 
    if parented and not current_parent:
        group = cmds.parent(group, target)[0]

    #if the box is not checked and there is a parents, then put the group at the root
    if not parented and current_parent:
        group = cmds.parent(group, world=True)[0]

    return group

def get_snap_group(obj):
    #the selection is the snap group itself
    if obj.endswith("_snap_grp"):
        return obj

    #the selection is the object inside the group, so we check its parent
    parent_list = cmds.listRelatives(obj, parent=True)
    if not parent_list:
        return None
    if parent_list[0].endswith("_snap_grp"):
        group = parent_list[0]
        return group
    else:
        return None

def get_snapped_object(group):
    #remove _snap_grp at the end of the group name to get the object name
    obj = group.removesuffix("_snap_grp")
    return obj

def get_snapped_target(group):
    #look the geometry constraint to see which target it use
    target = cmds.geometryConstraint(group, query=True, targetList=True)
    return target[0]

def get_offset(obj):
    offset = cmds.getAttr(obj + ".translateY")
    return offset

def get_rotation(obj):
    rotation = cmds.getAttr(obj + ".rotateY")
    return rotation

def get_scale(obj):
    scale = cmds.getAttr(obj + ".scaleY")
    return scale

def detach_object(group, obj):
    #take the object out of the group
    obj = cmds.parent(obj, world=True)[0]
    #delete the group, everything else is deleted with it
    cmds.delete(group)
    return obj