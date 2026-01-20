import time
singleton = None
def start_timer():
    global singleton
    singleton = time.time()

def stop_timer():
    global singleton
    if singleton is None:
        return None
    else:
        elapsed = time.time() - singleton
        singleton = None
        return elapsed
    
SPACE = ' '
COMMA = ', '

import datetime
def pretty_time_delta(timedelta):
    """
    Convert a timedelta object to a human-readable string.
    
    Parameters
    ----------
    timedelta : datetime.timedelta
        The timedelta object to convert.
        
    Returns
    -------
    str
        A human-readable string representing the timedelta.
    """
    if not isinstance(timedelta, datetime.timedelta):
        return None
    else:
        seconds = timedelta.total_seconds()
        sign_string = '-' if seconds < 0 else ''
        seconds = abs(int(seconds))
        days, seconds = divmod(seconds, 86400)
        hours, seconds = divmod(seconds, 3600)
        minutes, seconds = divmod(seconds, 60)
        if days > 0:
            return '%s%dd%dh%dm%ds' % (sign_string, days, hours, minutes, seconds)
        elif hours > 0:
            return '%s%dh%dm%ds' % (sign_string, hours, minutes, seconds)
        elif minutes > 0:
            return '%s%dm%ds' % (sign_string, minutes, seconds)
        else:
            return '%s%ds' % (sign_string, seconds)   