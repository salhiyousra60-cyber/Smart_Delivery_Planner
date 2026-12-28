import unittest

from module_C.weighted_interval import weighted_interval_scheduling


class TestWeightedInterval(unittest.TestCase):

    def test_optimal_schedule(self):
        jobs = [
            {"start": 1, "finish": 3, "value": 5},
            {"start": 2, "finish": 5, "value": 6},
            {"start": 4, "finish": 6, "value": 5},
            {"start": 6, "finish": 7, "value": 4},
            {"start": 5, "finish": 8, "value": 11},
            {"start": 7, "finish": 9, "value": 2}
        ]

        value, selected = weighted_interval_scheduling(jobs)

        self.assertEqual(value, 17)

        for i in range(len(selected)):
            for j in range(i + 1, len(selected)):
                first = jobs[selected[i]]
                second = jobs[selected[j]]

                compatible = (
                    first["finish"] <= second["start"]
                    or second["finish"] <= first["start"]
                )

                self.assertTrue(compatible)

    def test_empty_jobs(self):
        value, selected = weighted_interval_scheduling([])

        self.assertEqual(value, 0)
        self.assertEqual(selected, [])

    def test_single_job(self):
        jobs = [
            {"start": 1, "finish": 3, "value": 10}
        ]

        value, selected = weighted_interval_scheduling(jobs)

        self.assertEqual(value, 10)
        self.assertEqual(selected, [0])
