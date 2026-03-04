from .utility import is_date, is_time, is_valid_level

# ==========================================
# 1. THE STREAMING LAYER (Generator)
# ==========================================
def stream_lines(filepath):
    """
    Generator that yields one line at a time.
    Memory Usage: O(1) - Only holds one line in RAM.
    """
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            yield line


# ==========================================
# 2. THE PARSING LAYER (Transformation)
# ==========================================
def parse_line(line):
    """
    Parses a raw log line into a structured dict.
    Format: YYYY-MM-DD HH:MM:SS LEVEL Message
    Returns None if malformed.
    """
    line = line.strip()
    if not line:
        return None

    try:
        # Efficient splitting: We only need 4 parts.
        # maxsplit=3 prevents Python from wasting time splitting the message itself.
        # Parts: [Date, Time, Level, Message]
        parts = line.split(None, 3)
        
        if len(parts) < 4:
            return None

        # Extract only what we need to minimize dict size
        timestamp_str = parts[1] # "01:23:45"
        level = parts[2]         # "ERROR"
        message = parts[3]       # "Database timeout..."

        # Optimization: We only need the hour for analysis, 
        # so let's grab it directly from the string slice.
        # "01:23:45" -> "01" is chars 0-2
        hour = timestamp_str[:2]

        if not is_date(parts[0]) or not is_time(timestamp_str) or not is_valid_level(level):
            return None
        

        return {
            'hour': hour,
            'level': level,
            'message': message
        }
    except Exception:
        return None