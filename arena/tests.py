from django.test import TestCase
from .models import Challenge,Progress,User
from zipfile import ZipFile
class ArenaTests(TestCase):
    fixtures=['starter']
    def setUp(self):
        self.c=Challenge.objects.get()
        self.u=User.objects.create_user('player')
    def test_guest(self):
        self.assertNotContains(self.client.get('/'),self.c.flag)
        self.assertEqual(self.client.post('/',{'flag':self.c.flag}).status_code,302)
        self.assertFalse(Progress.objects.exists())
        self.assertEqual(self.client.get('/download/1/').status_code,200)
    def test_scoring(self):
        self.client.force_login(self.u)
        for i in [0,0]:
            self.client.post('/',{'hint':i})
        for answer in ['wrong',self.c.flag,self.c.flag]:
            self.client.post('/',{'flag':answer})
        p=Progress.objects.get()
        self.assertEqual((p.score,p.attempts,p.opened),(240,2,1))
        self.assertContains(self.client.get('/scoreboard/'),'240')
    def test_zip(self):
        with ZipFile(self.c.archive.path) as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(set(z.namelist()),{'cipher.py','description.md','intercepted.log','transmission.txt'})
    def test_full_score(self):
        self.client.force_login(self.u)
        self.client.post('/',{'flag':self.c.flag})
        self.assertEqual(Progress.objects.get().score,250)
