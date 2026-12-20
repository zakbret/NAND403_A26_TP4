import maya.OpenMayaUI as omui
import maya.cmds as cmds
from shiboken6 import wrapInstance
from PySide6.QtCore import Qt

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QComboBox, QPushButton,
    QFormLayout, QDoubleSpinBox, QSlider,
    QCheckBox, QMessageBox)

#import and reload the other scripts so there is no old version
import importlib
from . import snapper
importlib.reload(snapper)
from . import validators
importlib.reload(validators)
from . import live_change
importlib.reload(live_change)


def maya_main_window():
    pointer = omui.MQtUtil.mainWindow()
    return wrapInstance(int(pointer), QWidget)


class SnapToolWindow(QWidget):
    def __init__(self):
        super().__init__(maya_main_window())
        self.setWindowFlags(Qt.Window)
        self.setWindowTitle("Snap Tool")
        self.group = None
        self.retaking_control = False
        self.obj = None
        self.target = None
        self.build_ui()
        self.job_ids = live_change.start_job(self.refresh_scene)
        self.refresh_targets()

    #create the ui with all the options and buttons
    def build_ui(self):
        main_layout = QVBoxLayout(self)

        #target
        target_layout = QHBoxLayout()
        target_layout.addWidget(QLabel("Target:"))
        self.target_combo = QComboBox()
        target_layout.addWidget(self.target_combo)
        main_layout.addLayout(target_layout)

        form = QFormLayout()
        main_layout.addLayout(form)

        #offset
        self.offset_spin = QDoubleSpinBox()
        self.offset_spin.setRange(-10, 10)
        self.offset_spin.setSingleStep(0.1)
        self.offset_spin.valueChanged.connect(self.on_offset_changed)
        form.addRow("Offset:", self.offset_spin)

        #rotation
        self.rotation_slider = QSlider(Qt.Horizontal)
        self.rotation_slider.setRange(-180, 180)
        self.rotation_slider.valueChanged.connect(self.on_rotation_changed)
        self.rotation_slider.sliderPressed.connect(lambda: cmds.undoInfo(openChunk=True))
        self.rotation_slider.sliderReleased.connect(lambda: cmds.undoInfo(closeChunk=True))

        self.rotation_label = QLabel(str(self.rotation_slider.value()))
        self.rotation_label.setFixedWidth(35)

        rotation_row = QHBoxLayout()
        rotation_row.addWidget(self.rotation_slider)
        rotation_row.addWidget(self.rotation_label)
        form.addRow("Rotation:", rotation_row)

        #scale
        self.scale_spin = QDoubleSpinBox()
        self.scale_spin.setRange(0.01, 100)
        self.scale_spin.setSingleStep(0.1)
        self.scale_spin.setValue(1)
        self.scale_spin.valueChanged.connect(self.on_scale_changed)
        form.addRow("Scale:", self.scale_spin)

        #follow surface
        self.orient_check = QCheckBox("Follow surface")
        self.orient_check.setChecked(True)
        self.orient_check.toggled.connect(self.on_orient_changed)
        form.addRow(self.orient_check)

        #parent to target
        self.parent_check = QCheckBox("Parent to target")
        self.parent_check.toggled.connect(self.on_parent_changed)
        form.addRow(self.parent_check)

        #snap button
        self.snap_button = QPushButton("Snap selected")
        self.snap_button.clicked.connect(self.on_snap)
        main_layout.addWidget(self.snap_button)

        #reset button
        self.reset_button = QPushButton("Reset selected")
        self.reset_button.clicked.connect(self.on_reset)
        main_layout.addWidget(self.reset_button)

        #detach button
        self.detach_button = QPushButton("Detach selected")
        self.detach_button.clicked.connect(self.on_detach)
        main_layout.addWidget(self.detach_button)

    def refresh_targets(self):
        #refill the dropdown with every mesh, but keep the current choice
        current = self.target_combo.currentText()
        self.target_combo.clear()
        self.target_combo.addItems(snapper.get_meshes())
        self.target_combo.setCurrentText(current)

    def on_snap(self):
        obj = snapper.get_selected_object()
        target_validator = self.target_combo.currentText()

        #stop with a message if the snap is not valid
        error = validators.check_snap(obj, target_validator)
        if error:
            QMessageBox.warning(self, "Snap Tool", error)
            return

        #snap the object and apply the setting, reverse with only one ctrlz
        cmds.undoInfo(openChunk=True)
        try:
            self.target = target_validator
            self.group, self.obj = snapper.snap_object(obj, target_validator)
            self.apply_settings()
        finally:
            cmds.undoInfo(closeChunk=True)

    #update the offset
    def on_offset_changed(self, value):
        if not self.has_valid_object():
            return
        snapper.set_offset(self.obj, value)

    #update the rotation
    def on_rotation_changed(self, value):
        self.rotation_label.setText(str(value))
        if not self.has_valid_object():
            return
        snapper.set_rotation(self.obj, value)

    #update the scale
    def on_scale_changed(self, value):
        if not self.has_valid_object():
            return
        snapper.set_scale(self.obj, value)

    #update the follow surface
    def on_orient_changed(self, checked):
        if not self.has_valid_object():
            return

        #revers in one shot with ctrlz
        cmds.undoInfo(openChunk=True)
        try:
            snapper.set_orient(self.group, self.target, checked)
        finally:
            cmds.undoInfo(closeChunk=True)

    #apply all the updates
    def apply_settings(self):
        snapper.set_offset(self.obj, self.offset_spin.value())
        snapper.set_rotation(self.obj, self.rotation_slider.value())
        snapper.set_scale(self.obj, self.scale_spin.value())
        snapper.set_orient(self.group, self.target, self.orient_check.isChecked())
        self.group = snapper.set_parent(self.group, self.target, self.parent_check.isChecked())

    #check if there is a valid object with validators function
    def has_valid_object(self):
        if self.retaking_control:
            return False

        if self.obj is None:
            return False

        error = validators.check_snapped_object(self.obj)
        if error:
            QMessageBox.warning(self, "Snap Tool", error)
            return False
        return True

    #close the jobs
    def closeEvent(self, event):
        live_change.kill_job(self.job_ids)
        super().closeEvent(event)


    #update the parent to target
    def on_parent_changed(self, checked):
        if not self.has_valid_object():
            return
        #revers in one shot with ctrlz
        cmds.undoInfo(openChunk=True)
        try:
            self.group = snapper.set_parent(self.group, self.target, checked)
        finally:
            cmds.undoInfo(closeChunk=True)

    #put the offset, rotation and scale of the selected object back to default
    def on_reset(self):
        selection = snapper.get_selected_object()

        error = validators.can_reset_or_detach(selection)
        if error:
            QMessageBox.warning(self, "Snap Tool", error)
            return

        grp = snapper.get_snap_group(selection)
        obj = snapper.get_snapped_object(grp)

        #revers in one shot with ctrlz
        cmds.undoInfo(openChunk=True)
        try:
            snapper.set_offset(obj, 0)
            snapper.set_rotation(obj, 0)
            snapper.set_scale(obj, 1)
        finally:
            cmds.undoInfo(closeChunk=True)
            #update the window so it shows the new values
            self.retake_control()

    #take the selected object out of its group, it stays where it is
    def on_detach(self):
        selection = snapper.get_selected_object()

        error = validators.can_reset_or_detach(selection)
        if error:
            QMessageBox.warning(self, "Snap Tool", error)
            return

        grp = snapper.get_snap_group(selection)
        obj = snapper.get_snapped_object(grp)

        #revers in one shot with ctrlz
        cmds.undoInfo(openChunk=True)
        try:
            #if the sliders control this object, stop controlling it
            if obj == self.obj:
                self.obj = None
            snapper.detach_object(grp, obj)
        finally:
            cmds.undoInfo(closeChunk=True)

    #take control of the selected snapped object and show its values in the window
    def retake_control(self):
        selection = snapper.get_selected_object()
        if not selection:
            return

        group = snapper.get_snap_group(selection)
        if not group:
            return
        obj = snapper.get_snapped_object(group)
        target = snapper.get_snapped_target(group)

        self.group = group
        self.obj = obj
        self.target = target

        #retaking control is true so the widgets don't apply the values again
        self.retaking_control = True
        self.target_combo.setCurrentText(target)
        self.offset_spin.setValue(snapper.get_offset(obj))
        self.rotation_slider.setValue(int(snapper.get_rotation(obj)))
        self.scale_spin.setValue(snapper.get_scale(obj))
        self.retaking_control = False

    #called by the script jobs when the scene changes
    def refresh_scene(self):
        self.refresh_targets()
        self.retake_control()

