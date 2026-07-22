from reader import read_log
from parser import filter_logs, parse_log
from analyzer import generate_summary
from database import insert_analytics

def run_pipeline():
    logs = read_log("/var/log/open5gs/amf.log")

    print(f"Total log lines: {len(logs)}")

    amf_logs = filter_logs(logs, "[amf]")
    print(f"AMF log entries: {len(amf_logs)}")

    parsed_logs = []

    for log in amf_logs:
        parsed_logs.append(parse_log(log))

    summary = generate_summary(parsed_logs)

    insert_analytics(summary)