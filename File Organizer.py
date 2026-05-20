import os
import shutil
source="A:/Files"

files_ls={
    ".jpeg":"images",
    ".pdf":"documents",
    ".mp4":"video"
    }
for ex,ty in files_ls.items():
    if not  os.path.exists(os.path.join(source,ty)):
            os.mkdir(os.path.join(source,ty))

fs=os.listdir(source)
print(fs)


for f in fs:
    _,ext=os.path.splitext(f)
    if ext=="":
        continue
    else:
        fr=os.path.join(source,f)
        to=os.path.join(source,files_ls[ext])
        shutil.move(fr,to)
