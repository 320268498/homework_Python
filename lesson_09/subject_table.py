from sqlalchemy import create_engine, text


class SubjectTable:
    """Запросы к таблице subject (subject_id, subject_title)."""

    def __init__(self, db_url):
        self.engine = create_engine(db_url)

    def get_by_id(self, subject_id):
        with self.engine.connect() as conn:
            row = conn.execute(
                text("SELECT subject_id, subject_title FROM subject "
                     "WHERE subject_id = :id"),
                {"id": subject_id},
            ).mappings().first()
        return dict(row) if row else None

    def next_id(self):
        # subject_id без автоинкремента, поэтому берём max + 1
        with self.engine.connect() as conn:
            max_id = conn.execute(
                text("SELECT COALESCE(MAX(subject_id), 0) FROM subject")
            ).scalar()
        return max_id + 1

    def create(self, subject_id, title):
        with self.engine.begin() as conn:
            conn.execute(
                text("INSERT INTO subject (subject_id, subject_title) "
                     "VALUES (:id, :title)"),
                {"id": subject_id, "title": title},
            )

    def update_title(self, subject_id, new_title):
        with self.engine.begin() as conn:
            conn.execute(
                text("UPDATE subject SET subject_title = :title "
                     "WHERE subject_id = :id"),
                {"id": subject_id, "title": new_title},
            )

    def delete(self, subject_id):
        with self.engine.begin() as conn:
            conn.execute(
                text("DELETE FROM subject WHERE subject_id = :id"),
                {"id": subject_id},
            )
