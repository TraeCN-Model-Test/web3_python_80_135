from web3 import Web3

# 转换地址格式
address = Web3.to_checksum_address('0x50d1c9771902476076eCFc8B2A83Ad6b9355a4c9')
print(f"转换后的地址: {address}")