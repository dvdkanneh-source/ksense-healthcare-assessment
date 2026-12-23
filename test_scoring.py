import unittest

from scoring import (
    score_blood_pressure,
    score_temperature,
    score_age,
    calculate_risk,
    generate_alerts,
)


class TestScoring(unittest.TestCase):

    def test_blood_pressure_boundaries(self):
        cases = [
            ("119/79", 0),
            ("120/79", 1),
            ("129/79", 1),
            ("130/79", 2),
            ("139/79", 2),
            ("140/79", 3),
            ("119/80", 2),
            ("119/89", 2),
            ("119/90", 3),
        ]

        for value, expected in cases:
            with self.subTest(value=value):
                self.assertEqual(
                    score_blood_pressure(value),
                    (expected, True)
                )

    def test_mixed_blood_pressure(self):
        self.assertEqual(
            score_blood_pressure("125/95"), (3, True)
        )
        self.assertEqual(
            score_blood_pressure("145/75"), (3, True)
        )
        self.assertEqual(
            score_blood_pressure("120/85"), (2, True)
        )

    def test_temperature_boundaries(self):
        cases = [
            (98.6, 0),
            (99.5, 0),
            (99.6, 1),
            (100.9, 1),
            (101.0, 2),
            (102.0, 2),
            ("101.0", 2),
        ]

        for value, expected in cases:
            with self.subTest(value=value):
                self.assertEqual(
                    score_temperature(value),
                    (expected, True)
                )

    def test_age_boundaries(self):
        cases = [
            (39, 0),
            (40, 1),
            (65, 1),
            (66, 2),
            ("53", 1),
        ]

        for value, expected in cases:
            with self.subTest(value=value):
                self.assertEqual(
                    score_age(value),
                    (expected, True)
                )

    def test_invalid_blood_pressure(self):
        values = [
            None, "", "INVALID", "N/A",
            "150/", "/90", "abc/80"
        ]

        for value in values:
            with self.subTest(value=value):
                self.assertEqual(
                    score_blood_pressure(value),
                    (0, False)
                )

    def test_invalid_temperature(self):
        values = [
            None, "", "TEMP_ERROR", "invalid"
        ]

        for value in values:
            with self.subTest(value=value):
                self.assertEqual(
                    score_temperature(value),
                    (0, False)
                )

    def test_invalid_age(self):
        values = [
            None, "", "fifty-three", "unknown"
        ]

        for value in values:
            with self.subTest(value=value):
                self.assertEqual(
                    score_age(value),
                    (0, False)
                )

    def test_total_risk(self):
        patient = {
            "patient_id": "TEST001",
            "blood_pressure": "140/90",
            "temperature": 101.0,
            "age": 66,
        }

        result = calculate_risk(patient)

        self.assertEqual(result["total_score"], 7)
        self.assertTrue(result["high_risk"])
        self.assertTrue(result["fever"])
        self.assertFalse(result["data_quality_issue"])

    def test_high_risk_threshold(self):
        patient = {
            "blood_pressure": "140/90",
            "temperature": 98.6,
            "age": 40,
        }

        result = calculate_risk(patient)
        self.assertEqual(result["total_score"], 4)
        self.assertTrue(result["high_risk"])

        patient["age"] = 39

        result = calculate_risk(patient)
        self.assertEqual(result["total_score"], 3)
        self.assertFalse(result["high_risk"])

    def test_missing_fields(self):
        result = calculate_risk({})

        self.assertEqual(result["total_score"], 0)
        self.assertTrue(result["data_quality_issue"])
        self.assertFalse(result["high_risk"])
        self.assertFalse(result["fever"])

    def test_invalid_data_with_valid_risk(self):
        patient = {
            "blood_pressure": "INVALID",
            "temperature": 101.0,
            "age": 66,
        }

        result = calculate_risk(patient)

        self.assertEqual(result["total_score"], 4)
        self.assertTrue(result["high_risk"])
        self.assertTrue(result["fever"])
        self.assertTrue(result["data_quality_issue"])

    def test_generate_alerts(self):
        patients = [
            {
                "patient_id": "TEST001",
                "blood_pressure": "140/90",
                "temperature": 101.0,
                "age": 66,
            },
            {
                "patient_id": "TEST002",
                "blood_pressure": "INVALID",
                "temperature": 98.6,
                "age": 30,
            },
            {
                "patient_id": "TEST003",
                "blood_pressure": "110/70",
                "temperature": 98.6,
                "age": 25,
            },
        ]

        alerts = generate_alerts(patients)

        self.assertEqual(
            alerts["high_risk_patients"], ["TEST001"]
        )
        self.assertEqual(
            alerts["fever_patients"], ["TEST001"]
        )
        self.assertEqual(
            alerts["data_quality_issues"], ["TEST002"]
        )


if __name__ == "__main__":
    unittest.main()