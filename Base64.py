from os import system
def base64_decode(encoded: str) -> str:
    base64_list = [
        'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
        'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f',
        'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v',
        'w', 'x', 'y', 'z', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '+', '/'
    ]
    
    # 去除等号并计算填充
    pad = encoded.count('=')
    encoded_clean = encoded.rstrip('=')
    
    # 字符转6位二进制
    binary_str = ''.join([format(base64_list.index(c), '06b') for c in encoded_clean])
    
    # 根据等号数量移除补位的0
    if pad == 1:
        binary_str = binary_str[:-2]  # 移除最后2位
    elif pad == 2:
        binary_str = binary_str[:-4]  # 移除最后4位
    
    # 按8位分组处理字节
    bytes_list = []
    for i in range(0, len(binary_str), 8):
        byte_segment = binary_str[i:i+8]
        if len(byte_segment) < 8:
            byte_segment += '0' * (8 - len(byte_segment))  # 补零到8位
        bytes_list.append(int(byte_segment, 2))
    
    # 解码字节数据
    decoded_bytes = bytes(bytes_list)
    return decoded_bytes.decode('latin-1')

def base64_encryption(string: str) -> str:
    base64_list = [
        'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
        'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f',
        'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v',
        'w', 'x', 'y', 'z', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '+', '/'
    ]
    
    # 将字符串转换为二进制字符串（8位对齐）
    binary_str = ''.join(format(ord(c), '08b') for c in string)
    
    # 按6位分组，右侧补0
    total_bits = len(binary_str)
    padding = (6 - (total_bits % 6)) if (total_bits % 6 != 0) else 0
    binary_str += '0' * padding
    groups = [binary_str[i:i+6] for i in range(0, len(binary_str), 6)]
    
    # 转换为Base64字符
    encoded = ''.join([base64_list[int(g, 2)] for g in groups])
    
    # 计算并添加填充等号（基于原始字节长度）
    byte_length = len(string)
    pad = (3 - (byte_length % 3)) % 3
    encoded += '=' * pad
    
    return encoded
