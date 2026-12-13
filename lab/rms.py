"""One MIDP-style record store per SQLite file."""
import sqlite3
from pathlib import Path
from contextlib import closing
from tempfile import TemporaryDirectory


class RecordStore:
    def __init__(self, path: Path):
        self.db = sqlite3.connect(path)
        try:
            self.db.execute("CREATE TABLE IF NOT EXISTS records "
                            "(id INTEGER PRIMARY KEY AUTOINCREMENT, payload BLOB NOT NULL)")
        except sqlite3.Error:
            self.db.close()
            raise

    def close(self) -> None:
        self.db.close()

    def addRecord(self, data: bytes) -> int:
        if not isinstance(data, bytes):
            raise TypeError("Expected bytes")
        with self.db:
            cursor = self.db.execute("INSERT INTO records(payload) VALUES (?)", (data,))
            assert cursor.lastrowid is not None
            return cursor.lastrowid

    @staticmethod
    def _check(record_id: int) -> None:
        if type(record_id) is not int or not 1 <= record_id < 2**63:
            raise ValueError("Expected a positive SQLite record ID")

    def getRecord(self, record_id: int) -> bytes:
        self._check(record_id)
        row = self.db.execute("SELECT payload FROM records WHERE id=?", (record_id,)).fetchone()
        if row is None:
            raise KeyError(record_id)
        return row[0]

    def setRecord(self, record_id: int, data: bytes) -> None:
        self._check(record_id)
        if not isinstance(data, bytes):
            raise TypeError("Expected bytes")
        with self.db:
            if not self.db.execute("UPDATE records SET payload=? WHERE id=?", (data, record_id)).rowcount:
                raise KeyError(record_id)

    def deleteRecord(self, record_id: int) -> None:
        self._check(record_id)
        with self.db:
            if not self.db.execute("DELETE FROM records WHERE id=?", (record_id,)).rowcount:
                raise KeyError(record_id)


if __name__ == "__main__":
    with TemporaryDirectory() as folder:
        path = Path(folder) / "scores.sqlite"
        with closing(RecordStore(path)) as store:
            first = store.addRecord(b"score=12")
            store.deleteRecord(first)
            second = store.addRecord(b"score=18")
            print(f"Deleted #{first}, saved #{second}")
        with closing(RecordStore(path)) as store:
            print(f"Reopened #{second}: {store.getRecord(second).decode()}")
