import argparse
import socket
import time

parser = argparse.ArgumentParser()

# source host and port
parser.add_argument("-sh", "--source-host", help="source host", default="0.0.0.0", required=False)
parser.add_argument("-sp", "--source-port", help="source port", default=0, required=False)

# destination host and port
parser.add_argument("-dh", "--destination-host", help="destination host", required=True)
parser.add_argument("-dp", "--destination-port", help="destination port", required=True)

# parse arguments
args = parser.parse_args()
source = (args.source_host, args.source_port)
destination = (args.destination_host, args.destination_port)

start = time.perf_counter()
print(f"connect to {destination[0]}:{destination[1]}")
with socket.create_connection(destination, 3.0, source) as s:
    print(f"Local address: {s.getsockname()}")
    print(f"Remote address: {s.getpeername()}")


interval = time.perf_counter() - start
print(f"connect time:{interval:.3f} s")