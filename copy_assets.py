import os
import shutil

src_dir = r"C:\Users\mainuser\Downloads\diplomproject1"
dest_static = r"c:\Users\mainuser\Desktop\komektes.kz\static"

os.makedirs(dest_static, exist_ok=True)

for item in os.listdir(src_dir):
    s = os.path.join(src_dir, item)
    if os.path.isfile(s):
        if s.endswith('.html'):
            pass # HTML rewriting is handled directly by agent
        elif s.endswith('.css') or s.endswith('.js'):
            shutil.copy2(s, os.path.join(dest_static, item))
    elif os.path.isdir(s) and item == "image":
        dst_img = os.path.join(dest_static, "image")
        if os.path.exists(dst_img):
            shutil.rmtree(dst_img)
        shutil.copytree(s, dst_img)

print("Original static assets copied successfully to django static folder")
