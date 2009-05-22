#
# The Open Software License 3.0
#
# Copyright (c) 2009 Heikki Toivonen <My first name at heikkitoivonen.net>
#

from django.conf.urls.defaults import *

# Uncomment the next two lines to enable the admin:
from django.contrib import admin
admin.autodiscover()

urlpatterns = patterns('',
    (r'^$', 'solusite.solu.views.index'),
    (r'^add/$', 'solusite.solu.views.add'),
    (r'^show/(?P<solu_id>\d+)$', 'solusite.solu.views.show'),
    (r'^edit/(?P<solu_id>\d+)$', 'solusite.solu.views.edit'),
    (r'^delete/(?P<solu_id>\d+)$', 'solusite.solu.views.delete'),
    (r'^search_results$', 'solusite.solu.views.search_results'),

    #(r'^solu/', include('solusite.solu.urls')),

    # Uncomment the admin/doc line below and add 'django.contrib.admindocs' 
    # to INSTALLED_APPS to enable admin documentation:
    # (r'^admin/doc/', include('django.contrib.admindocs.urls')),

    (r'^admin/(.*)', admin.site.root),
)

from django.conf import settings

if settings.DEBUG:
    urlpatterns += patterns('',
        (r'^static/(?P<path>.*)$', 'django.views.static.serve', {'document_root': settings.MEDIA_ROOT}),
    )
