import os
import subprocess
import sys
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog



def compile_to_exe(project_path, output_dir, exe_name=None, icon_path=None):
    try:
        cmd = [sys.executable, "-m", "PyInstaller", "--onefile", "--distpath", output_dir]
        if exe_name:
            cmd.extend(["--name", exe_name])
        if icon_path:
            cmd.extend(["--icon", icon_path])
        cmd.append(project_path)
        subprocess.run(cmd, check=True)

        final_exe = os.path.join(output_dir, (exe_name or os.path.splitext(os.path.basename(project_path))[0]) + ".exe")
        messagebox.showinfo("Готово", f"EXE успешно скомпилирован:\n{final_exe}")
    except Exception as e:
        messagebox.showerror("Ошибка", str(e))

def select_file():
    path = filedialog.askopenfilename(filetypes=[("Python files", "*.py")])
    if not path:
        return

    output_dir = filedialog.askdirectory(title="Выберите папку для EXE")
    if not output_dir:
        return

    exe_name = simpledialog.askstring("Имя EXE", "Введите имя для EXE файла (без .exe):")


    icon_choice = messagebox.askyesno("Иконка", "Хотите выбрать иконку для EXE?")
    icon_path = None
    if icon_choice:
        icon_path = filedialog.askopenfilename(title="Выберите иконку (ICO)", filetypes=[("ICO files", "*.ico")])
        if icon_path == "":
            icon_path = None

    compile_to_exe(path, output_dir, exe_name, icon_path)

root = tk.Tk()
root.title("Python → EXE Compiler")
root.geometry("500x250")

btn = tk.Button(root, text="Выбрать Python‑файл", command=select_file, height=2, width=35)
btn.pack(pady=50)

root.mainloop()

def generate_log4cplus_properties(output_dir):
    import os
    content = (
        "log4cplus.rootLogger=INFO, FILE\n"
        "log4cplus.appender.FILE=log4cplus::FileAppender\n"
        "log4cplus.appender.FILE.File=application.log\n"
        "log4cplus.appender.FILE.Append=true\n"
        "log4cplus.appender.FILE.layout=log4cplus::PatternLayout\n"
        "log4cplus.appender.FILE.layout.ConversionPattern=%D{%Y-%m-%d %H:%M:%S} - %p - %m%n\n"
    )
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, "log4cplus.properties")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
    return file_path