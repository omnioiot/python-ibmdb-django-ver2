# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.


class DefaultKeyword(str):
    """
    Marks a parameter that must be rendered as the SQL keyword DEFAULT.

    A plain "default" string is ordinary data (e.g. django-reversion stores
    db="default"), so it must not be mistaken for the keyword.
    """

    def __new__(cls):
        return super().__new__(cls, "DEFAULT")
