"""Unit tests for the transcription SQLAlchemy model.

Run with: python -m unittest discover -s tests -v
"""
import unittest
from datetime import datetime, timezone

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.db import Base, Transcription


class TranscriptionModelTests(unittest.TestCase):
    def setUp(self):
        self.engine = create_engine(
            "sqlite://",
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
        )
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine, expire_on_commit=False)

    def tearDown(self):
        Base.metadata.drop_all(self.engine)
        self.engine.dispose()

    def test_create_and_serialize_transcription(self):
        with self.Session() as session:
            item = Transcription(
                text="Hello from a unit test",
                language="en",
                duration_sec=2.34,
            )
            session.add(item)
            session.commit()

            result = session.get(Transcription, item.id)
            payload = result.to_dict()

        self.assertIsInstance(payload["id"], int)
        self.assertEqual(payload["text"], "Hello from a unit test")
        self.assertEqual(payload["language"], "en")
        self.assertEqual(payload["duration_sec"], 2.3)
        self.assertTrue(payload["created_at"])
        self.assertTrue(payload["updated_at"])

    def test_update_and_delete_transcription(self):
        with self.Session() as session:
            item = Transcription(text="Original", language="hi")
            session.add(item)
            session.commit()
            item_id = item.id

            item.text = "Updated"
            session.commit()
            self.assertEqual(session.get(Transcription, item_id).text, "Updated")

            session.delete(item)
            session.commit()
            self.assertIsNone(session.get(Transcription, item_id))


if __name__ == "__main__":
    unittest.main()
