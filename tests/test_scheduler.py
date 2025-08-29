"""
Unit tests for the MeetingScheduler class.
"""

import unittest
import sys
import os

# Add the parent directory to the path so we can import scheduler
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from scheduler import MeetingScheduler


class TestMeetingScheduler(unittest.TestCase):
    """Test cases for MeetingScheduler class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.sample_schedule = {
            "person1": ["09:00–10:00", "14:00–15:00"],
            "person2": ["10:30–11:30", "15:30–16:30"]
        }
        self.scheduler = MeetingScheduler(self.sample_schedule)
    
    def test_time_conversion(self):
        """Test time string to minutes conversion."""
        scheduler = MeetingScheduler({})
        self.assertEqual(scheduler._to_mins("09:00"), 540)  # 9*60 = 540
        self.assertEqual(scheduler._to_mins("10:30"), 630)  # 10*60 + 30 = 630
        self.assertEqual(scheduler._to_mins("00:00"), 0)
        
        with self.assertRaises(ValueError):
            scheduler._to_mins("invalid")
    
    def test_interval_merging(self):
        """Test merging of overlapping intervals."""
        scheduler = MeetingScheduler({})
        
        # Test basic merge
        intervals = [(540, 600), (570, 630)]  # 09:00-10:00, 09:30-10:30
        merged = scheduler._merge(intervals)
        self.assertEqual(merged, [(540, 630)])  # Should merge to 09:00-10:30
        
        # Test non-overlapping
        intervals = [(540, 600), (660, 720)]  # 09:00-10:00, 11:00-12:00
        merged = scheduler._merge(intervals)
        self.assertEqual(merged, [(540, 600), (660, 720)])
    
    def test_find_meeting_time_basic(self):
        """Test basic meeting time finding."""
        # Should find slot between 10:00-10:30 (first available 30-min slot)
        result = self.scheduler.find_meeting_time(30)
        self.assertEqual(result, "10:00–10:30")
        
        # Should find 60-minute slot
        result = self.scheduler.find_meeting_time(60)
        self.assertIsNotNone(result)
    
    def test_find_meeting_time_edge_cases(self):
        """Test edge cases for meeting time finding."""
        # Zero or negative duration
        self.assertIsNone(self.scheduler.find_meeting_time(0))
        self.assertIsNone(self.scheduler.find_meeting_time(-30))
        
        # Duration longer than work day
        self.assertIsNone(self.scheduler.find_meeting_time(600))  # 10 hours
    
    def test_find_all_slots(self):
        """Test finding all available slots."""
        slots = self.scheduler.find_all_slots(30)
        self.assertIsInstance(slots, list)
        self.assertGreater(len(slots), 0)
        
        # Each slot should be properly formatted
        for slot in slots:
            self.assertIn('–', slot)
            parts = slot.split('–')
            self.assertEqual(len(parts), 2)
    
    def test_empty_schedule(self):
        """Test scheduler with empty schedule."""
        empty_scheduler = MeetingScheduler({})
        
        # Should find slots in an empty schedule
        result = empty_scheduler.find_meeting_time(60)
        self.assertIsNotNone(result)
        
        slots = empty_scheduler.find_all_slots(60)
        self.assertGreater(len(slots), 0)
    
    def test_custom_work_hours(self):
        """Test scheduler with custom work hours."""
        scheduler = MeetingScheduler(
            {},
            day_start="08:00",
            day_end="17:00",
            lunch=("12:00", "13:00")
        )
        
        # Should respect custom hours
        result = scheduler.find_meeting_time(60)
        self.assertIsNotNone(result)
        
        # First slot should start at 08:00
        self.assertTrue(result.startswith("08:00"))
    
    def test_malformed_time_slots(self):
        """Test handling of malformed time slots."""
        bad_schedule = {
            "person1": ["09:00-10:00", "invalid", "11:00–12:00"],  # Mix of formats
            "person2": ["not_a_time", "13:00–14:00"]
        }
        
        # Should not crash with malformed data
        scheduler = MeetingScheduler(bad_schedule)
        result = scheduler.find_meeting_time(30)
        self.assertIsNotNone(result)
    
    def test_format_slot(self):
        """Test time slot formatting."""
        scheduler = MeetingScheduler({})
        
        # Test various times
        self.assertEqual(scheduler._format_slot(540, 600), "09:00–10:00")
        self.assertEqual(scheduler._format_slot(570, 630), "09:30–10:30")
        self.assertEqual(scheduler._format_slot(0, 60), "00:00–01:00")


class TestMeetingSchedulerIntegration(unittest.TestCase):
    """Integration tests with the original sample data."""
    
    def setUp(self):
        """Set up with the original sample schedule."""
        self.schedule = {
            "msjung": ["09:00–09:00", "10:00–11:00", "12:00–13:00"],
            "minseok.j": ["09:30–10:30", "10:00–11:30", "12:00–13:00"],
            "it.time": ["09:00–10:00", "10:00–11:00", "13:30–14:30"],
            "sam.ple": ["09:15–09:15", "10:30–11:30", "13:30–16:30"],
            "turing": ["09:00–10:00", "10:00–11:00", "13:30–14:30"]
        }
        self.scheduler = MeetingScheduler(self.schedule)
    
    def test_original_functionality(self):
        """Test that original functionality still works."""
        # Find 60-minute slot
        result = self.scheduler.find_meeting_time(60)
        self.assertIsNotNone(result)
        
        # Find all 60-minute slots
        all_slots = self.scheduler.find_all_slots(60)
        self.assertIsInstance(all_slots, list)
        self.assertGreater(len(all_slots), 0)


if __name__ == '__main__':
    unittest.main()
