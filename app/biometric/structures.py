import ctypes


class ARAFP_DevDesc(ctypes.Structure):
    _fields_ = [
        ("serialNumber", ctypes.c_char * 32),
        ("manufacturer", ctypes.c_char * 32),
        ("productName", ctypes.c_char * 64),
        ("productModel", ctypes.c_char * 32),
        ("fwVersion", ctypes.c_char * 32),
        ("hwVersion", ctypes.c_char * 32),
        ("imageWidth", ctypes.c_int),
        ("imageHeight", ctypes.c_int),
        ("Dpi", ctypes.c_int),
        ("deviceId", ctypes.c_ushort),
        ("isUSBSupported", ctypes.c_bool),
        ("isUARTSupported", ctypes.c_bool),
        ("isSPISupported", ctypes.c_bool),
        ("isLedSupported", ctypes.c_bool),
    ]


class FingerImage(ctypes.Structure):
    _fields_ = [
        ("width", ctypes.c_int),
        ("height", ctypes.c_int),
        ("resolution", ctypes.c_int),
        ("image_data", ctypes.POINTER(ctypes.c_ubyte)),
    ]
