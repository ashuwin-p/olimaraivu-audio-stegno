def embed_with_header(audio_samples, encrypted_bits):
    stego_audio = audio_samples.copy()
    
    # 1. Create a 16-bit header representing the length of the message
    msg_length = len(encrypted_bits)
    header_bits = [int(b) for b in bin(msg_length)[2:].zfill(16)]
    
    # 2. Combine: Header + Secret
    total_payload = header_bits + encrypted_bits
    
    if len(total_payload) > len(stego_audio):
        raise ValueError("Audio too short for message + header!")

    # 3. Physical Embedding
    for i in range(len(total_payload)):
        stego_audio[i] = (stego_audio[i] & ~1) | total_payload[i]
        
    return stego_audio