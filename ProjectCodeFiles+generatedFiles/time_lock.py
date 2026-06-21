from datetime import datetime

def is_exam_time_allowed(exam_datetime):

    current_time = datetime.now()

    if current_time >= exam_datetime:
        return True

    return False