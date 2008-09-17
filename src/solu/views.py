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

from werkzeug import redirect
from werkzeug.exceptions import NotFound
from shorty.utils import session, render_template, expose, validate_url, \
     url_for
from solu.models import Resource

@expose('/')
def index(request):
    """Home page, from which to search."""
    return render_template('index.html')

@expose('/search_results')
def search_results(request):
    """Show search results."""
    return render_template('search_results.html')

@expose('/edit/<uid>')
def edit(request, uid):
    """Edit resource's information, including location."""
    resource = Resource.query.get(uid)
    if not resource:
        raise NotFound()
    return render_template('edit.html', resource=resource)

@expose('/add')
def add(request):
    """Add a new resource with location."""
    return render_template('add.html')

@expose('/show/<uid>')
def show(request, uid):
    """Show information and location of an existing resource."""
    resource = Resource.query.get(uid)
    if not resource:
        raise NotFound()
    return render_template('show.html', resource=resource)

@expose('/delete/<uid>')
def delete(request, uid):
    """Delete a resource."""
    resource = Resource.query.get(uid)
    if not resource:
        raise NotFound()
    return render_template('delete.html', resource=resource)
