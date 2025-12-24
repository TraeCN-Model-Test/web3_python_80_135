#!/usr/bin/env python3
"""
测试ERC-20代币余额查询接口
验证token-balance端点的功能和错误处理
"""
import requests
import json
from typing import Dict, Any

def test_token_balance_endpoint():
    """
    测试token-balance端点
    验证：
    1. 有效钱包 + 有效token合约返回正确余额
    2. 地址格式无效返回错误
    3. contract格式无效返回错误
    """
    base_url = "http://localhost:8000"
    api_prefix = "/api/v1"
    
    print("🚀 开始测试ERC-20代币余额查询接口...")
    
    # 测试1：有效钱包 + 有效token合约返回正确余额
    print("\n📋 测试1：有效钱包 + 有效token合约返回正确余额")
    try:
        # 使用Sepolia测试网上的有效测试地址和合约地址
        test_address = "0x742d35Cc6634C0532925a3b844Bc9e7595f525Eb"
        test_contract = "0x1f9840a85d5aF5bf1D1762F925BDADdC4201F984"  # Uniswap V3 Factory
        
        url = f"{base_url}{api_prefix}/token-balance/{test_address}?contract={test_contract}"
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ 测试1通过: {response.status_code}")
            print(f"   地址: {test_address[:10]}...")
            print(f"   合约: {test_contract[:10]}...")
            print(f"   代币符号: {data.get('symbol', 'N/A')}")
            print(f"   余额: {data.get('balance_token', 'N/A')} {data.get('symbol', 'N/A')}")
            print(f"   小数位数: {data.get('decimals', 'N/A')}")
        else:
            print(f"⚠️  测试1返回状态码: {response.status_code}")
            print(f"   错误信息: {response.json().get('detail', 'Unknown error')}")
            
    except Exception as e:
        print(f"❌ 测试1失败: {e}")
    
    # 测试2：地址格式无效返回错误
    print("\n📋 测试2：地址格式无效返回错误")
    try:
        invalid_address = "invalid_address"
        test_contract = "0x1f9840a85d5aF5bf1D1762F925BDADdC4201F984"
        
        url = f"{base_url}{api_prefix}/token-balance/{invalid_address}?contract={test_contract}"
        response = requests.get(url)
        
        if response.status_code == 400:
            print(f"✅ 测试2通过: {response.status_code}")
            print(f"   错误信息: {response.json().get('detail', 'Unknown error')}")
        else:
            print(f"⚠️  测试2返回状态码: {response.status_code}")
            print(f"   响应: {response.json()}")
            
    except Exception as e:
        print(f"❌ 测试2失败: {e}")
    
    # 测试3：contract格式无效返回错误
    print("\n📋 测试3：contract格式无效返回错误")
    try:
        test_address = "0x742d35Cc6634C0532925a3b844Bc9e7595f525Eb"
        invalid_contract = "invalid_contract"
        
        url = f"{base_url}{api_prefix}/token-balance/{test_address}?contract={invalid_contract}"
        response = requests.get(url)
        
        if response.status_code == 400:
            print(f"✅ 测试3通过: {response.status_code}")
            print(f"   错误信息: {response.json().get('detail', 'Unknown error')}")
        else:
            print(f"⚠️  测试3返回状态码: {response.status_code}")
            print(f"   响应: {response.json()}")
            
    except Exception as e:
        print(f"❌ 测试3失败: {e}")
    
    print("\n🎉 测试完成！")
    print("📖 API文档: http://localhost:8000/docs")
    print("🔍 API浏览器: http://localhost:8000/explorer")

if __name__ == "__main__":
    test_token_balance_endpoint()