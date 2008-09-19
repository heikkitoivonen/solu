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

from sqlalchemy import Table, Column, Unicode, Integer
from solu.utils import session, metadata

resource_table = Table('resources', metadata,
    Column('resource_id', Integer, primary_key=True),
    Column('name', Unicode(255), nullable=False),
    Column('email', Unicode(255)),
    Column('im', Unicode(255)),
    Column('x', Integer, nullable=False),
    Column('y', Integer, nullable=False)
)

class Resource(object):
    
    def __init__(self, name, email, im, x, y):
        self.name = name
        self.email = email
        self.im = im
        self.x = x
        self.y = y

    def __repr__(self):
        return '<Resource (%(rid)d: %(name)s <%(email)s> IM:%(im)s (%(x)d, %(y)d))>' % {
            'rid': self.resource_id,
            'name': self.name, 'email': self.email, 'im': self.im,
            'x': self.x, 'y': self.y}


session.mapper(Resource, resource_table)
