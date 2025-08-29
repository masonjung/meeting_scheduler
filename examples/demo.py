"""
Meeting Scheduler Demo

This example demonstrates how to use the MeetingScheduler class
to find available meeting slots.
"""

import sys
import os

# Add the parent directory to the path so we can import scheduler
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from scheduler import MeetingScheduler


def main():
    """Demo of the MeetingScheduler functionality."""
    
    # Sample schedule data
    schedule = {
        "msjung": ["09:00–09:00", "10:00–11:00", "12:00–13:00"],
        "minseok.j": ["09:30–10:30", "10:00–11:30", "12:00–13:00"],
        "it.time": ["09:00–10:00", "10:00–11:00", "13:30–14:30"],
        "sam.ple": ["09:15–09:15", "10:30–11:30", "13:30–16:30"],
        "turing": ["09:00–10:00", "10:00–11:00", "13:30–14:30"]
    }

    # Create scheduler
    scheduler = MeetingScheduler(schedule)

    print("=== Meeting Scheduler Demo ===\n")
    print("Participant schedules:")
    for name, times in schedule.items():
        print(f"  {name}: {', '.join(times)}")
    
    print("\n" + "="*50 + "\n")
    
    # Find first available slot
    duration = 60
    print(f"First available {duration}-minute slot:")
    first_slot = scheduler.find_meeting_time(duration)
    print(f"  {first_slot if first_slot else 'No slot available'}")

    print(f"\nTesting different meeting durations:")
    for test_duration in [30, 60, 90, 120]:
        result = scheduler.find_meeting_time(test_duration)
        print(f"  {test_duration} minutes: {result if result else 'No slot available'}")

    # Find ALL available slots
    print(f"\nAll available {duration}-minute slots:")
    all_slots = scheduler.find_all_slots(duration)
    if all_slots:
        for i, slot in enumerate(all_slots[:10]):  # Show first 10
            print(f"  {i+1}. {slot}")
        if len(all_slots) > 10:
            print(f"  ... and {len(all_slots) - 10} more slots")
    else:
        print("  No slots available")
    
    print(f"\nTotal available {duration}-minute slots: {len(all_slots)}")


if __name__ == "__main__":
    main()
