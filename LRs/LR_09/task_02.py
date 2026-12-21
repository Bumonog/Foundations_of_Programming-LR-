'''Поиск уникальных IP'''

ips = [
    '192.168.1.1', '10.0.0.5', '192.168.1.1',
    '172.16.0.1', '10.0.0.5', '8.8.8.8'
]

# через множество
unique_ips = set(ips)

# сортировка, сначала по первому октету
sorted_ips = sorted(unique_ips, key=lambda ip: tuple(map(int, ip.split('.'))))

print('Уникальные IP:')
for ip in sorted_ips:
    print(ip)