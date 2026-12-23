import math


def parse_number(value):
    if isinstance(value, bool):
        return None

    try:
        number = float(value)
        return number if math.isfinite(number) else None
    except (ValueError, TypeError, OverflowError):
        return None


def score_blood_pressure(value):
    if not isinstance(value, str):
        return 0, False

    parts = value.split("/")

    if len(parts) != 2:
        return 0, False

    systolic = parse_number(parts[0])
    diastolic = parse_number(parts[1])

    if systolic is None or diastolic is None:
        return 0, False

    if systolic >= 140 or diastolic >= 90:
        return 3, True

    if systolic >= 130 or diastolic >= 80:
        return 2, True

    if systolic >= 120:
        return 1, True

    return 0, True


def score_temperature(value):
    temperature = parse_number(value)

    if temperature is None:
        return 0, False

    if temperature >= 101.0:
        return 2, True

    if temperature >= 99.6:
        return 1, True

    return 0, True


def score_age(value):
    age = parse_number(value)

    if age is None:
        return 0, False

    if age > 65:
        return 2, True

    if age >= 40:
        return 1, True

    return 0, True


def calculate_risk(patient):
    bp_score, bp_valid = score_blood_pressure(
        patient.get("blood_pressure")
    )

    temp_score, temp_valid = score_temperature(
        patient.get("temperature")
    )

    age_score, age_valid = score_age(
        patient.get("age")
    )

    total_score = bp_score + temp_score + age_score

    return {
        "total_score": total_score,
        "high_risk": total_score >= 4,
        "fever": temp_valid and temp_score >= 1,
        "data_quality_issue": not all(
            (bp_valid, temp_valid, age_valid)
        )
    }


def generate_alerts(patients):
    high_risk = set()
    fever = set()
    data_quality = set()

    for patient in patients:
        patient_id = patient["patient_id"]
        risk = calculate_risk(patient)

        if risk["high_risk"]:
            high_risk.add(patient_id)

        if risk["fever"]:
            fever.add(patient_id)

        if risk["data_quality_issue"]:
            data_quality.add(patient_id)

    return {
        "high_risk_patients": sorted(high_risk),
        "fever_patients": sorted(fever),
        "data_quality_issues": sorted(data_quality)
    }