def calculate_build_time(num_steps):
    """
    Calculates build time in seconds. Simulates a dependency.
    Fails if num_steps <= 0 (pipeline error simulation).
    """
    if num_steps <= 0:
        raise ValueError("Invalid steps: Build cannot proceed!")  # This will cause failure
    return num_steps * 30  # 30 seconds per step

# Test it
if __name__ == "__main__":
    print(calculate_build_time(5))  # Should print 150
    # print(calculate_build_time(0))  # Uncomment to see failure
