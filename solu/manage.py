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

from configobj import ConfigObj
from werkzeug import script

def make_app():
    from solu.application import Solu
    return Solu()

def make_shell():
    from solu import models, utils
    application = make_app()
    return locals()

def deploy(dburi='sqlite:///solu.db', mapfile='static/samplemap.png',
           inifile='./deploy.ini', datadir='./data'):
    """Deploy the application. This means creating the database and writing
    the deploy.ini file in the current directory with all needed settings to
    run the application."""
    config = ConfigObj(inifile)
    config['dburi'] = dburi
    config['map'] = mapfile
    config['data'] = datadir
    config.write()
    
    make_app().init_database()

def demo():
    """Insert some resources into the db for demonstration purposes."""
    from solu import utils
    from solu.models import Resource
    make_app()
    Resource('John Doe', 'john@example.com', '', 100, 100)
    Resource('Jane Doe', 'jane@example.com', '', 200, 200)
    Resource('Printer 1.2.3.4', '', '', 300, 300)
    Resource('Grunt One', 'g1@example.com', '', 100, 400)
    Resource('Grunt Two', 'g2@example.com', '', 150, 400)
    Resource('Grunt Three', 'g3@example.com', '', 200, 400)
    Resource('Grunt Four', 'g4@example.com', '', 250, 400)
    Resource('Grunt Five', 'g5@example.com', '', 300, 400)
    Resource('Grunt Six', 'g6@example.com', '', 350, 400)
    Resource('Grunt Seven', 'g7@example.com', '', 400, 400)
    Resource('Grunt Eight', 'g8@example.com', '', 450, 400)
    Resource('Grunt Nine', 'g9@example.com', '', 500, 400)
    Resource('Grunt Ten', 'g10@example.com', '', 550, 400)
    Resource('Grunt Eleven', 'g11@example.com', '', 600, 400)
    utils.session.commit()
    
def run_app():
    action_runserver = script.make_runserver(make_app, use_reloader=True)
    action_shell = script.make_shell(make_shell)
    action_deploy = deploy 
    action_demo = demo 
        
    script.run()

if __name__ == '__main__':
    run_app()
