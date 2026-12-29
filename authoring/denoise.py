"""Optional OIDN 1.4.3 backend for systems with Blender built without OIDN.

Run by proof.py in a separate interpreter so TBB and Blender keep their
own allocators. Use the standard Cycles denoiser when available.
"""

import ctypes, sys, numpy as np

sys.path.insert(0, sys.argv[1])
import oidn

rgba = np.load(sys.argv[2])
h, w = rgba.shape[:2]
dev = oidn.NewDevice()
set_flag = oidn.__lib_oidn.oidnSetFilter1b
set_flag.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_bool]
set_flag.restype = None
oidn.CommitDevice(dev)


def rt(input_plane, hd):
    src = np.ascontiguousarray(input_plane)
    result = np.empty_like(src)
    rt_filter = oidn.NewFilter(dev, "RT")
    oidn.SetSharedFilterImage(rt_filter, "color", src, oidn.FORMAT_FLOAT3, w, h)
    oidn.SetSharedFilterImage(rt_filter, "output", result, oidn.FORMAT_FLOAT3, w, h)
    set_flag(rt_filter, b"hdr", hd)
    oidn.CommitFilter(rt_filter)
    oidn.ExecuteFilter(rt_filter)
    assert oidn.GetDeviceError(dev) == 0
    oidn.ReleaseFilter(rt_filter)
    return result


rgba[:, :, :3] = rt(rgba[:, :, :3], True)
if sys.argv[3] == "alpha":
    opacity = rgba[:, :, 3]
    filtered = rt(np.repeat(opacity[:, :, None], 3, axis=2), False).mean(2)
    # Only transparent objects need denoising. Preserve clean cutouts.
    mask = (opacity > 0.002) & (opacity < 0.998)
    opacity[mask] = np.clip(filtered[mask], 0, 1)
oidn.ReleaseDevice(dev)
np.save(sys.argv[2], rgba)
