import unreal

def create_hang_bar():
    package_path = "/Game/Blueprints"
    bp_name = "BP_HangBar"
    full_path = f"{package_path}/{bp_name}"

    editor_asset = unreal.get_editor_subsystem(unreal.EditorAssetSubsystem)
    if not editor_asset.does_directory_exist(package_path):
        editor_asset.make_directory(package_path)

    if not editor_asset.does_asset_exist(full_path):
        factory = unreal.BlueprintFactory()
        factory.set_editor_property("parent_class", unreal.Actor)
        bp = unreal.AssetToolsHelpers.get_asset_tools().create_asset(bp_name, package_path, unreal.Blueprint, factory)
        if bp:
            subsystem = unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
            root_handles = subsystem.k2_gather_subobject_data_for_blueprint(bp)
            if root_handles:
                parent_handle = root_handles[0]
                # Add HangTrigger (BoxComponent)
                box_params = unreal.AddNewSubobjectParams(
                    parent_handle=parent_handle,
                    new_class=unreal.BoxComponent,
                    blueprint_context=bp
                )
                box_handle, fail_reason = subsystem.add_new_subobject(box_params)
                if not fail_reason:
                    subsystem.rename_subobject(box_handle, "HangTrigger")

                # Add HangPoint (ArrowComponent)
                arrow_params = unreal.AddNewSubobjectParams(
                    parent_handle=parent_handle,
                    new_class=unreal.ArrowComponent,
                    blueprint_context=bp
                )
                arrow_handle, arrow_fail = subsystem.add_new_subobject(arrow_params)
                if not arrow_fail:
                    subsystem.rename_subobject(arrow_handle, "HangPoint")

            unreal.EditorAssetLibrary.save_loaded_asset(bp)
            print(f"SUCCESS: Created and saved {full_path}")
    else:
        print(f"EXISTS: Asset {full_path} already exists")

if __name__ == "__main__":
    create_hang_bar()
