import os

from src.options.Options import Options


def link(config=None, folders=None, watch=None, options: Options=None):
    if None in [config, folders, watch, options]:
        raise ValueError("Missing parameters")

    if options.sub_for_datatype:
        for folder in folders.values():
            files = os.listdir(folder["path"])
            files = [ e for e in files if os.path.isfile(folder["path"] / e)]
            datatypes = []
            for file in files:
                ftokens = file.split(".")
                # TODO if typeless put into typeless folder
                if ftokens[0] == file:
                    continue
                datatypes.append("."+ftokens[-1])
            for type in datatypes:
                sub_folder = folder["path"] / type
                if not os.path.exists(sub_folder):
                    os.mkdir(sub_folder)
                m_files = [e for e in files if e.endswith(type)]
                for s_file in m_files:
                    original = folder["path"] / s_file
                    symlink = sub_folder / s_file
                    if not os.path.exists(symlink):
                        os.symlink(original, symlink)
            m_files = [e for e in files if len(e.split(".")) == 0]
            sub_folder = folder["path"] / "typeless"
            if not os.path.exists(sub_folder):
                os.mkdir(sub_folder)
            for s_file in m_files:
                original = folder["path"] / s_file
                symlink = sub_folder / s_file
                if not os.path.exists(symlink):
                    os.symlink(original, symlink)
