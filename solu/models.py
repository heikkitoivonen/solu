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

from datetime import datetime
from sqlalchemy import Table, Column, String, Unicode, Boolean, DateTime, Integer, ForeignKey
from solu.utils import session, metadata, url_for

resource_table = Table('resources', metadata,
    Column('resource_id', Integer, primary_key=True),
    Column('name', Unicode(100)),
    Column('email', Unicode(100)),
    Column('im', Unicode(100)),
    Column('x', Integer),
    Column('y', Integer),
    Column('map_id', Integer, ForeignKey('maps.map_id'))
)

map_table = Table('maps', metadata,
    Column('map_id', Integer, primary_key=True),
    Column('image', Boolean) # XXX
)

class Resource(object): pass
class Map(object): pass

session.mapper(Resource, resource_table)
session.mapper(Map, map_table)
