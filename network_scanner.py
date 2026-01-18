#!/usr/bin/env python

import scapy.all as scapy
import argparse

def scan(ip):
    arp_req = scapy.ARP(pdst=ip)
    #arp_req.pdst = ip
    broadcast = scapy.Ether()
    # print(arp_req.summary())
    scapy.ls(scapy.ARP())


# scan("192.168.92.1/24") # / range from 1 to 24 for last digit only

# ALGORITHM Network Scanner
# Create arp req to broadcast MAC asking for ip
# Send packets ad recieve response
# Parse the response
# Print response

def get_arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument("-t", "--target", dest="target", help="Target IP / IP range.")
    options = parser.parse_args()
    if not options.target:
        parser.error("[-] Please specify an IP address or range, use --help for more info")

    return options


def scan(ip):
    arp_request = scapy.ARP(pdst=ip)
    broadcast = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
    arp_request_broadcast = broadcast/arp_request
    answered_list =scapy.srp(arp_request_broadcast, timeout = 1, verbose = False)[0]

    clients_list = []
    for element in answered_list:
        client_dict={"ip": element[1].psrc, "mac": element[1].hwsrc}
        clients_list.append(client_dict)
    return clients_list

def print_result(result_list):
    print("IP\t\t\tMAC Address\n-----------------------------------------")
    for client in result_list:
        print(client["ip"] + "\t\t" + client["mac"])

options=get_arguments()
scan_result =scan(options.target)
print_result(scan_result)