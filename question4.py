import os, random, shutil, string

copies = [f for f in os.listdir(".") if f.startswith("copy_") and f.endswith(".py")]
if len(copies) < 5:
    rand_name = "copy_" + "".join(random.choices(string.ascii_lowercase, k=6)) + ".py"
    shutil.copy(__file__, rand_name)