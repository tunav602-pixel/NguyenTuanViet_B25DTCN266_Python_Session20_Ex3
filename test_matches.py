import unittest 
from Ex3 import determine_winner

class TestDetermineWinner(unittest.TestCase):
    
    def test_team_a_win(self):
        """Test trường hợp Đội A chiến thắng."""
        match_sample = {
            "match_id": "M03",
            "team_a": "G2",
            "team_b": "FNC",
            "score_a": 2, 
            "score_b": 0, 
            "status": "Completed"
        }
        self.assertEqual(determine_winner(match_sample), "G2")


    def test_match_draw(self):
        """Test trường hợp hai đội hòa nhau."""
        match_sample = {
            "match_id": "M04",
            "team_a": "T1",
            "team_b": "GenG",
            "score_a": 1,
            "score_b": 1, 
            "status": "Completed"
        }

        self.assertEqual(determine_winner(match_sample), "Draw")

    def test_match_pending(self):
        """Test trường hợp trận đấu chưa diễn ra."""
        match_sample = {
            "match_id": "M05",
            "team_a": "JDG",
            "team_b": "BLG",
            "score_a": 0,
            "score_b": 0,
            "status": "Pending" # Trạng thái chưa đá
        }

        self.assertEqual(determine_winner(match_sample), "Not Started")

if __name__ == '__main__':
    unittest.main()