"""Offline timing proof. Sample SVG opacity keyframes, then render with librsvg and FFmpeg."""
import ctypes as ct
from ctypes.util import find_library
from functools import lru_cache
import re
import subprocess
import xml.etree.ElementTree as ET

from build_loop import HERE, OUTPUT, SECONDS


def timeline():
    root = ET.parse(OUTPUT).getroot()
    defs = root.find("{*}defs")
    style = defs.find("{*}style")
    rules = style.text
    defs.remove(style)
    keys = {}
    for line in rules.splitlines():
        if line.startswith("@keyframes"):
            keys[line.split()[1]] = [(float(t)*SECONDS/100, float(v)) for t, v in
                                     re.findall(r"([\d.]+)% \{opacity:([\d.]+)\}", line)]
    tracks = {key: keys[name] for key, name in
              re.findall(r"#([\w-]+) \{animation: (stage\d+) 24s ease-in-out infinite both\}", rules)}
    if len(tracks) != len(keys) or not tracks:
        raise ValueError("Unexpected animation CSS")
    return root, tracks


def opacity(frames, t):
    t %= SECONDS
    for (a, left), (b, right) in zip(frames, frames[1:]):
        if a <= t <= b:
            if left == right:
                return left
            # Invert the x coordinate of CSS ease-in-out, cubic-bezier(.42,0,.58,1).
            x = (t-a)/(b-a)
            lo, hi = 0., 1.
            for _ in range(24):
                u = (lo+hi)/2
                if 3*u*(1-u)*(.42+.16*u) + u**3 < x:
                    lo = u
                else:
                    hi = u
            return round(left + (right-left)*u*u*(3-2*u), 7)
    raise ValueError(t)


def sampler():
    root, tracks = timeline()
    nodes = [(node, tracks[node.get("id")]) for node in root.iter() if node.get("id") in tracks]
    if len(nodes) != len(tracks):
        raise ValueError("Missing animation target")

    def sample(t):
        for node, frames in nodes:
            node.set("opacity", f"{opacity(frames, t):.7f}")
        return ET.tostring(root, encoding="utf-8")
    return sample


def rasterizer():
    from PIL import Image
    lib = ct.CDLL(find_library("rsvg-2"))
    ptr = ct.c_void_p

    def api(name, result, *args):
        fn = getattr(lib, name)
        fn.restype, fn.argtypes = result, args
        return fn

    create = api("rsvg_handle_new_from_data", ptr, ct.c_char_p, ct.c_size_t, ptr)
    pixbuf = api("rsvg_handle_get_pixbuf", ptr, ptr)
    pixels = api("gdk_pixbuf_get_pixels", ptr, ptr)
    stride = api("gdk_pixbuf_get_rowstride", ct.c_int, ptr)
    width = api("gdk_pixbuf_get_width", ct.c_int, ptr)
    height = api("gdk_pixbuf_get_height", ct.c_int, ptr)
    unref = api("g_object_unref", None, ptr)

    @lru_cache(maxsize=2)
    def render(data):
        data = data.replace(b'width="6in" height="9in"', b'width="600" height="900"', 1)
        handle = create(data, len(data), None)
        if not handle:
            raise ValueError("Invalid SVG")
        image = pixbuf(handle)
        try:
            if not image or (width(image), height(image)) != (600, 900) or stride(image) != 2400:
                raise ValueError("Unexpected output dimensions")
            rgba = ct.string_at(pixels(image), 2400*900)
            return Image.frombytes("RGBA", (600, 900), rgba).convert("RGB")
        finally:
            if image:
                unref(image)
            unref(handle)
    return render


if __name__ == "__main__":
    frame = sampler()
    render = rasterizer()
    fps = 24
    command = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", "600x900", "-r", str(fps), "-i", "-", "-an", "-c:v", "libx264",
               "-threads", "3", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
               str(HERE / "evolution-proof.mp4")]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as process:
        for n in range(SECONDS*fps):
            process.stdin.write(render(frame(n/fps)).tobytes())
    if process.returncode:
        raise SystemExit(process.returncode)
