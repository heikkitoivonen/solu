#
# The Open Software License 3.0
#
# Copyright (c) 2009 Heikki Toivonen <My first name at heikkitoivonen.net>
#

from django.shortcuts import render_to_response, get_object_or_404
from django.http import HttpResponse, HttpResponseBadRequest, HttpResponseRedirect
from django.core.urlresolvers import reverse

from solusite.solu.models import Resource, Map

def index(request):
    return render_to_response('solu/index.html', {'title': 'Home'})

def add(request):
    if request.method == 'POST':
        name = request.POST['name']
        x = request.POST['x']
        y = request.POST['y']
        check = request.POST['check']
        if not name or not x or not y or check != '3':
            return HttpResponseBadRequest("Error: Bad Input")
        try:
            x = int(x, 10)
            y = int(y, 10)
            map_id = int(request.POST['mapselect']) 
        except ValueError:
            return HttpResponseBadRequest("Error: Bad Input")
        if not (0 < x < 800) or not (0 < y < 600):
            return HttpResponseBadRequest("Error: Bad Input")

        map = Map.objects.get(pk=map_id)

        resource = Resource(name=name,
                            email=request.POST['email'],
                            im=request.POST['im'],
                            x=x,
                            y=y,
                            map=map
        )
        resource.save()

        return HttpResponseRedirect(reverse('solusite.solu.views.show', args=(resource.pk,)))

    return render_to_response('solu/add.html', {'title': 'Add',
                                                'maps': Map.objects.all()})

def show(request, solu_id):
    r = get_object_or_404(Resource, pk=solu_id)
    return render_to_response('solu/show.html', {'resource': r,
                                                 'title': 'Show'})

def edit(request, solu_id):
    r = get_object_or_404(Resource, pk=solu_id)    

    if request.method == 'POST':
        name = request.POST['name']
        x = request.POST['x']
        y = request.POST['y']
        check = request.POST['check']
        
        if not name or not x or not y or check != r.name:
            return HttpResponseBadRequest("Error: Bad Input")
        try:
            x = int(x, 10)
            y = int(y, 10)
        except ValueError:
            return HttpResponseBadRequest("Error: Bad Input")
        if not (0 < x < 800) or not (0 < y < 600):
            return HttpResponseBadRequest("Error: Bad Input")
    
        r.name = name
        r.email = request.POST['email']
        r.im = request.POST['im']
        r.x = x
        r.y = y
    
        r.save()
    
        return HttpResponseRedirect(reverse('solusite.solu.views.show', args=(r.pk,)))

    return render_to_response('solu/edit.html', {'resource': r,
                                                 'title': 'Edit'})

def delete(request, solu_id):
    r = get_object_or_404(Resource, pk=solu_id)

    if request.method == 'POST':
        if request.POST['check'] != r.name:
            return HttpResponseBadRequest("Error: Bad Input")
    
        r.delete()
        
        return HttpResponseRedirect(reverse('solusite.solu.views.index'))

    return render_to_response('solu/delete.html', {'resource': r,
                                                 'title': 'Delete'})

def search_results(request):
    name = request.GET['name']    
    email = request.GET['email']
    im = request.GET['im']
    
    query = Resource.objects
    if name:
        query = query.filter(name__icontains=name)
    if email:
        query = query.filter(email__icontains=email)
    if im:
        query = query.filter(im__icontains=im)
    query = query.order_by('name')
    
    pagination = Pagination(query, 10, page, 'search_results',
                            name=name, email=email, im=im)
    if pagination.page > 1 and not pagination.entries:
        raise NotFound()
    
    return render_to_response('solu/show.html', {'resource': None,
                                                 'title': 'Search Results'})
