MAX_WEIGHT = 500


def is_overloaded(weight):
    return weight > MAX_WEIGHT


def is_blocked(weight, motor_fault):
    return is_overloaded(weight) or motor_fault

def next_floor(current_floor, target_floor):
    if target_floor > current_floor:
        return current_floor + 1
    elif target_floor < current_floor:
        return current_floor - 1
    else:
        return current_floor