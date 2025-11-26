#!/home/pai/Documents/sunspec_pai/bin/python
from pymodbus.client import ModbusSerialClient
from modbus_utils import *
import time

def scan_device_ids(client, address):
    for i in range(1,255):
        try:
            result = client.read_input_registers(address = address, count = 1, device_id = i)
            print(f"Device ID {i} responded: {result}")
            break
        except Exception as e:
            print(f"Device ID {i} did not respond.")
    

# Configure client
client = ModbusSerialClient(
    port='/dev/ttyUSB0',
    baudrate=9600,
    parity='N',
    stopbits=1,
    bytesize=8,
    timeout=1
)
# Connect to the device
client.connect()
start_time = time.perf_counter()

result = client.read_input_registers(address = 0x001, count = 1, device_id = 31)
    
# result = client.read_holding_registers(address = 0x1000, count = 1, device_id = 1)
# result = client.write_registers(address=0x1000, values=[91], device_id=1)
end_time = time.perf_counter()

elapsed_time = end_time - start_time
print(f"Function execution time: {elapsed_time:.4f} seconds")

# voltage = read_uint32(client=client,address= 40000)

print(f"Voltage: { [(x) for x in result.registers]}", hold_reg_to_int16(result.registers[0])) 

# Close connection
client.close()
