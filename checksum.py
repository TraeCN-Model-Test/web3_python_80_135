from web3 import Web3

# 转换地址格式
address = Web3.to_checksum_address('0x1f9840a85d5aF5bf1D1762F925BDADdC4201F984')
print(f"转换后的地址: {address}")