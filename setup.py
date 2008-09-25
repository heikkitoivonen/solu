#!/usr/bin/env python
#
# The MIT License
#
# Copyright (c) 2008 Heikki Toivonen <My first name at heikkitoivonen.net>
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
# THE SOFTWARE.

import os

long_desc = open(os.path.join(os.path.dirname(__file__), "README")).read()

setup_args = {
    "name": "solu",
    "version": "0.1",
    "platforms": ["any"],
    "description": "Self-service Office resource Locator and Updater",
    "long_description": long_desc,
    "author": "Heikki Toivonen",
    "author_email": "My first name at heikkitoivonen.net",
    "url": "http://www.heikkitoivonen.net/solu/",
    "license": "The MIT License",
    "packages": ["solu"],
    "classifiers": [
        "Development Status :: 3 - Alpha",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python",
    ],
    "zip_safe": False,
    "include_package_data": True,
    "entry_points": {
        "console_scripts": [
            "solu = solu.manage:run_app",
        ]
    },
    "install_requires": ["Werkzeug >= 0.3.1", "Mako >= 0.2.2",
                         "SQLAlchemy >= 0.4.5", "ConfigObj >= 4.4.0"],
}

import ez_setup
ez_setup.use_setuptools()
from setuptools import setup

setup(**setup_args)
