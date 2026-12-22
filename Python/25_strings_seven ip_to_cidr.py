"""Strings VII - IP Address Restoration"""
def restore_ip_addresses(s):
    result = []
    if len(s) < 4 or len(s) > 12:
        return result
    
    def backtrack(start, dots, current_ip):
        if dots == 4 and start == len(s):
            result.append(current_ip[:-1])  # Remove trailing dot
            return
        if dots > 4:
            return
        
        for i in range(1, 4):
            if start + i > len(s):
                break
            segment = s[start:start + i]
            if (segment.startswith('0') and len(segment) > 1) or (int(segment) > 255):
                continue
            backtrack(start + i, dots + 1, current_ip + segment + '.')
    
    backtrack(0, 0, '')
    return result