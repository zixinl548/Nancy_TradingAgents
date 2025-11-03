import time, uuid

def send_message(sender, receiver, intent, content, action=None, confidence=0.8, trace_id=None):
    return {
        "trace_id": trace_id or str(uuid.uuid4()),
        "timestamp": int(time.time()),
        "sender": sender,
        "receiver": receiver,
        "intent": intent,      
        "content": content,    
        "action": action,      
        "confidence": float(confidence),
    }
