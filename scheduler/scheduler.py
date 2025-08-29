"""
Meeting Scheduler Module

This module provides functionality to find available meeting slots
based on participant schedules.
"""


class MeetingScheduler:
    """
    A class to find available meeting slots based on participant schedules.
    
    Args:
        schedule (dict): Dictionary mapping participant names to their busy time slots
        day_start (str): Start of working day in "HH:MM" format (default: "09:00")
        day_end (str): End of working day in "HH:MM" format (default: "18:00")
        lunch (tuple): Lunch break as (start, end) tuple in "HH:MM" format
                      (default: ("12:00", "13:00"))
    """
    
    def __init__(self, schedule, day_start="09:00", day_end="18:00", lunch=("12:00", "13:00")):
        # Pre-calculate minutes once
        self.day_start = self._to_mins(day_start)
        self.day_end = self._to_mins(day_end)
        
        # Use list comprehension for faster collection
        busy = []
        
        # Add lunch if valid
        lunch_start = self._to_mins(lunch[0])
        lunch_end = self._to_mins(lunch[1])
        if lunch_start < lunch_end:
            busy.append((lunch_start, lunch_end))
        
        # Collect all intervals at once
        for times in schedule.values():
            for slot in times:
                # More robust parsing
                parts = slot.split('–')
                if len(parts) == 2:
                    try:
                        start_m = self._to_mins(parts[0])
                        end_m = self._to_mins(parts[1])
                        if start_m < end_m:
                            busy.append((start_m, end_m))
                    except (ValueError, IndexError):
                        continue  # Skip malformed entries
        
        self.busy_times = self._merge(busy) if busy else []
    
    def _to_mins(self, time_str):
        """Convert time string to minutes from midnight."""
        colon = time_str.find(':')
        if colon == -1:
            raise ValueError(f"Invalid time format: {time_str}")
        return int(time_str[:colon]) * 60 + int(time_str[colon+1:])
    
    def _merge(self, intervals):
        """Merge overlapping intervals."""
        if len(intervals) <= 1:
            return intervals
        
        intervals.sort()
        merged = [intervals[0]]
        
        for start, end in intervals[1:]:
            last = merged[-1]
            if last[1] >= start:
                # Merge in-place using tuple
                merged[-1] = (last[0], max(last[1], end))
            else:
                merged.append((start, end))
        
        return merged
    
    def find_meeting_time(self, duration_minutes):
        """
        Find the first available meeting slot of the specified duration.
        
        Args:
            duration_minutes (int): Duration of the meeting in minutes
            
        Returns:
            str: First available time slot in "HH:MM–HH:MM" format, or None if not found
        """
        # Handle edge cases
        if duration_minutes <= 0:
            return None
        if duration_minutes > self.day_end - self.day_start:
            return None
        
        # No busy times - entire day available
        if not self.busy_times:
            if self.day_start + duration_minutes <= self.day_end:
                return self._format_slot(self.day_start, self.day_start + duration_minutes)
            return None
        
        # Check before first busy period
        first_busy = self.busy_times[0][0]
        if first_busy > self.day_start and first_busy - self.day_start >= duration_minutes:
            return self._format_slot(self.day_start, self.day_start + duration_minutes)
        
        # Check gaps between busy periods
        prev_end = self.busy_times[0][1]
        for start, end in self.busy_times[1:]:
            if start - prev_end >= duration_minutes:
                return self._format_slot(prev_end, prev_end + duration_minutes)
            prev_end = end
        
        # Check after last busy period
        if prev_end + duration_minutes <= self.day_end:
            return self._format_slot(prev_end, prev_end + duration_minutes)
        
        return None
    
    def _format_slot(self, start, end):
        """Format time slot as string."""
        sh, sm = divmod(start, 60)
        eh, em = divmod(end, 60)
        return f"{sh:02d}:{sm:02d}–{eh:02d}:{em:02d}"
    
    def find_all_slots(self, duration_minutes):
        """
        Find all available slots of the given duration.
        
        Args:
            duration_minutes (int): Duration of the meeting in minutes
            
        Returns:
            list: List of available time slots in "HH:MM–HH:MM" format
        """
        if duration_minutes <= 0 or duration_minutes > self.day_end - self.day_start:
            return []
        
        slots = []
        
        # Check from day start
        if not self.busy_times:
            start = self.day_start
            while start + duration_minutes <= self.day_end:
                slots.append(self._format_slot(start, start + duration_minutes))
                start += 30  # 30-minute increments
            return slots
        
        # Before first busy
        first_busy = self.busy_times[0][0]
        if first_busy > self.day_start:
            gap = first_busy - self.day_start
            for offset in range(0, gap - duration_minutes + 1, 30):
                slots.append(self._format_slot(self.day_start + offset, self.day_start + offset + duration_minutes))
        
        # Between busy periods
        prev_end = self.busy_times[0][1]
        for start, end in self.busy_times[1:]:
            gap = start - prev_end
            if gap >= duration_minutes:
                for offset in range(0, gap - duration_minutes + 1, 30):
                    slots.append(self._format_slot(prev_end + offset, prev_end + offset + duration_minutes))
            prev_end = end
        
        # After last busy
        if prev_end < self.day_end:
            gap = self.day_end - prev_end
            for offset in range(0, gap - duration_minutes + 1, 30):
                slots.append(self._format_slot(prev_end + offset, prev_end + offset + duration_minutes))
        
        return slots
