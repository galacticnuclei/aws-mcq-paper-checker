from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
ANSWER_KEY_FILE = BASE_DIR / "answers.csv"

answer_key_df = pd.read_csv(ANSWER_KEY_FILE)

ANSWER_KEY = dict(
    zip(answer_key_df["qnum"], answer_key_df["ans"])
)


def evaluate_mcq(student_csv_path):

    student_df = pd.read_csv(student_csv_path)

    student_answers = dict(
        zip(student_df["qnum"], student_df["ans"])
    )

    score = 0
    total = len(ANSWER_KEY)

    for qnum, correct_ans in ANSWER_KEY.items():

        student_ans = student_answers.get(qnum)

        if str(student_ans).strip() == str(correct_ans).strip():
            score += 1

    return score, total