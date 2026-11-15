import unreal

def create_qte_widget():
    package_path = "/Game/UI"
    asset_name = "WBP_CircularQTE"
    full_path = f"{package_path}/{asset_name}"

    editor_asset = unreal.get_editor_subsystem(unreal.EditorAssetSubsystem)

    if not editor_asset.does_directory_exist(package_path):
        editor_asset.make_directory(package_path)

    if not editor_asset.does_asset_exist(full_path):
        factory = unreal.WidgetBlueprintFactory()
        factory.set_editor_property("parent_class", unreal.UserWidget)
        bp = unreal.AssetToolsHelpers.get_asset_tools().create_asset(asset_name, package_path, unreal.WidgetBlueprint, factory)
        if bp:
            unreal.EditorAssetLibrary.save_loaded_asset(bp)
            print(f"SUCCESS: Created and saved {full_path}")
    else:
        print(f"EXISTS: Asset {full_path} already exists")

if __name__ == "__main__":
    create_qte_widget()
