class Options:
    JSON_KEY = "options"

    def __init__(
            self,
            disable_extra=False,
            disable_leftover=False,
            sub_for_datatype=True
    ):
        self.disable_extra = disable_extra
        self.disable_leftover = disable_leftover
        self.sub_for_datatype = sub_for_datatype

    @staticmethod
    def from_config(config):
        options = Options()

        if "options" not in config:
            raise ValueError("Options section not found")

        raw_options = config[Options.JSON_KEY]

        if "disable_extra" in raw_options:
            options.disable_extra = raw_options["disable_extra"]

        if "disable_leftover" in raw_options:
            options.disable_leftover = raw_options["disable_leftover"]

        if "sub_for_datatype" in raw_options:
            options.sub_for_datatype = raw_options["sub_for_datatype"]

