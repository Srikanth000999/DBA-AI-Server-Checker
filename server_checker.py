# DBA AI Server Checker - Made by Srikanth
def check_server(usage):
    if usage > 90:
        return "HIGH RISK"
    elif usage > 70:
        return "MEDIUM RISK"
    else:
        return "LOW RISK"

def check_deadlock(blocking_time, waiting_queries):
    if blocking_time > 30 and waiting_queries > 5:
        return "DEADLOCK RISK - CHECK NOW!"
    elif blocking_time > 10:
        return "WATCH - Blocking Increases"
    else:
        return "SAFE"

print(check_server(95))
print(check_deadlock(40, 8))
