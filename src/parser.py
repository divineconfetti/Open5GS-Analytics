def filter_logs(logs, keyword):
    filtered_logs = []

    for line in logs:
        if keyword in line:
            filtered_logs.append(line)
    return filtered_logs

def parse_log(line):
    parts = line.split()
    log = {
        "date": parts[0],
        "time": parts[1].rstrip(":"),
        "module": parts[2].strip("[]"),
        "level": parts[3].rstrip(":"),
        "message": " ".join(parts[4:-1]),
        "source": parts[-1].strip("()")
    }
    return log
    