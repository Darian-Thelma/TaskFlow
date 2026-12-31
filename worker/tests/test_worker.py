from worker import task_id


def test_reads_the_task_id():
    assert task_id('{"task_id": 7}') == 7
