## Retain imported model resources while the level is in use. Each scene keeps
## its own nodes, materials and motion state. Shared meshes retain their LODs.
extends "res://inspection/library.gd"

const CAPACITY := 220
var scenes := {}
var last := {}
var frame := 0
var missed := 0

func _read(id:int) -> Node3D:
    if not packed: return super._read(id)
    if not assets.has(id): return null
    frame+=1
    if not scenes.has(id):
        missed+=1
        if scenes.size()>=CAPACITY:
            var oldest := frame
            var replace := -1
            for old:int in last:
                if int(last[old])<oldest:
                    replace=old
                    oldest=last[old]
            scenes.erase(replace)
            last.erase(replace)
        var file: String = "res://" + assets[id].file.trim_prefix("game/")
        var scene: PackedScene = ResourceLoader.load(file,"PackedScene",ResourceLoader.CACHE_MODE_REUSE)
        if not scene: return null
        scenes[id]=scene
    last[id]=frame
    return scenes[id].instantiate() as Node3D

func trim(max_age:=120) -> void:
    for id in last.keys():
        if frame-int(last[id])>=max_age:
            last.erase(id)
            scenes.erase(id)
    for mesh in pigment.cache.keys():
        if pigment.cache[mesh].get_ref()==null:
            pigment.cache.erase(mesh)
