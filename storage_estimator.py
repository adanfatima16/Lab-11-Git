student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))

total_mb = file_count * average_size_mb
total_gb = total_mb / 1024
total_gb = round(total_mb / 1024, 2)
# Convert megabytes to megabits (8 bits per byte) so units match Mbps speed
total_megabits = total_mb * 8

# Estimate ideal transfer time ignoring real-world network overhead/limits
transfer_seconds = round(total_megabits / upload_speed_mbps, 2)
transfer_minutes = round(transfer_seconds / 60, 2)

print("Student Name:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)