def extract_blindly(stego_audio):
    # 1. Extract the first 16 bits (The Header)
    header_bits = [stego_audio[i] & 1 for i in range(16)]
    header_str = "".join(map(str, header_bits))
    msg_length = int(header_str, 2)
    
    print(f"    -> Header detected! Message length: {msg_length} bits")
    
    # 2. Extract exactly 'msg_length' bits starting from index 16
    extracted_bits = []
    for i in range(16, 16 + msg_length):
        extracted_bits.append(stego_audio[i] & 1)
        
    return extracted_bits