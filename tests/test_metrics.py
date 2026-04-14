import pytest
from evaluation.metrics import conciseness_score, _tone_heuristic


class TestConciseness:
    def test_identical_length(self):
        gen = "This is a test email with exactly these words."
        ref = "Another test email with exactly the same count."
        score = conciseness_score(gen, ref)
        assert score == pytest.approx(1.0, abs=0.15)

    def test_double_length_scores_zero(self):
        ref = "Short email."
        gen = "This is a much longer email that has way more words than the reference and keeps going on and on."
        score = conciseness_score(gen, ref)
        assert score == 0.0

    def test_half_length(self):
        ref = "This is a reference email with several words in it for testing purposes."
        gen = "Short email here."
        score = conciseness_score(gen, ref)
        assert 0.0 < score < 1.0

    def test_filler_penalty(self):
        ref = "Please submit the report by Friday."
        gen = "I hope this email finds you well. Please do not hesitate to submit the report by Friday."
        score = conciseness_score(gen, ref)
        gen_no_filler = "Please submit the report by Friday end of day."
        score_no_filler = conciseness_score(gen_no_filler, ref)
        assert score < score_no_filler

    def test_empty_reference(self):
        assert conciseness_score("Some email.", "") == 0.0


class TestToneHeuristic:
    def test_formal_tone(self):
        email = "Dear Sir, I am writing to kindly request your assistance. Best regards."
        score = _tone_heuristic(email, "formal")
        assert score > 0.5

    def test_casual_tone(self):
        email = "Hey! Thanks for the awesome update. Cheers!"
        score = _tone_heuristic(email, "casual")
        assert score > 0.5

    def test_urgent_tone(self):
        email = "URGENT: Critical issue requires immediate action. Escalating now."
        score = _tone_heuristic(email, "urgent")
        assert score > 0.5

    def test_empathetic_tone(self):
        email = "I understand your frustration and sincerely apologize. We appreciate your patience."
        score = _tone_heuristic(email, "empathetic")
        assert score > 0.5

    def test_mismatched_tone(self):
        formal_email = "Dear Sir, I am writing to respectfully request your consideration."
        casual_score = _tone_heuristic(formal_email, "casual")
        formal_score = _tone_heuristic(formal_email, "formal")
        assert formal_score > casual_score
