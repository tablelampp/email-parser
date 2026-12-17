import socket
import os
import sys
import time

def parse_email(file_path):
    """
    TODO: Read file and return (sender, recipient, subject, body).
    Validate that sender and recipient include '@'.
    On any parsing/validation error, raise SystemExit(1).
    """
    raise NotImplementedError

def build_dns_query(id, domain, qtype):
    """
    TODO: Build bytes: ID(1) + QNAME + QTYPE(1)
    QNAME = label_len(1) + label_bytes ... + 0x00
    """
    raise NotImplementedError

def send_dns_query(dns_ip, query):
    """
    TODO: Send UDP to (dns_ip, 1053), return response bytes (use timeout).
    On error or timeout, raise SystemExit(1).
    """
    raise NotImplementedError

def parse_dns_response(response, expected_id, qtype):
    """
    TODO: Validate response[0] == expected_id, parse QNAME echo,
    read QCODE (0 success / 1 error), then ANSWER_LEN(1) and ANSWER.
    For MX (qtype=15): ANSWER is label-encoded hostname ending with 0x00.
    For A  (qtype=1):  ANSWER is 4 bytes IPv4. Return 'a.b.c.d'.
    On any error, raise SystemExit(1).
    """
    raise NotImplementedError

def send_smtp_email(ip, sender, recipient, subject, body):
    """
    TODO: Connect TCP to (ip, 1025). Exchange lines with '\\n' endings:
      - read '220 ...'
      - send 'HELO <send_domain>'
      - 'MAIL FROM: <sender>'
      - 'RCPT TO: <recipient>'
      - 'DATA' then body, '.', expect '250'
      - 'QUIT', expect '221'
    On any error, raise SystemExit(1).
    """
    raise NotImplementedError

if __name__ == '__main__':
    # Accept either: script email_file  OR script email_file dns_ip
    if len(sys.argv) not in (2, 3):
        raise SystemExit(1)
    file_path = sys.argv[1]
    dns_ip = sys.argv[2] if len(sys.argv) > 2 else '127.0.0.1'

    sender, recipient, subject, body = parse_email(file_path)
    domain = recipient.split('@')[1]

    mx_query = build_dns_query(18, domain, 15)    # MX
    mx_response = send_dns_query(dns_ip, mx_query)
    mx_host = parse_dns_response(mx_response, 18, 15)

    a_query = build_dns_query(19, mx_host, 1)     # A
    a_response = send_dns_query(dns_ip, a_query)
    ip = parse_dns_response(a_response, 19, 1)

    send_smtp_email(ip, sender, recipient, subject, body)
