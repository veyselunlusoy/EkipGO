import ctypes

class FingerImage(ctypes.Structure):
    _fields_ = [
        ("width", ctypes.c_int),
        ("height", ctypes.c_int),
        ("resolution", ctypes.c_int),
        ("image_data", ctypes.POINTER(ctypes.c_ubyte))
    ]
