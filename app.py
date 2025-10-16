# target-app/app.py
# The Agent's patching logic relies on finding clear start/end markers.

def calculate_average(numbers: list) -> float:
    """Calculates the average of a list of numbers."""
    
    # --- THE INTENTIONAL BUG ---
    if not numbers:
        return 0.0
        
    count = len(numbers) - 1 # <-- RE-INTRODUCED BUG
    
    return sum(numbers) / count
    
# --- PATCHING MARKER END ---

# --- PATCHING MARKER END ---