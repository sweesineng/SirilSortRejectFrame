import os
import sys
import shutil

def Check_Dir():
    global parent_dir
    cur_dir = os.path.basename(os.getcwd())
    print("Current Dir:", cur_dir)
    if cur_dir == "process":
        parent_dir = os.path.dirname(os.getcwd())
    else:
        parent_dir = os.getcwd()
    print("Parent: ", parent_dir)

#def Extract_Filename(text):
#    start_idx = text.find("Light_")
#    if start_idx == -1:
#        return None
#    end_idx = text.find("' ->", start_idx + 1)
#    if end_idx == -1:
#        return None
#    return text[start_idx:end_idx]

def Extract_BaseName(text):
    dir = os.path.basename(os.path.dirname(text))
    base = os.path.basename(text)
    name = base.split("' ->", 1)[0]
    result = os.path.join(dir, name)
    return result

def Get_Reject():
    rej = []
    if os.path.isfile(os.path.join(parent_dir, "process", "pp_light_.seq")):
        print("Touptek")
        try:
            with open(os.path.join(parent_dir, "process", "pp_light_.seq"), "r") as file:
                for ln in file:
                    if ln.startswith("I") and ln.endswith("0\n"):
                        elm = ln.split()
                        rej.append("light_" + str(elm[1]).zfill(5) + ".fit")
        except FileNotFoundError:
            print("Error: The file 'pp_light_.seq' was not found.")     
    else:
        print("Seestar")
        try:
            with open(os.path.join(parent_dir, "process", "light_.seq"), "r") as file:
                for ln in file:
                    if ln.startswith("I") and ln.endswith("0\n"):
                        elm = ln.split()
                        rej.append("light_" + str(elm[1]).zfill(5) + ".fit")
        except FileNotFoundError:
            print("Error: The file 'light_.seq' was not found.")
    return rej

def Sort_Reject(list):
    lst = []
    try:
        with open(os.path.join(parent_dir, "process", "light_conversion.txt"), "r") as file:
            for ln in file:
                if any(s in ln for s in list):
                    lst.append(Extract_BaseName(ln))
    except FileNotFoundError:
        print("Error: The file 'light_conversion.txt' was not found.")
    return lst

def Dump_Rej(Rej):
    rej_dir = os.path.join(parent_dir, "Reject")
    os.makedirs(rej_dir, exist_ok=True)
    for fname in Rej:
        src = os.path.join(parent_dir, fname)
        dst = os.path.join(rej_dir, os.path.basename(fname))
        try:
            shutil.move(src, dst)
            print("Reject: " + fname)
        except FileNotFoundError:
            print(f"Error: '{fname}' not found")

Check_Dir()
Dump_Rej(Sort_Reject(Get_Reject()))
