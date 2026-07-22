def count_log_levels(parsed_logs):
    levels = {}

    for log in parsed_logs:
        level = log["level"]
        if level in levels:
            levels[level] +=1
        else:
            levels[level] =1
    return levels

def get_current_count(parsed_logs, pattern):
    current_count = 0

    for log in parsed_logs:
        if pattern in log["message"]:
            parts = log["message"].split()
            current_count = int(parts[-1])
    return current_count

def count_occurrences(parsed_logs, pattern):
    count = 0
    for log in parsed_logs:
        if pattern in log["message"]:
            count +=1
    return count
            
def generate_summary(parsed_logs):
    current_metrics = {
        "Current gNBs": "Number of gNBs is now",
        "Current AMF UEs": "Number of AMF-UEs is now",
        "Current AMF Sessions": "Number of AMF-Sessions is now"
    }

    event_metrics = {
        "UE Registration Attempts": "InitialUEMessage",
        "Known UE Identifications": "known UE by SUCI",
        "Configuration Updates": "Configuration update command",
        "UE Context Releases": "UE Context Release",
        "SM Context Modify Requests": "/nsmf-pdusession/v1/sm-contexts",
        "SM Context Releases": "Release SM context",

        "NF Endpoint Setups": "Setup NF EndPoint",
        "NF Endpoint Releases": "UnRef NF EndPoint",

        "HTTP 404 Errors": "HTTP response error [404]"
    }

    summary = {}

    for name, pattern in current_metrics.items():
        summary[name] = get_current_count(parsed_logs, pattern)

    levels = count_log_levels(parsed_logs)
    summary.update(levels)

    for name, pattern in event_metrics.items():
        summary[name] = count_occurrences(parsed_logs, pattern)
    return summary