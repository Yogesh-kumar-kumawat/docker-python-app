import sys
from datetime import datetime

print("=" * 40)
print("Python Version:")
print(sys.version)

print("\nCurrent Date & Time:")
print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
print("=" * 40)