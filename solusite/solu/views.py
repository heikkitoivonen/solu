#
# The Open Software License 3.0
#
# Copyright (c) 2009 Heikki Toivonen <My first name at heikkitoivonen.net>
#

from django.shortcuts import render_to_response, get_object_or_404
from django.http import HttpResponse, HttpResponseBadRequest, HttpResponseRedirect
from django.core.urlresolvers import reverse
from django.core.paginator import Paginator, InvalidPage, EmptyPage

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
                                                 'title': 'Show',
                                                 'subtitle': r.name})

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
                                                 'title': 'Edit',
                                                 'subtitle': r.name})

def delete(request, solu_id):
    r = get_object_or_404(Resource, pk=solu_id)

    if request.method == 'POST':
        if request.POST['check'] != r.name:
            return HttpResponseBadRequest("Error: Bad Input")
    
        r.delete()
        
        return HttpResponseRedirect(reverse('solusite.solu.views.index'))

    return render_to_response('solu/delete.html', {'resource': r,
                                                   'title': 'Delete',
                                                   'subtitle': r.name})

def search_results(request):
    name = request.GET.get('name')    
    email = request.GET.get('email')
    im = request.GET.get('im')
    
    query = Resource.objects
    if name:
        query = query.filter(name__icontains=name)
    if email:
        query = query.filter(email__icontains=email)
    if im:
        query = query.filter(im__icontains=im)
    query = query.order_by('name')
    
    paginator = Paginator(query, 10)
    
    try:
        page = int(request.GET.get('page', '1'))
    except ValueError:
        page = 1

    try:
        resources = paginator.page(page)
    except (EmptyPage, InvalidPage):
        resources = paginator.page(paginator.num_pages)

    params = request.GET.copy()
    try:
        del params['page'] # Take out page since the template adds it back
    except KeyError:
        pass

    return render_to_response('solu/search_results.html',
                              {'resources': resources,
                               'params': params.urlencode(), 
                               'title': 'Search Results'})
