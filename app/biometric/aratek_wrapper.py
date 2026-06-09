import ctypes
import logging
import platform
import time
from typing import Optional

from app.biometric.config import scanner_config as config
from app.biometric.constants import (
    DEV_GET_IMA_TIMEOUT,
    DEV_NOT_FIND,
    DEV_NOT_OPEN,
    GEN_INIT_FAIL,
    GEN_SUCCEDED,
)
from app.biometric.structures import ARAFP_DevDesc, FingerImage

logger = logging.getLogger(__name__)

HANDLE = ctypes.c_void_p


class AratekScanner:
    def __init__(self):
        self._lib: Optional[ctypes.CDLL] = None
        self._initialized = False
        self._device_handle: Optional[HANDLE] = None
        self._device_info: Optional[ARAFP_DevDesc] = None
        self._image_width = config.image_width
        self._image_height = config.image_height
        self._image_dpi = config.image_dpi
        self._load_library()

    def _load_library(self):
        try:
            if platform.system() == "Windows":
                lib_path = config.sdk_windows_path
            else:
                lib_path = config.sdk_linux_path

            if not lib_path or not __import__("os").path.exists(lib_path):
                logger.warning("Aratek SDK bulunamadi: %s", lib_path)
                return

            if platform.system() == "Windows":
                self._lib = ctypes.WinDLL(lib_path)
            else:
                self._lib = ctypes.CDLL(lib_path)

            self._setup_function_signatures()
            logger.info("AraTrustFinger SDK yuklendi: %s", lib_path)
        except Exception as e:
            logger.error("AraTrustFinger SDK yuklenemedi: %s", e)

    def _setup_function_signatures(self):
        if not self._lib:
            return

        # Global
        self._lib.ARAFPSCAN_GlobalInit.argtypes = []
        self._lib.ARAFPSCAN_GlobalInit.restype = ctypes.c_int

        self._lib.ARAFPSCAN_GlobalFree.argtypes = []
        self._lib.ARAFPSCAN_GlobalFree.restype = ctypes.c_int

        # Cihaz sayisi
        self._lib.ARAFPSCAN_GetDeviceCount.argtypes = [ctypes.POINTER(ctypes.c_int)]
        self._lib.ARAFPSCAN_GetDeviceCount.restype = ctypes.c_int

        # Cihaz ac/kapat
        self._lib.ARAFPSCAN_OpenDevice.argtypes = [
            ctypes.POINTER(HANDLE),
            ctypes.c_int,
        ]
        self._lib.ARAFPSCAN_OpenDevice.restype = ctypes.c_int

        self._lib.ARAFPSCAN_CloseDevice.argtypes = [ctypes.POINTER(HANDLE)]
        self._lib.ARAFPSCAN_CloseDevice.restype = ctypes.c_int

        # Cihaz bilgisi
        self._lib.ARAFPSCAN_GetDeviceDescription.argtypes = [
            ctypes.c_int,
            ctypes.POINTER(ARAFP_DevDesc),
        ]
        self._lib.ARAFPSCAN_GetDeviceDescription.restype = ctypes.c_int

        self._lib.ARAFPSCAN_GetImageInfo.argtypes = [
            HANDLE,
            ctypes.POINTER(ctypes.c_int),
            ctypes.POINTER(ctypes.c_int),
            ctypes.POINTER(ctypes.c_int),
        ]
        self._lib.ARAFPSCAN_GetImageInfo.restype = ctypes.c_int

        # Goruntu yakalama
        self._lib.ARAFPSCAN_CaptureRawData.argtypes = [
            HANDLE,
            ctypes.c_int,
            ctypes.POINTER(ctypes.c_ubyte),
        ]
        self._lib.ARAFPSCAN_CaptureRawData.restype = ctypes.c_int

        self._lib.ARAFPSCAN_CaptureBitmapData.argtypes = [
            HANDLE,
            ctypes.c_int,
            ctypes.POINTER(ctypes.c_ubyte),
        ]
        self._lib.ARAFPSCAN_CaptureBitmapData.restype = ctypes.c_int

        # Ozellik cikartma
        self._lib.ARAFPSCAN_ExtractFeature.argtypes = [
            HANDLE,
            ctypes.c_int,
            ctypes.POINTER(ctypes.c_ubyte),
        ]
        self._lib.ARAFPSCAN_ExtractFeature.restype = ctypes.c_int

        # Template olusturma (3 ozellik ile)
        self._lib.ARAFPSCAN_GeneralizeTemplate.argtypes = [
            HANDLE,
            ctypes.POINTER(ctypes.c_ubyte),
            ctypes.POINTER(ctypes.c_ubyte),
            ctypes.POINTER(ctypes.c_ubyte),
            ctypes.POINTER(ctypes.c_ubyte),
        ]
        self._lib.ARAFPSCAN_GeneralizeTemplate.restype = ctypes.c_int

        # Dogrulama
        self._lib.ARAFPSCAN_Verify.argtypes = [
            HANDLE,
            ctypes.c_int,
            ctypes.POINTER(ctypes.c_ubyte),
            ctypes.POINTER(ctypes.c_ubyte),
            ctypes.POINTER(ctypes.c_int),
            ctypes.POINTER(ctypes.c_int),
        ]
        self._lib.ARAFPSCAN_Verify.restype = ctypes.c_int

        # Kalite
        self._lib.ARAFPSCAN_ImgQuality.argtypes = [
            ctypes.c_int,
            ctypes.c_int,
            ctypes.POINTER(ctypes.c_ubyte),
            ctypes.POINTER(ctypes.c_ubyte),
        ]
        self._lib.ARAFPSCAN_ImgQuality.restype = ctypes.c_int

        # LED
        self._lib.ARAFPSCAN_SetLedStatus.argtypes = [
            HANDLE,
            ctypes.c_int,
            ctypes.c_int,
        ]
        self._lib.ARAFPSCAN_SetLedStatus.restype = ctypes.c_int

        # Hata bilgisi
        self._lib.ARAFPSCAN_GetErrorInfo.argtypes = [
            ctypes.c_int,
            ctypes.c_char * 256,
        ]
        self._lib.ARAFPSCAN_GetErrorInfo.restype = ctypes.c_int

    def initialize(self) -> bool:
        if self._initialized:
            return True

        if not self._lib:
            logger.error("SDK yuklu degil")
            return False

        res = self._lib.ARAFPSCAN_GlobalInit()
        if res == GEN_SUCCEDED:
            self._initialized = True
            logger.info("AraTrustFinger SDK baslatildi")
            return True

        logger.error("ARAFPSCAN_GlobalInit basarisiz: %d", res)
        return False

    def get_device_count(self) -> int:
        if not self._initialized:
            return 0

        count = ctypes.c_int(0)
        res = self._lib.ARAFPSCAN_GetDeviceCount(ctypes.byref(count))
        if res == GEN_SUCCEDED:
            return count.value
        return 0

    def get_device_description(self, device_index: int = 0) -> Optional[ARAFP_DevDesc]:
        if not self._initialized:
            return None

        desc = ARAFP_DevDesc()
        res = self._lib.ARAFPSCAN_GetDeviceDescription(
            device_index, ctypes.byref(desc)
        )
        if res == GEN_SUCCEDED:
            self._device_info = desc
            self._image_width = desc.imageWidth
            self._image_height = desc.imageHeight
            self._image_dpi = desc.Dpi
            logger.info(
                "Cihaz bulundu: %s (SN: %s, FW: %s)",
                desc.productName.decode(errors="ignore"),
                desc.serialNumber.decode(errors="ignore"),
                desc.fwVersion.decode(errors="ignore"),
            )
            return desc
        return None

    def open_device(self, device_index: int = 0) -> bool:
        if self._device_handle:
            return True

        if not self._initialized:
            logger.error("Once initialize cagirilmali")
            return False

        handle = HANDLE(None)
        res = self._lib.ARAFPSCAN_OpenDevice(ctypes.byref(handle), device_index)
        if res == GEN_SUCCEDED:
            self._device_handle = handle
            logger.info("Cihaz acildi (index=%d)", device_index)
            return True

        logger.error("ARAFPSCAN_OpenDevice basarisiz: %d", res)
        return False

    def get_image_info(self) -> Optional[tuple[int, int, int]]:
        if not self._device_handle:
            return None

        width = ctypes.c_int(0)
        height = ctypes.c_int(0)
        dpi = ctypes.c_int(0)

        res = self._lib.ARAFPSCAN_GetImageInfo(
            self._device_handle,
            ctypes.byref(width),
            ctypes.byref(height),
            ctypes.byref(dpi),
        )
        if res == GEN_SUCCEDED:
            return (width.value, height.value, dpi.value)
        return None

    def capture_raw(self, timeout_ms: Optional[int] = None) -> Optional[bytes]:
        if not self._device_handle:
            logger.error("Cihaz acik degil")
            return None

        timeout = timeout_ms or config.capture_timeout_ms
        buffer_size = self._image_width * self._image_height
        raw_data = (ctypes.c_ubyte * buffer_size)()

        for attempt in range(config.retry_count):
            res = self._lib.ARAFPSCAN_CaptureRawData(
                self._device_handle, timeout, raw_data
            )
            if res == GEN_SUCCEDED:
                logger.info("Ham goruntu yakalandi (%d byte)", buffer_size)
                return bytes(raw_data)
            logger.warning(
                "CaptureRawData basarisiz (deneme %d/%d): %d",
                attempt + 1,
                config.retry_count,
                res,
            )
            time.sleep(config.retry_delay_ms / 1000)

        return None

    def capture_bitmap(self, timeout_ms: Optional[int] = None) -> Optional[bytes]:
        if not self._device_handle:
            return None

        timeout = timeout_ms or config.capture_timeout_ms
        bmp_header_size = 1078
        buffer_size = bmp_header_size + (self._image_width * self._image_height)
        bmp_data = (ctypes.c_ubyte * buffer_size)()

        for attempt in range(config.retry_count):
            res = self._lib.ARAFPSCAN_CaptureBitmapData(
                self._device_handle, timeout, bmp_data
            )
            if res == GEN_SUCCEDED:
                logger.info("BMP goruntu yakalandi (%d byte)", buffer_size)
                return bytes(bmp_data)
            logger.warning(
                "CaptureBitmapData basarisiz (deneme %d/%d): %d",
                attempt + 1,
                config.retry_count,
                res,
            )
            time.sleep(config.retry_delay_ms / 1000)

        return None

    def extract_feature(self, finger_pos: int = 0) -> Optional[bytes]:
        if not self._device_handle:
            return None

        feature_size = 1024
        feature_data = (ctypes.c_ubyte * feature_size)()

        res = self._lib.ARAFPSCAN_ExtractFeature(
            self._device_handle, finger_pos, feature_data
        )
        if res == GEN_SUCCEDED:
            logger.info("Ozellik cikartildi (%d byte)", feature_size)
            return bytes(feature_data)

        logger.error("ExtractFeature basarisiz: %d", res)
        return None

    def create_template(
        self,
        feature1: bytes,
        feature2: bytes,
        feature3: bytes,
    ) -> Optional[bytes]:
        template_size = 2048
        template_data = (ctypes.c_ubyte * template_size)()

        buf1 = (ctypes.c_ubyte * len(feature1))(*feature1)
        buf2 = (ctypes.c_ubyte * len(feature2))(*feature2)
        buf3 = (ctypes.c_ubyte * len(feature3))(*feature3)

        res = self._lib.ARAFPSCAN_GeneralizeTemplate(
            self._device_handle if self._device_handle else HANDLE(None),
            buf1,
            buf2,
            buf3,
            template_data,
        )

        if res == GEN_SUCCEDED:
            logger.info("Template olusturuldu (%d byte)", template_size)
            return bytes(template_data)

        logger.error("GeneralizeTemplate basarisiz: %d", res)
        return None

    def verify(
        self,
        feature_data: bytes,
        template_data: bytes,
        security_level: int = 3,
    ) -> Optional[tuple[int, bool]]:
        if not self._device_handle:
            return None

        buf_feature = (ctypes.c_ubyte * len(feature_data))(*feature_data)
        buf_template = (ctypes.c_ubyte * len(template_data))(*template_data)
        score = ctypes.c_int(0)
        result = ctypes.c_int(0)

        res = self._lib.ARAFPSCAN_Verify(
            self._device_handle,
            security_level,
            buf_feature,
            buf_template,
            ctypes.byref(score),
            ctypes.byref(result),
        )

        if res == GEN_SUCCEDED:
            matched = result.value == 1
            logger.info("Dogrulama: skor=%d, eslesme=%s", score.value, matched)
            return (score.value, matched)

        logger.error("Verify basarisiz: %d", res)
        return None

    def set_led(self, led_index: int, status: int) -> bool:
        if not self._device_handle:
            return False

        res = self._lib.ARAFPSCAN_SetLedStatus(
            self._device_handle, led_index, status
        )
        return res == GEN_SUCCEDED

    def get_error_info(self, error_code: int) -> str:
        if not self._lib:
            return f"Hata kodu: {error_code}"

        error_buf = (ctypes.c_char * 256)()
        self._lib.ARAFPSCAN_GetErrorInfo(error_code, error_buf)
        return error_buf.value.decode(errors="ignore")

    def close_device(self):
        if self._device_handle and self._lib:
            self._lib.ARAFPSCAN_CloseDevice(ctypes.byref(self._device_handle))
            self._device_handle = None
            logger.info("Cihaz kapatildi")

    def cleanup(self):
        self.close_device()
        if self._initialized and self._lib:
            self._lib.ARAFPSCAN_GlobalFree()
            self._initialized = False
            logger.info("SDK temizlendi")

    @property
    def is_ready(self) -> bool:
        return bool(self._lib and self._initialized and self._device_handle)

    @property
    def device_info(self) -> Optional[ARAFP_DevDesc]:
        return self._device_info


scanner = AratekScanner()
