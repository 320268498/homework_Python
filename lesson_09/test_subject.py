def test_create_subject(db, subject_id):
    db.create(subject_id, "Astronomy")

    row = db.get_by_id(subject_id)
    assert row is not None
    assert row["subject_title"] == "Astronomy"


def test_update_subject(db, subject_id):
    db.create(subject_id, "Astronomy")

    db.update_title(subject_id, "Philosophy")

    row = db.get_by_id(subject_id)
    assert row["subject_title"] == "Philosophy"


def test_delete_subject(db, subject_id):
    db.create(subject_id, "Astronomy")

    db.delete(subject_id)

    assert db.get_by_id(subject_id) is None
