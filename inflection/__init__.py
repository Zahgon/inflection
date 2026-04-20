# -*- coding: utf-8 -*-
"""
    inflection
    ~~~~~~~~~~~~

    A port of Ruby on Rails' inflector to Python.

    :copyright: (c) 2012-2020 by Janne Vanhala

    :license: MIT, see LICENSE for more details.
"""
from inflection.core import *  # noqa: F401,F403
from inflection.core import (
    PLURALS,
    SINGULARS,
    UNCOUNTABLES,
    __version__,
    RegexReplaceList,
)
