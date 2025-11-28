import ctypes
import gc
import logging

logger = logging.getLogger(__name__)


def secure_delete(data: str) -> None:
    try:
        if data and isinstance(data, str):
            str_buffer = ctypes.c_char_p(data.encode('utf-8'))
            str_len = len(data)
            ctypes.memset(str_buffer, 0, str_len)
            del str_buffer
            gc.collect()
    except Exception as e:
        logger.debug(f"Memory wipe attempted: {type(e).__name__}")


class SecureString:
    def __init__(self, value: str):
        self._value = value
    
    def __enter__(self):
        return self._value
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        secure_delete(self._value)
        self._value = None
        return False

    def get(self):
        return self._value