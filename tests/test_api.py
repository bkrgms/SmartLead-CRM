import tempfile
import unittest
from pathlib import Path
from fastapi.testclient import TestClient
import database
from app import app


class CRMTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.previous = database.DB_PATH
        database.DB_PATH = Path(self.temp.name) / 'test.db'
        self.client = TestClient(app).__enter__()
        self.event = {'channel': 'instagram', 'message_id': 'm1',
                      'sender_id': 'c1', 'text': 'Vize fiyat bilgisi?'}

    def tearDown(self):
        self.client.__exit__(None, None, None)
        database.DB_PATH = self.previous
        self.temp.cleanup()

    def test_message_and_duplicate(self):
        first = self.client.post('/webhooks/demo', json=self.event)
        self.assertEqual(first.json(), {'received': True, 'duplicate': False})
        second = self.client.post('/webhooks/demo', json=self.event)
        self.assertTrue(second.json()['duplicate'])
        data = self.client.get('/api/messages').json()
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['category'], 'pricing')

    def test_status(self):
        self.client.post('/webhooks/demo', json=self.event)
        item = self.client.get('/api/messages').json()[0]
        response = self.client.patch(f"/api/messages/{item['id']}/status", json={'status': 'resolved'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.client.get('/api/messages').json()[0]['status'], 'resolved')
        self.assertEqual(self.client.patch('/api/messages/999/status', json={'status': 'resolved'}).status_code, 404)

    def test_validation(self):
        self.assertEqual(self.client.post('/webhooks/demo', json={**self.event, 'text': '   '}).status_code, 422)
        self.assertEqual(self.client.post('/webhooks/demo', json={**self.event, 'channel': 'email'}).status_code, 422)
        self.assertEqual(self.client.patch('/api/messages/1/status', json={'status': 'bad'}).status_code, 422)

    def test_channel_and_customer(self):
        for event in [self.event, {**self.event, 'message_id': 'm2'}, {**self.event, 'channel': 'whatsapp'}]:
            self.client.post('/webhooks/demo', json=event)
        self.assertEqual(len(self.client.get('/api/messages').json()), 3)
        with database.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM customers').fetchone()[0], 2)

    def test_dashboard(self):
        self.assertEqual(self.client.get('/').status_code, 200)
        self.assertEqual(self.client.get('/static/app.js').status_code, 200)


if __name__ == '__main__':
    unittest.main()
