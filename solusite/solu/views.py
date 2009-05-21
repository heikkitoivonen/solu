#
# The Open Software License 3.0
#
# Copyright (c) 2009 Heikki Toivonen <My first name at heikkitoivonen.net>
#

from django.shortcuts import render_to_response, get_object_or_404
from django.http import HttpResponse

from solusite.solu.models import Resource, Map

def index(request):
    return render_to_response('solu/index.html', {'title': 'Home'})

def add(request):
    return render_to_response('solu/add.html', {'title': 'Add',
                                                'maps': Map.objects.all()})

def show(request, solu_id):
    r = get_object_or_404(Resource, pk=solu_id)
    return render_to_response('solu/show.html', {'resource': r,
                                                 'title': 'Show'})

def edit(request, solu_id):
    r = get_object_or_404(Resource, pk=solu_id)
    return render_to_response('solu/edit.html', {'resource': r,
                                                 'title': 'Edit'})

def delete(request, solu_id):
    r = get_object_or_404(Resource, pk=solu_id)
    return render_to_response('solu/delete.html', {'resource': r,
                                                 'title': 'Delete'})

def search_results(request):
    return render_to_response('solu/show.html', {'resource': None,
                                                 'title': 'Search Results'})
