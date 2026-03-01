def add_task(tasks, title):
    tasks.append(title)
    return tasks

import unittest

class TestTasks(unittest.TestCase):
#     tasks = []
#     result = add_task(tasks, "Study")
#     def test_add_task(self):
#         self.assertEqual(len(self.tasks), 1)
#         self.assertEqual(self.tasks[0], "Study")
    def test_file_missing(self):
        with self.assertRaises(FileNotFoundError):
            open("random.json")

unittest.main()
