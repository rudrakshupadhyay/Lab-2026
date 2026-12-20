
import ipaddress

ip = input("Enter IP address with CIDR: ")

network = ipaddress.ip_network(ip, strict=False)

print("Network Address:", network.network_address)
print("Broadcast Address:", network.broadcast_address)
print("First IP Address:", network.network_address + 1)
print("Last IP Address:", network.broadcast_address - 1)
print("Total IP Addresses:", network.num_addresses)
print("Usable IP Addresses:", max(0, network.num_addresses - 2))
