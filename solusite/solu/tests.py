# -*- coding: utf-8 -*-
#
# The Open Software License 3.0
#
# Copyright (c) 2009 Heikki Toivonen <My first name at heikkitoivonen.net>
#
from django.test import TestCase
from django.test.client import Client

class SoluTest(TestCase):
    fixtures = ['sample_data']

    def setUp(self):
        self.client = Client()

    def test_index(self):
        response = self.client.get('/')

        self.failUnlessEqual(response.status_code, 200)
        self.failUnlessEqual(response['Content-Type'], 'text/html; charset=utf-8')
        self.assertTrue('Solu: Home' in response.content)

    def test_search_results(self):
        resp = self.client.get('/search_results')
        self.assertEquals(resp.status_code, 200)
        self.assertTrue('Solu: Search Results' in resp.content)
        self.assertTrue('Grunt Seven' in resp.content)

        resp = self.client.get('/search_results', {'page': '2'})
        self.assertEquals(resp.status_code, 200)
        self.assertTrue('John' in resp.content)

    def test_add(self):
        resp = self.client.get('/add/')
        self.assertEquals(resp.status_code, 200)
        self.assertTrue('Solu: Add' in resp.content)

        resp = self.client.post('/add/', {'name': 'Foobar',
                                          'check': '3',
                                          'x': '101',
                                          'y': '202',
                                          'mapselect': '1',
                                          'email': 'f@example.com',
                                          'im': ''})
        self.assertEquals(resp.status_code, 302)
        self.assertTrue('show/12' in resp['Location'])

        resp = self.client.post('/add/', {'name': "O'Neill",
                                          'check': '3',
                                          'x': '101',
                                          'y': '202',
                                          'mapselect': '1',
                                          'email': 'o@example.com',
                                          'im': ''})
        self.assertEquals(resp.status_code, 302)
        self.assertTrue('show/13' in resp['Location'])
        resp = self.client.get('/show/13')
        self.assertEquals(resp.status_code, 200)
        self.assertTrue("O&#39;Neill" in resp.content) # interesting...

        resp = self.client.post('/add/', {'name': "首页",
                                          'check': '3',
                                          'x': '101',
                                          'y': '202',
                                          'mapselect': '1',
                                          'email': 'chinese@example.com',
                                          'im': ''})
        self.assertEquals(resp.status_code, 302)
        self.assertTrue('show/14' in resp['Location'])
        resp = self.client.get('/show/14')
        self.assertEquals(resp.status_code, 200)
        self.assertTrue("首页" in resp.content,resp.content)

    def test_edit(self):
        resp = self.client.get('/edit/1')
        self.assertEquals(resp.status_code, 200)
        self.assertTrue('Grunt One' in resp.content)
        self.assertTrue('id="x" name="x" type="hidden" value="122"' in resp.content)
        
        resp = self.client.post('/edit/1', {'name': "Able Abe",
                                            'check': 'Grunt One',
                                            'x': '333',
                                            'y': '202',
                                            'mapselect': '1',
                                            'email': 'a@example.com',
                                            'im': ''})
        self.assertEquals(resp.status_code, 302)

        resp = self.client.get('/edit/1')
        self.assertEquals(resp.status_code, 200)
        self.assertTrue('Able Abe' in resp.content)
        self.assertTrue('id="x" name="x" type="hidden" value="333"' in resp.content)

    def test_delete(self):
        resp = self.client.get('/delete/1')
        self.assertEquals(resp.status_code, 200)
        self.assertTrue('Grunt One' in resp.content)

        resp = self.client.post('/delete/1', {'check': 'Grunt One'})
        self.assertEquals(resp.status_code, 302)
