from multiprocessing.sharedctypes import Value
import os
import configparser
import json
import pathlib

from src.tidy import Tidy
from src.subdir import Subdir
from src.tidy.structure.FileCategoryOrganizationUnit import FileCategoryOrganizationUnit
from src.options.Options import Options


def run(options={"config": "config.json"}, preloaded_config=None):

    config = None
    if preloaded_config is None:
        f = open(options["config"])
        config = json.load(f)
    else:
        config = preloaded_config
        
    if config is None:
        raise ValueError("No config has been loaded.")

    watch = config["directory"]["watch"]
    if watch[0] == "~":
        home = str(pathlib.Path.home())
        watch = home+watch[1:]
    watch = pathlib.Path(watch)

    options = Options.from_config(config)

    folders = {}
    if not options["disable_extra"]:
        folders["extra"] = FileCategoryOrganizationUnit(
            path=watch / "Extra/",
            regex=None
        )
        
    if not options["disable_leftover"]:
        folders["leftover"] = FileCategoryOrganizationUnit(
            path=watch / "Leftover/",
            regex=None
        )
    
    Tidy.sort(config, folders, watch, options)
    Subdir.link(config, folders, watch, options)
                    
if __name__ == "__main__":
    print("Running whole TidyUpper Script")
    run()
