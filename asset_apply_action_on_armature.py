bl_info = {
    "name": "External Action Loader",
    "author": "Mrt-2833",
    "version": (1, 3),
    "blender": (4, 0, 0),
    "location": "Asset Browser > Right-Click Menu & Side Panel",
    "description": "Appends and assigns external Action assets to the active Armature in one click",
    "category": "Animation",
}

import bpy


class ASSET_OT_apply_external_action(bpy.types.Operator):
    bl_idname = "asset.apply_external_action"
    bl_label = "Apply Action to Armature"
    bl_description = "Append the selected Action asset from the external library and assign it to the active Armature"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        return (
            context.active_object is not None
            and context.active_object.type == 'ARMATURE'
            and getattr(context, "asset", None) is not None
            and context.asset.id_type == 'ACTION'
        )

    def execute(self, context):
        arm = context.active_object
        asset = context.asset
        filepath = asset.full_library_path
        action_name = asset.name

        if not filepath:
            if action_name in bpy.data.actions:
                action = bpy.data.actions[action_name]
            else:
                self.report({'WARNING'}, f"Action '{action_name}' not found in current file")
                return {'CANCELLED'}
        else:
            if action_name not in bpy.data.actions:
                with bpy.data.libraries.load(filepath, link=False) as (data_from, data_to):
                    if action_name in data_from.actions:
                        data_to.actions = [action_name]
            action = bpy.data.actions.get(action_name)

            # Clear asset status in the working file to keep 'Current File' clean
            if action and action.asset_data:
                action.asset_clear()

        if not action:
            self.report({'ERROR'}, f"Failed to load action '{action_name}'")
            return {'CANCELLED'}

        if not arm.animation_data:
            arm.animation_data_create()
        arm.animation_data.action = action

        self.report({'INFO'}, f"Applied '{action_name}' to '{arm.name}'")
        return {'FINISHED'}


class ASSET_PT_apply_action_top(bpy.types.Panel):
    bl_label = ""
    bl_space_type = 'FILE_BROWSER'
    bl_region_type = 'TOOL_PROPS'
    bl_options = {'HIDE_HEADER'}
    bl_order = 0

    @classmethod
    def poll(cls, context):
        return (
            getattr(context.space_data, "browse_mode", "") == 'ASSETS'
            and getattr(context, "asset", None) is not None
            and context.asset.id_type == 'ACTION'
        )

    def draw(self, context):
        row = self.layout.row()
        row.scale_y = 1.4
        row.operator("asset.apply_external_action", text="Apply Action", icon='ACTION')


def draw_context_menu(self, context):
    if getattr(context, "asset", None) is not None and context.asset.id_type == 'ACTION':
        self.layout.separator()
        self.layout.operator("asset.apply_external_action", icon='ACTION')


def register():
    bpy.utils.register_class(ASSET_OT_apply_external_action)
    bpy.utils.register_class(ASSET_PT_apply_action_top)
    bpy.types.ASSETBROWSER_MT_context_menu.append(draw_context_menu)


def unregister():
    bpy.types.ASSETBROWSER_MT_context_menu.remove(draw_context_menu)
    bpy.utils.unregister_class(ASSET_PT_apply_action_top)
    bpy.utils.unregister_class(ASSET_OT_apply_external_action)


if __name__ == "__main__":
    register()
