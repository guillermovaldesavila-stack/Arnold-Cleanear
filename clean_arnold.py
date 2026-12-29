import maya.cmds as cmds
import mtoa.core as core

# Busca todos los nodos de opciones, drivers y filtros de Arnold, incluyendo duplicados o namespaces
tipos_arnold = ['aiOptions', 'aiAOVDriver', 'aiAOVFilter']
nodos_a_borrar = cmds.ls(type=tipos_arnold) or []

for node in nodos_a_borrar:
    if cmds.objExists(node):
        try:
            cmds.lockNode(node, lock=False)
            cmds.delete(node)
            print(f"Eliminado: {node}")
        except Exception as e:
            print(f"No se pudo borrar {node}: {e}")

# Regenera los nodos globales limpios de MtoA
core.createOptions()
print("Nodos de Arnold regenerados correctamente.")
