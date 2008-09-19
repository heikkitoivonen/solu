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


long_desc = """\
Solu
====

Solu is a simple web application meant for making it easy to
find colleagues, meeting rooms and other resources in an office. It has a self
service model without any authentication or permission checks, where anyone
can find and update any resource's information. 

The name "Solu" comes from  "Self-service Office Locator and Updater". It
is also a word in the Finnish language and means "cell" (biology).

BUILD
-----

- make sure you update the version number in setup.py and
  solu/__init__.py
- python setup.py bdist_egg
- remember to edit setup.cfg as needed for releases

INSTALL
-------

- easy_install <path to egg, or svn url, etc>
- (OR if you don't have setuptools installed, download the sources and then:
  python setup.py install)

DEPLOY
------

- Create an image file of the office layout (map), for example map.png and
  put it in the <solu install location>/static directory
- Create the database and write settings to ini file:
  solu deploy --url="sqlite:///solu.db" --map=static/map.png
- Either serve with Werkzeug's webserver, for example:
  solu runserver localhost 8080
- Or create a WSGI configuration file that gets invoked with your favorite
  WSGI gateway. Sample configuration:
  from solu.application import Solu
  application = Solu('/path/to/deploy.ini')

"""

setup_args = {
    "name": "solu",
    "version": "0.1",
    "platforms": ["any"],
    "description": "Self-service Office Locator and Updater",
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
    "install_requires": ["Werkzeug == 0.3.1", "Mako == 0.2.2",
                         "SQLAlchemy == 0.4.5", "ConfigObj >= 4.4.0"],
}

import ez_setup
ez_setup.use_setuptools()
from setuptools import setup

setup(**setup_args)
