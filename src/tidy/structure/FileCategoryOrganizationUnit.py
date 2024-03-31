import pathlib


class FileCategoryOrganizationUnit:
    def __init__(self, path: pathlib.Path, regex: str | None):
        self.path = path
        self.regex = regex

