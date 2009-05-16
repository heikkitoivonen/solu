#
# The Open Software License 3.0
#
# Copyright (c) 2009 Heikki Toivonen <My first name at heikkitoivonen.net>
#

from django.conf.urls.defaults import *

# Uncomment the next two lines to enable the admin:
from django.contrib import admin
admin.autodiscover()

urlpatterns = patterns('solusite.solu.views',
    (r'^$', 'index'),
    (r'^add/$', 'add'),
    (r'^show/(?P<solu_id>\d+)$', 'show'),
    (r'^edit/(?P<solu_id>\d+)$', 'edit'),
    (r'^delete/(?P<solu_id>\d+)$', 'delete'),
    #(r'^search_results$', 'search_results'),
)
