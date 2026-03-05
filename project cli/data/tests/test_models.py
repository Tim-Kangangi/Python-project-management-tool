import unittest
from models.task import Task


class TestTask(unittest.TestCase):

    def test_task_completion(self):
        task = Task("Write tests", "Alex")
        task.complete()
        self.assertEqual(task.status, "Completed")


if __name__ == "__main__":
    unittest.main()