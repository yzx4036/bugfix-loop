"""Score helper with an off-by-one defect (the demo bug)."""


def score(records):
    return records[0] + len(records[1:])


def total(records):
    return sum(records)
