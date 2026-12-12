"""Cut Peter out of one video frame for a cover.
usage: python cutout.py <clip.mp4> <seconds> <out.png>
Pick the frame from a 1 fps contact sheet first (eye contact, open mouth or a clear gesture, hands sharp).
Needs: pip install rembg onnxruntime pillow (the birefnet-portrait model, ~1 GB, downloads from GitHub on first use).
"""
import subprocess, sys, tempfile, os
from PIL import Image
from rembg import remove, new_session
clip, t, out = sys.argv[1], sys.argv[2], sys.argv[3]
with tempfile.TemporaryDirectory() as d:
    f = os.path.join(d, "f.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", t, "-i", clip, "-frames:v", "1", f], check=True)
    im = Image.open(f).convert("RGB")
    cut = remove(im, session=new_session("birefnet-portrait"), alpha_matting=True,
                 alpha_matting_foreground_threshold=240, alpha_matting_background_threshold=15,
                 alpha_matting_erode_size=8)
    cut.save(out)
print("wrote", out, cut.size)
