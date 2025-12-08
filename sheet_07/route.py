from parse_address import *
from prefix_matches import *

def route(routing_table: list, dest_ip: str) -> str | None:
    address = parse_address(dest_ip)
    new_table = sorted(routing_table, key = lambda d: d['length'], reverse=True)
    for i in range(len(new_table)):
        length = new_table[i]['length']
        prefix = new_table[i]['prefix']
        route = new_table[i]['route']
        if(prefix_matches(prefix, length, address)):
            return route
    return None
