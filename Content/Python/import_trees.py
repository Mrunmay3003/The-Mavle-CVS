import unreal
import os

scratch = r"C:\Users\shantanu\.gemini\antigravity\brain\622488a6-70a1-4c59-95bf-be075e645895\scratch\trees"

def import_file(file_path, dest_path, dest_name=None, is_fbx=False):
    task = unreal.AssetImportTask()
    task.filename = file_path
    task.destination_path = dest_path
    if dest_name:
        task.destination_name = dest_name
    task.replace_existing = True
    task.automated = True
    task.save = True

    if is_fbx:
        opts = unreal.FbxImportUI()
        opts.import_mesh = True
        opts.import_textures = False
        opts.import_materials = False
        opts.import_as_skeletal = False
        opts.static_mesh_import_data.combine_meshes = True
        opts.static_mesh_import_data.auto_generate_collision = True
        task.options = opts

    unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])
    if task.imported_object_paths:
        return unreal.load_object(None, task.imported_object_paths[0])
    return None

def make_material(mat_path, mat_name, base_tex, normal_tex=None, masked_alpha=False, two_sided=False):
    full = f"{mat_path}/{mat_name}"
    eas = unreal.get_editor_subsystem(unreal.EditorAssetSubsystem)
    if eas.does_asset_exist(full):
        mat = unreal.load_object(None, full)
    else:
        factory = unreal.MaterialFactoryNew()
        mat = unreal.AssetToolsHelpers.get_asset_tools().create_asset(mat_name, mat_path, unreal.Material, factory)

    if not mat:
        return None

    mel = unreal.MaterialEditingLibrary
    mel.delete_all_material_expressions(mat)

    if base_tex:
        tex_node = mel.create_material_expression(mat, unreal.MaterialExpressionTextureSample, -350, -100)
        tex_node.texture = base_tex
        mel.connect_material_property(tex_node, "RGB", unreal.MaterialProperty.MP_BASE_COLOR)
        if masked_alpha:
            mat.set_editor_property("blend_mode", unreal.BlendMode.BLEND_MASKED)
            mel.connect_material_property(tex_node, "A", unreal.MaterialProperty.MP_OPACITY_MASK)

    if two_sided:
        mat.set_editor_property("two_sided", True)

    if normal_tex:
        norm_node = mel.create_material_expression(mat, unreal.MaterialExpressionTextureSample, -350, 200)
        norm_node.texture = normal_tex
        norm_node.sampler_type = unreal.MaterialSamplerType.SAMPLER_TYPE_NORMAL
        mel.connect_material_property(norm_node, "RGB", unreal.MaterialProperty.MP_NORMAL)

    mel.recompile_material(mat)
    unreal.EditorAssetLibrary.save_loaded_asset(mat)
    return mat

def main():
    # 1. Neem Tree
    neem_dest = "/Game/Fab/NeemTree"
    neem_mesh = import_file(os.path.join(scratch, "neem", "source", "Tree.fbx"), neem_dest, "SM_NeemTree", is_fbx=True)
    neem_leaf_tex = import_file(os.path.join(scratch, "neem", "textures", "tree_dis.jpeg"), neem_dest, "T_NeemLeaf")
    neem_bark_tex = import_file(os.path.join(scratch, "neem", "textures", "TexturesCom_BarkDecidious0194_1_seamless_S.jpeg"), neem_dest, "T_NeemBark")

    m_neem_bark = make_material(neem_dest, "M_NeemBark", neem_bark_tex)
    m_neem_leaf = make_material(neem_dest, "M_NeemLeaf", neem_leaf_tex, two_sided=True)

    if neem_mesh:
        mats = neem_mesh.get_editor_property("static_materials")
        print(f"SM_NeemTree slots: {[str(m.material_slot_name) for m in mats]}")
        for i, m in enumerate(mats):
            sname = str(m.material_slot_name).lower()
            if "leaf" in sname or "foliage" in sname or "branch" in sname or i == 1:
                neem_mesh.set_material(i, m_neem_leaf)
            else:
                neem_mesh.set_material(i, m_neem_bark)
        unreal.EditorAssetLibrary.save_loaded_asset(neem_mesh)

    # 2. Super Tree
    super_dest = "/Game/Fab/SuperTree"
    super_mesh = import_file(os.path.join(scratch, "super", "Super Tree Model", "Model", "SM_SuperTree.fbx"), super_dest, "SM_SuperTree", is_fbx=True)
    super_leaf_tex = import_file(os.path.join(scratch, "super", "Super Tree Model", "Textures", "T_SuperTree_Leaf.png"), super_dest, "T_SuperTree_Leaf")
    super_trunk_tex = import_file(os.path.join(scratch, "super", "Super Tree Model", "Textures", "T_SuperTree_Trunk.png"), super_dest, "T_SuperTree_Trunk")
    super_norm_tex = import_file(os.path.join(scratch, "super", "Super Tree Model", "Textures", "T_SuperTree_Trunk_normal.png"), super_dest, "T_SuperTree_Trunk_Normal")
    if super_norm_tex:
        super_norm_tex.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_NORMALMAP)
        super_norm_tex.set_editor_property("srgb", False)
        unreal.EditorAssetLibrary.save_loaded_asset(super_norm_tex)

    m_super_trunk = make_material(super_dest, "M_SuperTree_Trunk", super_trunk_tex, normal_tex=super_norm_tex)
    m_super_leaf = make_material(super_dest, "M_SuperTree_Leaf", super_leaf_tex, masked_alpha=True, two_sided=True)

    if super_mesh:
        mats = super_mesh.get_editor_property("static_materials")
        print(f"SM_SuperTree slots: {[str(m.material_slot_name) for m in mats]}")
        for i, m in enumerate(mats):
            sname = str(m.material_slot_name).lower()
            if "leaf" in sname or "foliage" in sname or i == 1:
                super_mesh.set_material(i, m_super_leaf)
            else:
                super_mesh.set_material(i, m_super_trunk)
        unreal.EditorAssetLibrary.save_loaded_asset(super_mesh)

    print("DONE importing both trees!")

if __name__ == "__main__":
    main()
