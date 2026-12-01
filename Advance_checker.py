# DBA AI Advanced Checker v2.0 - Made by Srikanth
print("=== DBA AI SERVER HEALTH CHECK ===")

tempdb = int(input("TempDB Usage % enter chey: "))
cpu = int(input("CPU Usage % enter chey: "))
blocking = int(input("Blocking Time (sec) enter chey: "))

print("\n--- REPORT ---")
if tempdb > 90:
    print("TempDB: HIGH RISK - TempDB files check chey!")
elif tempdb > 70:
    print("TempDB: MEDIUM - Watch chey")
else:
    print("TempDB: SAFE")

if cpu > 90:
    print("CPU: HIGH - Top queries check chey!")
elif cpu > 70:
    print("CPU: MEDIUM")
else:
    print("CPU: SAFE")

if blocking > 30:
    print("Blocking: DEADLOCK RISK - sp_who2 run chey!")
else:
    print("Blocking: SAFE")

print("\nCheck Complete by Srikanth's AI Tool!")
