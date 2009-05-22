#
# The Open Software License 3.0
#
# Copyright (c) 2009 Heikki Toivonen <My first name at heikkitoivonen.net>
#

from django.db import models

class Map(models.Model):
    image = models.ImageField(upload_to='maps')
    name = models.CharField(max_length=200)

class Resource(models.Model):
    name = models.CharField(max_length=200)
    email = models.CharField(max_length=200)
    im = models.CharField(max_length=200)
    x = models.IntegerField()
    y = models.IntegerField()
    map = models.ForeignKey(Map)

    def __unicode__(self):
        return self.name

    class Meta:
        ordering = ['name', 'email', 'im']
