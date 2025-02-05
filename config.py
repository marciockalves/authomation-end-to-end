from dynaconf import Dynaconf, Validator

settings = Dynaconf(
    envvar_prefix="E2E",
    settings_files=["settings.toml", ".secrets.toml"],
    validators=[
        Validator(
            "ciot.base_url",
            must_exist=True,
            ne="",
            messages={
                "operations": "{name} não pode ser vazio! Verifique os valores no arquivo .secrets.toml"
            },
        )
    ],
)
